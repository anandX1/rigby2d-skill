"""Build library.sqlite from the files in games/, topics/ and raw/*/manifest.json, plus the tables listed in datasets.csv.
Safe to run again: it writes a new file and only then swaps it in. The same files always give the same fingerprint.
    python -X utf8 build.py            build and list problems
    python -X utf8 build.py --all      list every problem, not only the first ones"""
import hashlib, json, os, re, sqlite3, sys
import lib

TABLES = {
    'games': 'id, name, studio, released, set_name, theme, tone, premise, style, aliases, warnings, complete_percent INTEGER, facts',
    'stats': 'game, field, value',
    'board': 'game, cols, rows, win_type, lines',
    'modes': 'game, name, price, rtp, max, guarantees, max_one_in, no_win, above_price, label',
    'paytable': 'game, symbol, tier, pays',
    'symbols': 'game, name, tier, picture, frame, idle, land, win',
    'specials': 'game, name, rule',
    'act': 'game, one_sentence, trigger, changes, number, cap',
    'bonuses': 'game, name, trigger, spins, rule, retrigger',
    'maths': 'game, field, value',
    'win_table': 'game, mode, price, from_x, to_x, chance, share_of_return',
    'wins': 'game, tier, from_x, seconds, beats',
    'timing': 'game, field, seconds',
    'mascot': 'game, body, pieces, bones, meshes, springs, expressions',
    'animations': 'game, rig, name, seconds, moving_bones, trigger',
    'rigs': 'game, rig, bones, pieces, springs, moves',
    'effects': 'game, event, type, seconds, camera',
    'sounds': 'game, kind, role, seconds, bpm, lufs',
    'screen': 'game, board_share, mascot_side, colours',
    'advantages': 'game, type, status, detail, source, date',
    'game_sources': 'game, id, what, path, url, date, label, fields',
    'gaps': 'game, kind, gap',
    'completeness': 'game, section, share',
    'topics': 'topic, sources INTEGER, claims INTEGER',
    'sources': 'topic, id, title, author, year, url, type, access_date, quality, sample_size, supports',
    'claims': 'topic, id, claim, number, source_ids, label, confidence, limits',
    'raw_files': 'game, path, what, source_url, date, size',
    'datasets': 'name, path, what, status, rows INTEGER',
    'problems': 'place, problem',
}


def cell(v):
    return json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v


class Lib:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript('PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;' + ''.join(f'CREATE TABLE {t}({c});' for t, c in TABLES.items()))
        self.cols = {t: [c.split()[0] for c in s.split(', ')] for t, s in TABLES.items()}

    def add(self, table, **row):
        cols = self.cols[table]
        self.db.execute(f'INSERT INTO {table} VALUES({",".join("?" * len(cols))})', [cell(row.get(c)) for c in cols])

    def problem(self, place, text):
        self.add('problems', place=place, problem=text)


def add_game(L, gid, f):
    pct, parts = lib.completeness(f)
    L.add('games', **{k: f.get(k) for k in ('id', 'name', 'studio', 'released', 'theme', 'tone', 'premise', 'style', 'aliases')},
          set_name=f.get('set'), warnings='; '.join(lib.warnings(f)), complete_percent=pct, facts=json.dumps(f, ensure_ascii=False))
    if f.get('id') != gid:
        L.problem(gid, f'the id inside facts.json is {f.get("id")}')
    for p in lib.field_problems(f):
        L.problem(gid, p)
    for k, v in parts.items():
        L.add('completeness', game=gid, section=k, share=None if v is None else round(v, 3))
    for t in ('stats', 'maths'):
        for k, v in f[t].items():
            for kk, vv in (((f'{k}.{x}', y) for x, y in v.items()) if isinstance(v, dict) else ((k, v),)):
                if vv is not None:
                    L.add(t, game=gid, field=kk, value=vv)
    for k, v in f['timing'].items():
        if v is not None:
            L.add('timing', game=gid, field=k, seconds=v)
    for t in ('board', 'act', 'mascot', 'screen'):
        if any(lib.full(v) for v in f[t].values()):
            L.add(t, game=gid, **f[t])
    for t in ('modes', 'paytable', 'symbols', 'specials', 'bonuses', 'wins', 'effects'):
        for r in f[t] or []:
            if isinstance(r, dict):
                L.add(t, game=gid, **r)
    for kind in ('music', 'effects'):
        for r in f['sound'].get(kind) or []:
            L.add('sounds', game=gid, kind='music' if kind == 'music' else 'effect', **r)
    for r in f['mascot'].get('animations') or []:
        L.add('animations', game=gid, rig='(mascot)', **r)
    for a in f.get('advantages') or []:
        L.add('advantages', game=gid, **a)
    for s in f.get('sources') or []:
        L.add('game_sources', game=gid, **s)
        p = s.get('path')
        if p and not os.path.exists(os.path.join(lib.REPO, p.split('#')[0])):
            L.problem(gid, f'source {s.get("id")}: file not found: {p}')
    for g in f.get('gaps') or []:
        L.add('gaps', game=gid, kind='note', gap=g)
    for g in lib.main_gaps(f):
        L.add('gaps', game=gid, kind='section', gap=g)
    for p in lib.unsourced(f):
        L.problem(gid, f'number without a source: {p}')
    path = os.path.join(lib.GAMES, gid, 'rigs.json')
    if os.path.exists(path):
        for s in lib.load_json(path)['skeletons']:
            L.add('rigs', game=gid, rig=s['name'], bones=s['bones'], pieces=s['pieces'], springs=s['springs'], moves=len(s['anims']))
            for n, sec, moving in s['anims']:
                L.add('animations', game=gid, rig=s['name'], name=n, seconds=sec, moving_bones=moving)
    if not os.path.exists(os.path.join(lib.GAMES, gid, 'DOSSIER.md')):
        L.problem(gid, 'no DOSSIER.md')


