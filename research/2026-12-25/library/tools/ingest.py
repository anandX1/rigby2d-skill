"""One command that brings finished research into the library. It only reads the other agents' files.
    python -X utf8 ingest.py            advantages, tables, topic files, game facts, then build and index
    python -X utf8 ingest.py --dry      only say what would change
What it picks up is explained in README.md ("Adding new research")."""
import csv, glob, json, os, re, sys
import lib

FOLDERS = ('dark-comedy', 'flirty-comedy', 'growing-board', 'physical-comedy', 'engine-trends', 'category-dec25')
AUDIT = 'docs/research/dark-comedy/advantages.csv'
AUDIT_DAY = '2026-12-25'
WHAT = {
    'physical-comedy/games': 'games with one physical act: what happens, what builds the value, how a round ends',
    'advantages': 'audit of unfair help, one row per game', 'census': '2,024 comedy and modern-life games with joke type and what the character does',
    'games-master': '6,754 Engine games: players by month, turnover, prices, tags', 'industry': 'funny slots outside Engine', 'situations': '81 funny situations scored',
    'acts': '40 comic acts scored for a slot', '5-acts-by-game': 'which act each game uses', 'timeline': 'players by month and events of the older ten and their weaker games',
    'taken': 'premises already used, search before a new idea', 'games': 'games whose board grows', 'statements': 'what players say, coded one by one',
    'charts': 'public popularity charts', 'cohort_pragmatic_2019_2021': 'which older Pragmatic games are still played',
    'games-tagged': 'games by theme group', 'C-studio-releases': 'every release of 20 studios', 'D-look-and-mechanics-tags': 'look and mechanic tags of 408 games',
    'B-sample-launches': 'first days of 300 launches',
}
NONE = ('', 'none', 'none found', 'none seen', 'none found by name', 'none crossed a cut-off')


def empty(v):
    return (v or '').strip().lower() in NONE


def audit_rows():
    path = os.path.join(lib.REPO, AUDIT)
    return {lib.game_id(r['game_id']): r for r in lib.read_csv(path)} if os.path.exists(path) else {}


def advantages(dry):
    """Fill advantages[] from the audit. A game the audit does not list gets the tie of its studio, or stays "not checked"."""
    audit, studio, done, inherited, unknown = audit_rows(), {}, 0, 0, []

    def item(kind, grade, detail, link):
        d = dict(type=kind, status=(grade or 'grade not given').strip(), detail=detail.strip(), source=AUDIT, date=AUDIT_DAY)
        if (link or '').strip():
            d['link'] = link.strip()
        return d

    for r in audit.values():
        for kind, a, g, l in (('creator tie', 'creator_tie', 'creator_grade', 'creator_link'), ('Stake tie', 'stake_tie', 'stake_grade', 'stake_link')):
            if not empty(r[a]):
                studio.setdefault(r['game_id'].split('/')[0], {})[kind] = item(kind, r[g], r[a], r[l])
    for gid, f, problem in lib.all_games():
        if problem:
            continue
        r = audit.get(gid)
        # An entry the audit does not cover is kept.
        own = [a for a in f.get('advantages') or [] if isinstance(a, dict) and a.get('type') == 'uses a real person']
        ties = studio.get(f.get('studio') or gid.split('__')[0], {})
        if r:
            new = []
            for kind, a, g, l in (('creator tie', 'creator_tie', 'creator_grade', 'creator_link'), ('Stake tie', 'stake_tie', 'stake_grade', 'stake_link'),
                                  ('special terms', 'special_terms', 'special_grade', 'special_link'), ('push', 'push', 'push_grade', 'push_link')):
                if not empty(r[a]):
                    new.append(item(kind, r[g], r[a], r[l]))
            if not empty(r['unusual_pattern_measured']):
                new.append(item('unusual pattern', 'MEASURED', r['unusual_pattern_measured'], ''))
            if 'fame carried in' in (r['score_reasons'] or ''):
                new.append(item('known studio', 'MEASURED', r['fame_carried_in'], ''))
            if (r['event_timing'] or '').strip():
                new.append(item('timing', 'OPINION', r['event_timing'], ''))
            info = dict(fairness=int(r['fairness_0_3']) if (r['fairness_0_3'] or '').strip().isdigit() else None, reasons=r['score_reasons'],
                        usable_for=r['usable_for'], search_depth=r['search_depth'], source=AUDIT, date=AUDIT_DAY)
            done += 1
        elif ties:
            new = [dict(a, detail=a['detail'] + ' (tie of the studio; this game itself was not audited)') for a in ties.values()]
            info = dict(fairness=None, reasons='studio tie only', usable_for='Craft, maths, return play. Not reach, not theme demand', search_depth='studio only', source=AUDIT, date=AUDIT_DAY)
            inherited += 1
        else:
            unknown.append(gid)
            new, info, own = None, None, own
        f['advantages'] = (new + own) if new is not None else (own or None)
        if info:
            f['audit'] = info
        else:
            f.pop('audit', None)
        f['sources'] = [s for s in f['sources'] if s.get('id') != 'audit-table']
        if info:
            f['sources'].append(dict(id='audit-table', what='Audit of unfair help, one row per game', path=AUDIT, date=AUDIT_DAY, label='SOURCE', fields=['advantages', 'audit']))
        if not dry:
            lib.save_json(os.path.join(lib.GAMES, gid, 'facts.json'), f)
    print(f'Advantages: {done} games from the audit, {inherited} from their studio\'s tie, {len(unknown)} not checked by anyone yet' + (': ' + ', '.join(unknown) if unknown else ''))


