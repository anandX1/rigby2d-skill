"""Ask the research library simple questions.
    ask.py game ganja-snail                       one game on one page
    ask.py compare lazy-vampire toon-biker        side by side
    ask.py find "maths.no_win<0.85 and stats.hold>0.6"
    ask.py find "'wild' in act.changes"           words inside a text field
    ask.py claims sound                           what the reports say about something, with its proof
    ask.py gaps [game]                            what is still missing
    ask.py list [first|older ten|sibling|teardown]
    ask.py rig lazy-vampire [word]                every animation with its length
    ask.py files ganja-snail [word]               raw study files and where they are
    ask.py table taken funeral                    search one of the big tables (ask.py table = list them)
    ask.py sources ganja-snail                    where the numbers come from
    ask.py fields                                 names you can use in find
    ask.py problems                               what is wrong inside the library
Start every line with: python -X utf8 studio/library/research/tools/ask.py"""
import ast, json, os, re, sqlite3, sys, textwrap
import lib

WIDE = 118


def db():
    if not os.path.exists(lib.DB):
        sys.exit('The library is not built yet. Run tools/build.py first.')
    c = sqlite3.connect('file:' + lib.DB.replace('\\', '/') + '?mode=ro', uri=True)
    c.row_factory = sqlite3.Row
    return c


def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def games(c):
    return [json.loads(r['facts']) for r in c.execute('SELECT facts FROM games ORDER BY id')]


def pick(all_, name):
    """The game somebody means. Asks back when the name fits several."""
    n = norm(name)
    def keys(f):
        slug = f['id'].split('__')[-1]
        return {norm(x) for x in [f['id'], slug, re.sub(r'^\d+-', '', slug), f.get('name') or ''] + (f.get('aliases') or [])}
    hit = [f for f in all_ if n in keys(f)] or [f for f in all_ if any(n in k for k in keys(f))]
    if len(hit) == 1:
        return hit[0]
    if not hit:
        sys.exit(f'No game called "{name}" in the library. Try: ask.py list')
    sys.exit(f'"{name}" could be: ' + ', '.join(f['id'] for f in hit))


def pc(v):
    return '?' if v is None else f'{v * 100:.1f}%'


def num(v, unit=''):
    if v is None:
        return '?'
    if isinstance(v, float) and v == int(v):
        v = int(v)
    return (f'{v:,}' if isinstance(v, (int, float)) else str(v)) + unit


def spins(v):
    v = str(v or '')
    return 'number of spins ?' if not v else v + ' spins' if v.isdigit() else 'length: ' + v


def say(label, text):
    if text not in (None, '', '?'):
        print(textwrap.fill(f'{label}: {text}', WIDE, subsequent_indent='    '))


def head(f):
    p, _ = lib.completeness(f)
    print(f"{f['name']} ({f['studio']}, {f.get('released') or 'date ?'})  {p}% complete")
    m = lib.mark(f).strip()
    if m:
        print(textwrap.fill(m, WIDE, subsequent_indent='    '))
    a = f.get('audit') or {}
    if a.get('usable_for'):
        say('Use it for', a['usable_for'])