def add_manifests(L, known):
    """Every raw file somebody listed. Files of a topic get "topic: name" in the game column."""
    for kind in ('games', 'topics'):
        base = os.path.join(lib.RAW, kind)
        for gid in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            path = os.path.join(base, gid, 'manifest.json')
            if not os.path.isdir(os.path.join(base, gid)):
                continue
            if not os.path.exists(path):
                L.problem(gid, 'raw files have no manifest.json yet')
                continue
            try:
                rows = lib.load_json(path)
                rows = rows.get('files', []) if isinstance(rows, dict) else rows
            except ValueError as e:
                L.problem(gid, f'manifest.json does not read: {e}')
                continue
            if kind == 'games' and gid not in known:
                L.problem(gid, 'raw files for a game that has no facts.json')
            for r in rows:
                if not isinstance(r, dict) or not r.get('path'):
                    L.problem(gid, f'manifest row without a path: {str(r)[:80]}')
                    continue
                p = r['path'] if r['path'].split('/')[0] in ('studio', 'docs', 'games') else f'studio/library/research/raw/{kind}/{gid}/{r["path"]}'
                L.add('raw_files', game=gid if kind == 'games' else f'topic: {gid}', path=p, what=r.get('what') or r.get('what it is'), size=r.get('size') or r.get('bytes'),
                      source_url=r.get('source_url') or r.get('source url') or r.get('url') or r.get('source'), date=r.get('date'))


def add_win_tables(L, ids):
    path = os.path.join(lib.REPO, 'studio/library/maths/atlas/data/exact.json')
    if not os.path.exists(path):
        return L.problem('win_table', 'exact.json of the maths atlas not found')
    for r in lib.load_json(path):
        gid = lib.game_id(r['game'])
        if gid in ids:
            for lo, hi, chance, share in r['bands']:
                L.add('win_table', game=gid, mode=r['mode'], price=r['cost'], from_x=lo, to_x=hi, chance=chance, share_of_return=share)


def add_datasets(L):
    listing = os.path.join(lib.TOOLS, 'datasets.csv')
    for d in lib.read_csv(listing) if os.path.exists(listing) else []:
        path = os.path.join(lib.REPO, d['path'])
        if not os.path.exists(path):
            L.problem(d['name'], f'table not found: {d["path"]}')
            continue
        try:
            rows = lib.read_csv(path)
        except (UnicodeDecodeError, OSError) as e:
            L.problem(d['name'], f'table does not read: {e}')
            continue
        if not rows:
            L.problem(d['name'], 'table is empty')
            continue
        cols, names = [c for c in rows[0] if c], []
        for c in cols:
            n = re.sub(r'\W+', '_', c.lower()).strip('_')[:40] or 'col'
            while n in names:
                n += '_2'
            names.append(n)
        t = 'd_' + re.sub(r'\W+', '_', d['name'])
        L.db.execute(f'CREATE TABLE {t}({",".join(chr(34) + n + chr(34) for n in names)})')
        L.db.executemany(f'INSERT INTO {t} VALUES({",".join("?" * len(cols))})', ([r[c] for c in cols] for r in rows))
        L.add('datasets', name=d['name'], path=d['path'], what=d['what'], status=d.get('status'), rows=len(rows))


def fingerprint(db):
    h = hashlib.sha256()
    for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall():
        rows = sorted(repr(r) for r in db.execute(f'SELECT * FROM {t}'))
        h.update((t + '\n' + '\n'.join(rows)).encode())
    return h.hexdigest()[:16]


def main():
    tmp = lib.DB + '.new'
    if os.path.exists(tmp):
        os.remove(tmp)
    L, ids = Lib(tmp), set()
    for gid, f, problem in lib.all_games():
        if problem:
            L.problem(gid, problem)
            continue
        try:
            add_game(L, gid, f)
            ids.add(gid)
        except Exception as e:  # one broken game must not stop the others
            L.problem(gid, f'could not be read completely: {type(e).__name__}: {e}')
    for topic in lib.topic_folders():
        src, cl, problems = lib.topic_problems(topic)
        L.add('topics', topic=topic, sources=len(src), claims=len(cl))
        for r in src:
            L.add('sources', topic=topic, **{k: v for k, v in r.items() if k})
        for r in cl:
            L.add('claims', topic=topic, **{k: v for k, v in r.items() if k})
        for p in problems:
            L.problem(topic, p)
    add_manifests(L, ids)
    add_win_tables(L, ids)
    add_datasets(L)
    L.db.commit()
    mark = fingerprint(L.db)
    counts = {t: L.db.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0] for t in TABLES}
    problems = L.db.execute('SELECT place, problem FROM problems').fetchall()
    L.db.close()
    os.replace(tmp, lib.DB)
    print('Built', lib.DB)
    print('  ' + ', '.join(f'{t} {n}' for t, n in counts.items() if n))
    print(f'  fingerprint {mark}')
    print(f'{len(problems)} problems' + (':' if problems else ''))
    show = problems if '--all' in sys.argv else problems[:15]
    for place, text in show:
        print(f'  - {place}: {text}')
    if len(show) < len(problems):
        print(f'  ... {len(problems) - len(show)} more: build.py --all, or ask.py problems')


if __name__ == '__main__':
    main()