def header(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f), [])


def tables_and_topics(dry):
    """Register every table by reference; copy claims and sources tables into topics/<folder>."""
    rows, copied = [], 0
    found = [(folder, p) for folder in FOLDERS for p in sorted(glob.glob(os.path.join(lib.REPO, 'docs/research', folder, '*.csv')))]
    found += [('topic-' + t, p) for t in lib.topic_folders() for p in sorted(glob.glob(os.path.join(lib.TOPICS, t, '*.csv')))
              if os.path.basename(p) not in ('claims.csv', 'sources.csv')]
    for folder, path in found:
        stem = os.path.splitext(os.path.basename(path))[0]
        try:
            cols = set(header(path))
        except (OSError, UnicodeDecodeError, StopIteration) as e:
            print(f'  cannot read {path}: {e}')
            continue
        kind = 'claims' if {'id', 'claim', 'label', 'source_ids'} <= cols else 'sources' if {'id', 'title', 'url', 'quality'} <= cols else None
        if kind and not folder.startswith('topic-'):
            target = os.path.join(lib.TOPICS, folder, kind + '.csv')
            text = open(path, encoding='utf-8-sig', newline='').read()
            old = open(target, encoding='utf-8-sig', newline='').read() if os.path.exists(target) else None
            if text != old:
                copied += 1
                if not dry:
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    open(target, 'w', encoding='utf-8', newline='').write(text)
            continue
        base = os.path.dirname(path)
        named = any(os.path.basename(path) in open(m, encoding='utf-8', errors='replace').read() for m in glob.glob(os.path.join(base, '*.md')))
        name = stem.lower() if not folder.startswith('topic-') else folder[6:] + '_' + stem.lower()
        rows.append(dict(name=re.sub(r'\W+', '_', re.sub(r'^\d+-', '', name) if stem not in ('5-acts-by-game',) else 'acts_by_game'),
                         path=os.path.relpath(path, lib.REPO).replace('\\', '/'), what=WHAT.get(f'{folder}/{stem}') or WHAT.get(stem, f'table from {folder}'),
                         status='finished (named in a report)' if named else 'no report names it yet, may still change'))
    listing = os.path.join(lib.TOOLS, 'datasets.csv')
    old = {r['path'] for r in lib.read_csv(listing)} if os.path.exists(listing) else set()
    seen = {}
    for r in rows:  # two folders may use the same file name
        if r['name'] in seen:
            r['name'] = r['path'].split('/')[-2].replace('-', '_') + '_' + r['name']
        seen[r['name']] = 1
    if not dry:
        lib.write_csv(listing, ('name', 'path', 'what', 'status'), rows)
    new = [r['name'] for r in rows if r['path'] not in old]
    print(f'Tables: {len(rows)} listed, {len(new)} new' + (': ' + ', '.join(new) if new else '') + f'. Topic files copied: {copied}')


