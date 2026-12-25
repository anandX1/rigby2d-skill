"""Shared parts of the research library tools: paths, field list, loading, completeness and warnings."""
import csv, json, os, re, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.dirname(TOOLS)
REPO = os.path.normpath(os.path.join(LIB, '..', '..', '..'))
GAMES, TOPICS, RAW, DB = (os.path.join(LIB, x) for x in ('games', 'topics', 'raw', 'library.sqlite'))

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ODDS = ('2', '5', '10', '50', '100', '1000')

# The empty form from SCHEMA.md. None = not known yet (say why in "gaps").
EMPTY = {
    'id': None, 'name': None, 'studio': None, 'released': None, 'theme': None, 'tone': None, 'premise': None,
    'style': None, 'advantages': None,
    'stats': dict.fromkeys(('players_30d', 'players_all', 'bets', 'turnover', 'days_per_player_adj', 'hold', 'date')),
    'board': dict.fromkeys(('cols', 'rows', 'win_type', 'lines')),
    'modes': [], 'paytable': [], 'symbols': [], 'specials': [],
    'act': dict.fromkeys(('one_sentence', 'trigger', 'changes', 'number', 'cap')),
    'bonuses': [],
    'maths': dict(dict.fromkeys(('no_win', 'below_price', 'above_price', 'median_win')), odds=dict.fromkeys(ODDS),
                  **dict.fromkeys(('bonus_one_in', 'bonus_avg', 'bonus_median', 'sd'))),
    'wins': [], 'timing': dict.fromkeys(('load', 'spin', 'small_win', 'big_win', 'bonus_intro')),
    'mascot': dict(dict.fromkeys(('body', 'pieces', 'bones', 'meshes', 'springs')), animations=[], expressions=[]),
    'effects': [],
    'sound': {'files': None, 'total_mb': None, 'music': [], 'effects': [], 'ducking': None},
    'screen': {'board_share': None, 'mascot_side': None, 'colours': []},
    'sources': [], 'gaps': [],
}
# List fields and the columns each row should have.
ROWS = {
    'modes': ('name', 'price', 'rtp', 'max', 'guarantees'),
    'paytable': ('symbol', 'tier', 'pays'),
    'symbols': ('name', 'tier', 'picture', 'frame', 'idle', 'land', 'win'),
    'specials': ('name', 'rule'),
    'bonuses': ('name', 'trigger', 'spins', 'rule', 'retrigger'),
    'wins': ('tier', 'from_x', 'seconds', 'beats'),
    'mascot.animations': ('name', 'seconds', 'trigger'),
    'effects': ('event', 'type', 'seconds', 'camera'),
    'sound.music': ('role', 'seconds', 'bpm', 'lufs'),
    'sound.effects': ('role', 'seconds', 'lufs'),
}
# Sections used for the completeness figure. Every section counts the same.
SECTIONS = ('identity', 'stats', 'board', 'modes', 'paytable', 'symbols', 'specials', 'act', 'bonuses', 'maths',
            'wins', 'timing', 'mascot', 'effects', 'sound', 'screen')
IDENTITY = ('name', 'studio', 'released', 'theme', 'tone', 'premise', 'style', 'advantages')
LABELS = ('MEASURED', 'SOURCE', 'OPINION')
EXTRA_KEYS = {'not_applicable', 'notes', 'aliases', 'sequel_of', 'set', 'modes_by_volatility', 'look_tags', 'audit'}


def game_id(slug):
    """studio/game -> the folder name studio__game."""
    return slug.replace('/', '__')


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def save_json(path, data):
    text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            if f.read() == text:
                return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return True


def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def all_games():
    """Yield (id, facts or None, problem) for every folder in games/."""
    if not os.path.isdir(GAMES):
        return
    for gid in sorted(os.listdir(GAMES)):
        path = os.path.join(GAMES, gid, 'facts.json')
        if not os.path.isdir(os.path.join(GAMES, gid)):
            continue
        if not os.path.exists(path):
            yield gid, None, 'no facts.json'
            continue
        try:
            yield gid, load_json(path), None
        except ValueError as e:
            yield gid, None, f'facts.json does not read: {e}'


def get(d, path, default=None):
    for p in path.split('.'):
        if not isinstance(d, dict) or p not in d:
            return default
        d = d[p]
    return d


def full(v):
    return v is not None and v != '' and v != [] and v != {}


def is_na(f, path):
    return any(path == n or path.startswith(n + '.') for n in f.get('not_applicable') or [])


def _rows_score(f, path):
    rows = get(f, path) or []
    cols = [c for c in ROWS[path] if not is_na(f, f'{path}.{c}')]
    if not rows or not cols:
        return 0.0
    got = sum(full(r.get(c)) or (c == 'price' and full(r.get('price_band'))) for r in rows if isinstance(r, dict) for c in cols)
    return got / (len(rows) * len(cols))


