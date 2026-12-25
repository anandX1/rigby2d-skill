"""Read win screens, symbols, timing and effects out of rigs.json by their animation names. Only clear names are used."""
import re

T = r'(small|nice|big|super|sup|sen|huge|mega|epic|insane|ultra|max)'
ORDER = ('small', 'nice', 'big', 'huge', 'super', 'sup', 'mega', 'sen', 'insane', 'epic', 'ultra', 'max')
PART = {'intro': 'in', 'in': 'in', 'appear': 'in', 'idle': 'hold', 'loop': 'hold', 'outro': 'out', 'out': 'out', 'disappear': 'out'}


def read(sheet):
    wins, parts, syms, effects, timing = {}, {}, {}, [], {}
    for sk in sheet['skeletons']:
        file = re.sub(r'\.(skel|json)$', '', sk['name']).lower()
        in_file = re.search(rf'(?:^|_){T}(?:_win)?$', file)
        sym_file = re.search(r'symbols?_(?:highs?|lows?|specials?|h\d|l\d|coins?)_?(\w*)$', file)
        for name, sec, _ in sk['anims']:
            n = name.lower().strip()
            if not sec:
                continue
            m = re.match(rf'^{T}[ _]?win$', n)
            if m and re.search('screen|win|popup', file):
                wins[m[1]] = max(sec, wins.get(m[1], 0))
            m = (re.match(rf'^{T}[ _]?win[/_ ](intro|idle|loop|outro)$', n) or re.match(rf'^\d-{T}-(intro|loop|outro)$', n)
                 or re.match(rf'^{T}_(in|loop|out)$', n) if re.search('screen|win|popup', file) else None)
            if m:
                parts.setdefault(m[1], {})[PART[m[2]]] = sec
            if in_file and 'win' in file and n in PART:
                parts.setdefault(in_file[1], {})[PART[n]] = sec
            m = re.match(r'^win(\d)_(appear|idle|disappear)$', n)
            if m and file.endswith('win_win'):
                parts.setdefault('level ' + m[1], {})[PART[m[2]]] = sec
            m = re.match(r'^(h\d|l\d|fs|bonus|scatter|wild)_(idle|static|land|win)$', n)
            if m and 'symbol' in file:
                key = {'static': 'idle'}.get(m[2], m[2])
                syms.setdefault(m[1], {}).setdefault(key, sec)
            elif sym_file and n in ('land', 'landing', 'win', 'idle'):
                syms.setdefault(re.sub(r'^.*symbols?_', '', file), {})['land' if n == 'landing' else n] = sec
            if re.match(r'^(\d_)?(shake|zoom_inn?|zoom_out)$', n):
                kind = 'shake' if 'shake' in n else 'zoom'
                where = 'scene' if 'back' in file or '_bg' in file else 'board' if re.search('reel|board', file) else None
                if where and not any(e['event'] == f'{where} {kind}' and e['seconds'] == sec for e in effects):
                    effects.append(dict(event=f'{where} {kind}', type='camera', seconds=sec, camera=kind))
            if re.match(r'^transition', n) and 'transition' in file:
                effects.append(dict(event='change of room', type='full-screen transition', seconds=sec, camera=None))
            if re.match(r'^(\w*_)?bonus_intro$', n) and 'bonus_intro' not in timing:
                timing['bonus_intro'] = sec
    rows = []
    for t in list(wins) + [p for p in parts if p not in wins]:
        p = parts.get(t, {})
        beats = ', '.join(f'{k} {p[k]} s' for k in ('in', 'hold', 'out') if k in p) or None
        rows.append(dict(tier={'sup': 'super', 'sen': 'sensational'}.get(t, t), from_x=None, seconds=wins.get(t) or round(sum(p.values()), 2), beats=beats))
    rows.sort(key=lambda r: next((i for i, o in enumerate(ORDER) if r['tier'].startswith(o)), 99 if not r['tier'][-1].isdigit() else int(r['tier'][-1])))
    if 'small' in wins:
        timing['small_win'] = wins['small']
    if 'big' in wins:
        timing['big_win'] = wins['big']
    symbols = []
    for k in sorted(syms):
        tier = 'high' if re.match(r'h\d|highs?_', k) else 'low' if re.match(r'l\d|lows?_', k) else 'special'
        symbols.append(dict(name=k, tier=tier, picture=None, frame=None, idle=syms[k].get('idle'), land=syms[k].get('land'), win=syms[k].get('win')))
    return dict(wins=rows, symbols=symbols, effects=effects, timing=timing)