def merge_empty(old, new):
    n = 0
    for k, v in new.items():
        if k in ('id', 'sources', 'gaps', 'advantages', 'audit', 'set'):
            continue
        if isinstance(v, dict) and isinstance(old.get(k), dict):
            n += merge_empty(old[k], v)
        elif not lib.full(old.get(k)) and lib.full(v):
            old[k] = v
            n += 1
    return n


def game_facts(dry):
    """Files called *facts-for-library.json or *facts-for-library.csv fill EMPTY fields only. A filled field is never changed."""
    files = values = 0
    clash = []
    patches = []
    for folder in FOLDERS:
        base = os.path.join(lib.REPO, 'docs/research', folder)
        for p in sorted(glob.glob(os.path.join(base, '*facts-for-library.json'))):
            data = lib.load_json(p)
            patches += [(p, gid, d) for gid, d in data.items()]
            files += 1
        for p in sorted(glob.glob(os.path.join(base, '*facts-for-library.csv'))):
            files += 1
            for r in lib.read_csv(p):
                v = r['value']
                try:
                    v = json.loads(v)
                except ValueError:
                    pass
                d = {}
                at = d
                parts = r['field'].split('.')
                for k in parts[:-1]:
                    at = at.setdefault(k, {})
                at[parts[-1]] = v
                d['sources'] = [dict(id='import-' + os.path.basename(p)[:-4], what=r.get('source') or 'imported table', date=r.get('date'), label=r.get('label'),
                                     path=os.path.relpath(p, lib.REPO).replace('\\', '/'), fields=[r['field']])]
                patches.append((p, r['game'], d))
    for p, gid, d in patches:
        gid = lib.game_id(gid)
        path = os.path.join(lib.GAMES, gid, 'facts.json')
        f = lib.load_json(path) if os.path.exists(path) else dict(json.loads(json.dumps(lib.EMPTY)), id=gid)
        for k, v in lib.flat({k: v for k, v in d.items() if k not in ('sources', 'gaps')}):
            have = lib.get(f, k)
            if lib.full(have) and lib.full(v) and have != v:
                clash.append(f'{gid} {k}: we have {str(have)[:60]}, {os.path.basename(p)} says {str(v)[:60]}')
        n = merge_empty(f, d)
        values += n
        for s in d.get('sources') or []:
            same = next((x for x in f['sources'] if x.get('id') == s.get('id')), None)
            if same:
                same['fields'] = sorted(set(same.get('fields') or []) | set(s.get('fields') or []))
            else:
                f['sources'].append(s)
        for g in d.get('gaps') or []:
            if g not in f['gaps']:
                f['gaps'].append(g)
        if not dry:
            lib.save_json(path, f)
    print(f'Game facts: {files} files, {values} empty fields filled')
    if clash:
        print(f'{len(clash)} values differ from what we already had (ours kept, please look):')
        for x in clash:
            print('  - ' + x)


def main():
    dry = '--dry' in sys.argv
    advantages(dry)
    tables_and_topics(dry)
    game_facts(dry)
    if dry:
        return print('Dry run: nothing was written.')
    import build
    build.main()
    try:
        import index
        index.main()
    except ImportError:
        pass


if __name__ == '__main__':
    main()