def section_score(f, name):
    """0..1 for one section, or None when it does not apply to this game."""
    if is_na(f, name):
        return None
    if name == 'identity':
        vals = [full(f.get(k)) or (k == 'advantages' and f.get(k) == []) for k in IDENTITY]
        return sum(vals) / len(vals)
    if name in ROWS:
        return _rows_score(f, name)
    parts = []
    for k in EMPTY[name]:
        path = f'{name}.{k}'
        if is_na(f, path):
            continue
        if path in ROWS:
            parts.append(_rows_score(f, path))
        elif name == 'maths' and k == 'odds':
            o = get(f, path) or {}
            parts.append(sum(full(o.get(x)) for x in ODDS) / len(ODDS))
        else:
            v = get(f, path)
            # A win range counts as an answer when the exact middle value is not known.
            parts.append(1.0 if full(v) or full(get(f, f'{path}_band')) else 0.0)
    return sum(parts) / len(parts) if parts else None


def completeness(f):
    """(percent 0-100, {section: 0..1 or None})."""
    s = {n: section_score(f, n) for n in SECTIONS}
    used = [v for v in s.values() if v is not None]
    return round(100 * sum(used) / len(used)) if used else 0, s


def main_gaps(f, below=0.5):
    _, s = completeness(f)
    return [n for n, v in s.items() if v is not None and v < below]


LOUD = ('creator', 'stake', 'special', 'promot', 'push', 'unusual', 'odd betting')


def warnings(f):
    """Marks that must be shown with every answer about this game: ties, special terms, pushes, special RTP."""
    out = []
    for a in f.get('advantages') or []:
        t = str(a.get('type', 'advantage') if isinstance(a, dict) else a)
        if t.lower().startswith(LOUD):
            word = re.split(r'[:,(]', str(a.get('status') or 'grade unknown'))[0].strip() if isinstance(a, dict) else 'grade unknown'
            out.append(f'{t.upper()} ({word})')
    top = max([m.get('rtp') or 0 for m in f.get('modes') or [] if isinstance(m, dict)] or [0])
    if top > 0.9675 and not any('RTP' in w or 'SPECIAL' in w for w in out):
        out.append(f'SPECIAL RTP (MEASURED {top * 100:.1f}%)')
    if f.get('advantages') is None:
        out.append('ADVANTAGES NOT CHECKED YET')
    return out


def fairness(f):
    """0 to 3 from the advantage audit, or None. 3 = nothing found, 0 = large help."""
    return (f.get('audit') or {}).get('fairness')


def mark(f):
    w, n = warnings(f), fairness(f)
    if w:
        return '  [!! ' + '; '.join(w) + (f'; fairness {n} of 3' if n is not None else '') + ']'
    return f'  [no tie found, fairness {n} of 3]' if n is not None else '  [no tie found]'


def flat(d, pre=''):
    """All single values in a facts file as dotted paths."""
    for k, v in d.items():
        p = f'{pre}{k}'
        if isinstance(v, dict):
            yield from flat(v, p + '.')
        elif not isinstance(v, list):
            yield p, v


# ---------- checks shared by build.py and check.py ----------
LISTS = tuple(ROWS) + ('advantages', 'sources', 'gaps')
SHARE = ('no_win', 'below_price', 'above_price')


def numbers(d, pre=''):
    """Paths of every number in a facts file. Rows of a list count under the list's own path."""
    for k, v in d.items():
        p = f'{pre}{k}'
        if isinstance(v, bool) or v is None:
            continue
        if isinstance(v, (int, float)):
            yield p
        elif isinstance(v, dict):
            yield from numbers(v, p + '.')
        elif isinstance(v, list) and any(isinstance(x, (int, float)) and not isinstance(x, bool) for x in _leaves(v)):
            yield p


def _leaves(v):
    if isinstance(v, dict):
        v = list(v.values())
    if isinstance(v, list):
        for x in v:
            yield from _leaves(x)
    else:
        yield v


def unsourced(f):
    """Number fields that no entry in "sources" claims to cover."""
    cover = [x for s in f.get('sources') or [] if isinstance(s, dict) for x in s.get('fields') or []]
    cover += ['modes_by_volatility'] if 'modes' in cover else []
    skip = ('sources', 'gaps', 'advantages', 'notes', 'look_tags', 'mascot.pieces_note')
    return sorted({p for p in numbers(f) if p.split('.')[0] not in skip
                   and not any(p == c or p.startswith(c + '.') for c in cover)})