def game(c, name, *_):
    f = pick(games(c), name)
    head(f)
    s, b, m, a = f['stats'], f['board'], f['maths'], f['act']
    say('Players', f"{num(s['players_30d'])} in 30 days, {num(s['players_all'])} in all, best month {num(s.get('best_month'))}"
        f"; days per player against its age {num(s['days_per_player_adj'])}; last week against first week {num(s['hold'])}  (to {s['date']})")
    say('Idea', f.get('premise'))
    say('Theme, tone, look', ' | '.join(x for x in (f.get('theme'), f.get('tone'), f.get('style')) if x))
    if b['cols']:
        say('Board', f"{b['cols']} by {b['rows'] or '?'}, {b['win_type'] or 'win rule ?'}" + (f", {b['lines']} lines" if b['lines'] else ''))
    else:
        say('Board', b['win_type'])
    if a['one_sentence']:
        say('The act', f"{a['one_sentence']} Starts with: {a['trigger'] or '?'}. Grows: {a['number'] or '?'}. Limit: {a['cap'] or '?'}.")
    for x in f['specials']:
        say('  - ' + x['name'], x['rule'])
    if f['modes']:
        print('Ways to play (price: pays nothing / pays more than its price / top prize)')
        for x in f['modes']:
            print(f"  {num(x['price']):>6}x  {x.get('label') or x['name']}: {pc(x.get('no_win'))} / {pc(x.get('above_price'))} / {num(x.get('max'))}x"
                  + (f" 1 in {num(x['max_one_in'])}" if x.get('max_one_in') else '') + (f". {x['guarantees']}" if x.get('guarantees') else ''))
    say('Base game', f"nothing {pc(m['no_win'])}, less than the bet {pc(m['below_price'])}, more {pc(m['above_price'])}; spread {num(m['sd'])}")
    odds = [f'{k}x+ 1 in {round(1 / v):,}' for k, v in (m.get('odds') or {}).items() if v]
    say('Chance of a win', ', '.join(odds))
    if m.get('bonus_avg'):
        band = m.get('bonus_median_band')
        say('Bonus', f"pays {num(m['bonus_avg'])}x on average" + (f", middle result between {num(band[0])}x and {num(band[1])}x" if band else '') + (f" ({m['bonus_measured_on']})" if m.get('bonus_measured_on') else ''))
    for x in f['bonuses']:
        say('  - ' + x['name'], f"{x.get('trigger') or 'trigger ?'}; {spins(x.get('spins'))}. {x.get('rule') or ''}")
    if f['wins']:
        say('Win steps', ', '.join(f"{x['tier']} {num(x['seconds'])} s" for x in f['wins']))
    k = f['mascot']
    if k.get('body'):
        say('Mascot', f"{k['body']}; {num(k['pieces'])} pieces, {num(k['bones'])} bones, {num(k['springs'])} springs, {len(k['animations'])} moves")
    n = f['sound']
    if n['files']:
        say('Sound', f"{n['files']} files, {num(n['total_mb'])} MB")
    raw = c.execute('SELECT COUNT(*) FROM raw_files WHERE game=?', (f['id'],)).fetchone()[0]
    say('Still missing', ', '.join(lib.main_gaps(f)) or 'nothing big')
    print(f"Read more: {os.path.join(lib.GAMES, f['id'], 'DOSSIER.md')}  ({raw} raw study files, ask.py files {f['id'].split('__')[1]})")