def field_problems(f):
    """Plain sentences about anything in a facts file that does not fit the form."""
    out = []
    for k in f:
        if k not in EMPTY and k not in EXTRA_KEYS:
            out.append(f'unknown field "{k}"')
    for k, v in EMPTY.items():
        if k not in f:
            out.append(f'field "{k}" is missing')
        elif isinstance(v, dict) and not isinstance(f[k], dict):
            out.append(f'"{k}" should be a group of fields')
        elif isinstance(v, list) and not isinstance(f[k], list):
            out.append(f'"{k}" should be a list')
    for path, cols in ROWS.items():
        for i, r in enumerate(get(f, path) or []):
            if not isinstance(r, dict):
                out.append(f'{path} row {i + 1} is not a set of fields')
            elif not full(r.get(cols[0])):
                out.append(f'{path} row {i + 1} has no {cols[0]}')
    if f.get('released') and not re.fullmatch(r'20\d\d-\d\d-\d\d', str(f['released'])):
        out.append(f'released is not a date: {f["released"]}')
    m = f.get('maths') or {}
    for k in SHARE + ('bonus_one_in',):
        v = m.get(k)
        if k in SHARE and v is not None and not 0 <= v <= 1:
            out.append(f'maths.{k} should be between 0 and 1: {v}')
    if all(m.get(k) is not None for k in SHARE) and abs(sum(m[k] for k in SHARE) - 1) > 0.011:
        out.append(f'maths: no win + below price + above price = {sum(m[k] for k in SHARE):.3f}, should be 1')
    odds = [m['odds'][k] for k in ODDS if (m.get('odds') or {}).get(k) is not None]
    if any(b > a + 1e-9 for a, b in zip(odds, odds[1:])):
        out.append('maths.odds grow with the size of the win')
    for r in f.get('modes') or []:
        if not isinstance(r, dict):
            continue
        if r.get('rtp') is not None and not 0.8 <= r['rtp'] <= 1:
            out.append(f'mode {r.get("name")}: return {r["rtp"]} is not between 0.8 and 1')
        if r.get('price') is not None and not r['price'] > 0:
            out.append(f'mode {r.get("name")}: price {r["price"]}')
        if r.get('no_win') is not None and r.get('above_price') is not None and r['no_win'] + r['above_price'] > 1.001:
            out.append(f'mode {r.get("name")}: no win and above price add up to more than 1')
    for s in f.get('sources') or []:
        if not isinstance(s, dict) or not s.get('id') or not s.get('date') or not (s.get('path') or s.get('url')):
            out.append(f'a source has no id, date or place: {s}')
        elif s.get('label') not in LABELS:
            out.append(f'source {s["id"]}: label {s.get("label")} is not one of {", ".join(LABELS)}')
    for a in f.get('advantages') or []:
        if not isinstance(a, dict) or not a.get('type') or not a.get('source'):
            out.append(f'an advantage has no type or source: {a}')
    if not f.get('gaps') and main_gaps(f):
        out.append('sections are empty but "gaps" says nothing')
    return out


def ids_in(text):
    """Source ids named in a claims row, e.g. "S01 S02", "SCI-001; SCI-004"."""
    return re.findall(r'\b[A-Z][A-Z]*-?[A-Z]*\d+\b', text or '')


def topic_folders():
    return [d for d in sorted(os.listdir(TOPICS)) if os.path.isdir(os.path.join(TOPICS, d))] if os.path.isdir(TOPICS) else []


def topic_problems(topic):
    """(sources rows, claims rows, list of problems)."""
    folder, out, src, cl = os.path.join(TOPICS, topic), [], [], []
    for name, need in (('sources', ('id', 'title', 'url', 'quality')), ('claims', ('id', 'claim', 'source_ids', 'label', 'confidence'))):
        path = os.path.join(folder, name + '.csv')
        if not os.path.exists(path):
            out.append(f'{topic}: no {name}.csv')
            continue
        rows = read_csv(path)
        seen = set()
        for i, r in enumerate(rows, 2):
            if None in r:
                out.append(f'{topic}/{name}.csv line {i}: too many columns (a comma is not quoted)')
            for c in need:
                if not (r.get(c) or '').strip():
                    out.append(f'{topic}/{name}.csv line {i}: {c} is empty')
            if r.get('id') in seen:
                out.append(f'{topic}/{name}.csv: id {r["id"]} is used twice')
            seen.add(r.get('id'))
        if name == 'sources':
            src = rows
        else:
            cl = rows
    known = {r.get('id') for r in src}
    for r in cl:
        if r.get('label') not in LABELS:
            out.append(f'{topic}/claims.csv {r.get("id")}: label "{r.get("label")}" is not one of {", ".join(LABELS)}')
        missing = [x for x in ids_in(r.get('source_ids')) if x not in known]
        if missing:
            out.append(f'{topic}/claims.csv {r.get("id")}: source {", ".join(missing)} is not in sources.csv')
    if not os.path.exists(os.path.join(folder, 'NOTES.md')):
        out.append(f'{topic}: no NOTES.md')
    return src, cl, out