def compare(c, *names):
    if len(names) < 2:
        sys.exit('Give two or more names: ask.py compare lazy-vampire toon-biker')
    all_ = games(c)
    fs = [pick(all_, n) for n in names]
    for f in fs:
        print(textwrap.fill(f"{f['name']}{lib.mark(f)}", WIDE, subsequent_indent='    '))
    print()
    top = lambda f: max([x.get('max') or 0 for x in f['modes']] or [0]) or None
    rows = [
        ('complete', lambda f: f'{lib.completeness(f)[0]}%'), ('released', lambda f: f.get('released')),
        ('players 30 days', lambda f: num(f['stats']['players_30d'])), ('players in all', lambda f: num(f['stats']['players_all'])),
        ('best month', lambda f: num(f['stats'].get('best_month'))), ('days per player vs age', lambda f: num(f['stats']['days_per_player_adj'])),
        ('last week / first week', lambda f: num(f['stats']['hold'])), ('theme', lambda f: f.get('theme')), ('look', lambda f: f.get('style')),
        ('board', lambda f: f"{f['board']['cols']}x{f['board']['rows'] or '?'}" if f['board']['cols'] else None), ('wins', lambda f: f['board']['win_type']),
        ('the act', lambda f: f['act']['one_sentence']), ('prices', lambda f: ', '.join(num(x['price']) for x in f['modes']) or None),
        ('return', lambda f: ' to '.join(dict.fromkeys(f'{v * 100:.1f}%' for v in (min(r), max(r)))) if (r := [x['rtp'] for x in f['modes'] if x.get('rtp')]) else None),
        ('top prize', lambda f: num(top(f), 'x') if top(f) else None), ('pays nothing', lambda f: pc(f['maths']['no_win'])),
        ('pays more than bet', lambda f: pc(f['maths']['above_price'])), ('spread', lambda f: num(f['maths']['sd'])),
        ('100x or more', lambda f: f"1 in {round(1 / f['maths']['odds']['100']):,}" if (f['maths'].get('odds') or {}).get('100') else None),
        ('bonuses', lambda f: ', '.join(x['name'] for x in f['bonuses']) or None), ('mascot', lambda f: f['mascot']['body']),
        ('mascot moves', lambda f: len(f['mascot']['animations']) or None),
        ('idle seconds', lambda f: ', '.join(dict.fromkeys(num(x['seconds']) for x in f['mascot']['animations'] if 'idle' in x['name'].lower())) or None),
        ('big win seconds', lambda f: ', '.join(f"{x['tier']} {num(x['seconds'])}" for x in f['wins']) or None),
        ('sound files', lambda f: num(f['sound']['files'])),
    ]
    w = max(22, (WIDE - 24) // len(fs) - 2)
    print(' ' * 24 + '  '.join(f['name'][:w].ljust(w) for f in fs))
    for label, get in rows:
        cells = [str(get(f) if get(f) is not None else '?') for f in fs]
        if all(x == '?' for x in cells):
            continue
        lines = [textwrap.wrap(x, w) or [''] for x in cells]
        for i in range(max(map(len, lines))):
            print((label if i == 0 else '').ljust(24) + '  '.join((l[i] if i < len(l) else '').ljust(w) for l in lines).rstrip())
    skip = [label for label, get in rows if all(get(f) in (None, '?') for f in fs)]
    if skip:
        say('Not known for any of them', ', '.join(skip))


# ---------- find: a small safe language, no code is ever run ----------
SHORT = {'complete': lambda f: lib.completeness(f)[0], 'fairness': lib.fairness,
         'rtp': lambda f: max([x['rtp'] for x in f['modes'] if x.get('rtp')] or [0]) or None,
         'max_win': lambda f: max([x['max'] for x in f['modes'] if x.get('max')] or [0]) or None,
         'tied': lambda f: None if f.get('advantages') is None else any(a.get('type') in ('creator tie', 'Stake tie') for a in f['advantages']),
         'modes': lambda f: len(f['modes']) or None, 'bonuses': lambda f: len(f['bonuses']) or None, 'moves': lambda f: len(f['mascot']['animations']) or None}
OPS = {ast.Lt: lambda a, b: a < b, ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b, ast.GtE: lambda a, b: a >= b,
       ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b}


def path_of(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return path_of(node.value) + '.' + node.attr
    raise ValueError('I only understand field names, numbers, words in quotes, < <= > >= == !=, in, and, or, not')


def value(node, f, used, known):
    if isinstance(node, ast.Constant):
        return node.value.lower() if isinstance(node.value, str) else node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        v = value(node.operand, f, used, known)
        return None if v is None else -v
    p = path_of(node)
    if p not in SHORT and p not in known:
        raise ValueError(f'there is no field called "{p}". See: ask.py fields')
    v = SHORT[p](f) if p in SHORT else lib.get(f, re.sub(r'\.x(\d+)$', r'.\1', p))
    if p not in used:
        used.append(p)
    return v.lower() if isinstance(v, str) else v


def test(node, f, used, known):
    """True, False or None (not known)."""
    if isinstance(node, ast.BoolOp):
        parts = [test(x, f, used, known) for x in node.values]
        stop = isinstance(node.op, ast.Or)
        return stop if stop in parts else None if None in parts else not stop
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        v = test(node.operand, f, used, known)
        return None if v is None else not v
    if isinstance(node, ast.Compare):
        items = [value(x, f, used, known) for x in [node.left] + node.comparators]
        out = True
        for op, a, b in zip(node.ops, items, items[1:]):
            if a is None or b is None:
                return None
            if isinstance(op, (ast.In, ast.NotIn)):
                r = str(a) in (b if isinstance(b, str) else json.dumps(b, ensure_ascii=False).lower())
                r = r if isinstance(op, ast.In) else not r
            else:
                if isinstance(a, str) != isinstance(b, str):
                    raise ValueError(f'cannot compare {a!r} with {b!r}')
                r = OPS[type(op)](a, b)
            out = out and r
        return out
    v = value(node, f, used, known)
    return None if v is None else bool(v)


def field_names():
    return sorted({p for p, _ in lib.flat(lib.EMPTY)} | {'stats.best_month', 'set', 'notes', 'sequel_of'} | set(lib.EMPTY))


def find(c, *words):
    text = re.sub(r'\bodds\.(\d+)', r'odds.x\1', ' '.join(words))
    known = {re.sub(r'\.(\d+)$', r'.x\1', p) for p in field_names()}
    try:
        tree = ast.parse(text.strip(), mode='eval').body
        rows, unknown, used = [], [], []
        for f in games(c):
            r = test(tree, f, used, known)
            (rows if r else unknown if r is None else []).append(f)
    except (SyntaxError, ValueError, KeyError) as e:
        sys.exit(f'I could not read that question: {e if not isinstance(e, SyntaxError) else "check the brackets, and use == for equal"}')
    print(f'{len(rows)} games match')
    for f in sorted(rows, key=lambda f: -(f['stats']['players_30d'] or 0)):
        got = []
        for p in used:
            v = SHORT[p](f) if p in SHORT else lib.get(f, re.sub(r'\.x(\d+)$', r'.\1', p))
            got.append(f"{p.replace('.x', '.')} {num(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v)[:50]}")
        print(textwrap.fill(f"- {f['name']}: {', '.join(got)}{lib.mark(f)}", WIDE, subsequent_indent='    '))
    if unknown:
        say(f'{len(unknown)} games could not be judged because a value is missing', ', '.join(f['name'] for f in unknown))
    print('These are picked games, not a fair sample: use them for ideas, not as proof.')


def claims(c, *words):
    if not words:
        for r in c.execute('SELECT topic, claims, sources FROM topics ORDER BY topic'):
            print(f"{r['topic']}: {r['claims']} claims, {r['sources']} sources")
        return
    q = [w.lower() for w in words]
    rows = [r for r in c.execute('SELECT * FROM claims') if all(w in ' '.join(str(x) for x in tuple(r)).lower() for w in q)]
    order = {'high': 0, 'medium': 1, 'low': 2}
    rows.sort(key=lambda r: (r['topic'] not in q, lib.LABELS.index(r['label']) if r['label'] in lib.LABELS else 9, order.get((r['confidence'] or '').split('-')[-1], 3), r['topic'], r['id']))
    print(f'{len(rows)} claims about "{" ".join(words)}"')
    for r in rows[:25]:
        print(textwrap.fill(f"- {r['claim']}" + (f" [{r['number']}]" if r['number'] else ''), WIDE, subsequent_indent='  '))
        print(textwrap.fill(f"{r['label']}, {r['confidence']} confidence, {r['topic']} {r['id']}, from {(r['source_ids'] or 'no source given')[:60]}. Limits: {r['limits'] or 'none written'}", WIDE, initial_indent='    ', subsequent_indent='    '))
    if len(rows) > 25:
        print(f'... and {len(rows) - 25} more. Add another word to narrow it down.')


def gaps(c, *name):
    all_ = games(c)
    if name:
        f = pick(all_, ' '.join(name))
        head(f)
        _, s = lib.completeness(f)
        for k, v in sorted(s.items(), key=lambda x: (x[1] is None, x[1])):
            print(f"  {k:<11} {'does not apply' if v is None else f'{v * 100:.0f}%'}")
        for g in f['gaps']:
            print(textwrap.fill('- ' + g, WIDE, subsequent_indent='  '))
        return
    for group in ('first', 'older ten', 'sibling', 'teardown'):
        print(group.upper())
        for f in sorted((f for f in all_ if f.get('set') == group), key=lambda f: -lib.completeness(f)[0]):
            print(textwrap.fill(f"  {lib.completeness(f)[0]:>3}%  {f['name']}{' [!!]' if lib.warnings(f) else ''}: needs {', '.join(lib.main_gaps(f)) or 'nothing big'}", WIDE, subsequent_indent='        '))
    print('[!!] = tied, pushed, special terms or not checked. ask.py gaps <game> shows one game in full.')


def list_(c, *group):
    g = ' '.join(group)
    for f in games(c):
        if not g or f.get('set') == g:
            print(textwrap.fill(f"{f['id'].split('__')[1]:<26} {f['name']} ({f['studio']}), {f.get('set')}, {num(f['stats']['players_30d'])} players in 30 days{lib.mark(f)}", WIDE, subsequent_indent=' ' * 27))


def rig(c, name, *word):
    f = pick(games(c), name)
    head(f)
    w = ' '.join(word).lower()
    rows = c.execute('SELECT * FROM rigs WHERE game=? ORDER BY bones DESC', (f['id'],)).fetchall()
    if not rows:
        return print('No rig has been measured for this game.')
    shown = 0
    for r in rows:
        moves = [m for m in c.execute('SELECT name, seconds, moving_bones FROM animations WHERE game=? AND rig=?', (f['id'], r['rig'])) if not w or w in m['name'].lower() or w in r['rig'].lower()]
        if moves and shown < 14:
            shown += 1
            print(f"{r['rig']}: {r['bones']} bones, {r['pieces']} pieces, {r['springs']} springs")
            print(textwrap.fill(', '.join(f"{m['name']} {num(m['seconds'])} s" for m in moves[:40]), WIDE, initial_indent='    ', subsequent_indent='    '))
    if len(rows) > shown:
        print(f'{len(rows)} rigs in all. Add a word to narrow it down, for example: ask.py rig {name} idle')


def files(c, name, *word):
    f = pick(games(c), name)
    w = ' '.join(word).lower()
    rows = [r for r in c.execute('SELECT * FROM raw_files WHERE game=? ORDER BY path', (f['id'],)) if not w or w in (r['path'] + ' ' + str(r['what'])).lower()]
    print(f"{f['name']}: {len(rows)} raw files. For study on this PC only: never in our games, never on GitHub.")
    by = {}
    for r in rows:
        by.setdefault((os.path.dirname(r['path']), r['what']), []).append(r)
    for (d, what), v in list(by.items())[:40]:
        print(f'- {d}/ : {len(v)} x {what}, for example {os.path.basename(v[0]["path"])}')


def table(c, *words):
    if not words:
        for r in c.execute('SELECT * FROM datasets ORDER BY name'):
            print(textwrap.fill(f"{r['name']}: {r['rows']:,} rows, {r['what']}. {r['status']}", WIDE, subsequent_indent='    '))
        return
    name, q = words[0], [w.lower() for w in words[1:]]
    row = c.execute('SELECT * FROM datasets WHERE name=?', (name,)).fetchone()
    if not row:
        sys.exit(f'No table called "{name}". ask.py table lists them.')
    rows = [dict(r) for r in c.execute(f'SELECT * FROM "d_{name}"') if all(w in ' '.join(str(x) for x in tuple(r)).lower() for w in q)]
    print(f"{len(rows)} of {row['rows']:,} rows in {name} ({row['what']})")
    marks = {f['id']: lib.mark(f) for f in games(c)}
    for r in rows[:12]:
        first = [f'{k}: {v}' for k, v in r.items() if v][:9]
        gid = next((lib.game_id(v) for v in r.values() if isinstance(v, str) and lib.game_id(v) in marks), None)
        print(textwrap.fill('- ' + ' | '.join(first) + (marks.get(gid) or ''), WIDE * 2, subsequent_indent='    '))
    if len(rows) > 12:
        print(f'... and {len(rows) - 12} more. File: {row["path"]}')


def sources(c, *name):
    n = ' '.join(name)
    if n in lib.topic_folders():
        for r in c.execute('SELECT * FROM sources WHERE topic=?', (n,)):
            print(textwrap.fill(f"{r['id']} [{r['quality']}] {r['title']} ({r['year'] or '?'}) {r['url']}", WIDE, subsequent_indent='    '))
        return
    f = pick(games(c), n)
    head(f)
    for s in f['sources']:
        print(textwrap.fill(f"- {s.get('what')} [{s.get('label')}, {s.get('date')}] for {', '.join(s.get('fields') or [])}: {s.get('path') or s.get('url')}", WIDE, subsequent_indent='    '))
    for a in f.get('advantages') or []:
        print(textwrap.fill(f"! {a['type']} [{a['status']}]: {a['detail']} {a.get('link') or a.get('source')}", WIDE, subsequent_indent='    '))


def fields(c, *_):
    print('Fields: ' + textwrap.fill(', '.join(field_names()), WIDE))
    print('Shortcuts: ' + ', '.join(SHORT) + '. Odds are written maths.odds.100 (chance of 100x or more, 0 to 1). Shares run from 0 to 1.')


def problems(c, *_):
    rows = c.execute('SELECT * FROM problems').fetchall()
    print(f'{len(rows)} problems')
    for r in rows:
        print(textwrap.fill(f"- {r['place']}: {r['problem']}", WIDE, subsequent_indent='    '))


COMMANDS = {'game': game, 'compare': compare, 'find': find, 'claims': claims, 'gaps': gaps, 'list': list_, 'rig': rig, 'files': files, 'table': table,
            'sources': sources, 'fields': fields, 'problems': problems}

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    try:
        COMMANDS[sys.argv[1]](db(), *sys.argv[2:])
    except TypeError as e:
        sys.exit('Something is missing in the question.\n' + __doc__ if 'argument' in str(e) else f'That did not work: {e}')
