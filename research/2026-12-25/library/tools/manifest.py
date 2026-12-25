"""List the raw study files that already sit elsewhere in the repo in raw/games/<id>/manifest.json, by path. Nothing is copied.
Lines written by other tools are kept as they are. Safe to run again.
    python -X utf8 manifest.py            refresh the lists (about 2 minutes on this slow disk)
    python -X utf8 manifest.py --adopt    also add a plain line for files inside raw/ that nobody has listed"""
import datetime as dt, json, os, re, sys
import lib
from seed_games import SEED

SPINE, LAYERS, IMG = 'studio/library/mascot/spine-refs', 'studio/library/slots/layer-refs', 'studio/library/slots/theme-study/cards/img'
SYMBOLS, RULES = 'studio/library/slots/symbol-refs', 'studio/library/ideas/data/rules'
# Folder names in the older studies that differ from the rig name.
LAYER_NAMES = {'apoc2': 'apocalypse', 'apoc3': 'apocalypse', 'gl-apoc4': 'apocalypse', 'gl-devil': 'deal-with-the-devil', 'gl-fenrir': 'fenrir-unchained',
               'gl-hellborn': 'hellborn', 'gl-odin': 'odins-vault', 'gl-wf': 'waylanders-forge', 'ht2': 'hot-tub', 'pm2': 'puppetmaster',
               'vid-puppetmaster': 'puppetmaster', 'vid-soul-strings': 'soul-strings', 'arch-angel-play': 'arch-angel', 'pop-up-atlas_retry': 'pop-up-atlas',
               'zeus-dash_err1': 'zeus-dash', 'ganja': 'ganja-snail', 'wayfinders-forge': 'waylanders-forge'}
LOOSE = {'_ls': 'lazy-santa', 'ls_': 'lazy-santa', '_pm': 'puppetmaster', 'pm_': 'puppetmaster'}
KIND = {'.skel': 'rig (bones and moves)', '.json': 'rig or data file', '.atlas': 'map of a picture sheet', '.webp': 'picture sheet', '.png': 'picture',
        '.jpg': 'picture', '.avif': 'picture', '.ktx2': 'packed picture sheet', '.webm': 'screen recording', '.mp4': 'video', '.gif': 'moving picture',
        '.ogg': 'sound', '.mp3': 'sound', '.wav': 'sound', '.m4a': 'sound', '.txt': 'text', '.js': 'game code', '.map': 'game code'}


ORIGIN = ' saved by another agent; where it came from is not written down'


def walk(folder):
    for base, dirs, files in os.walk(folder):
        dirs.sort()
        for f in sorted(files):
            yield os.path.join(base, f)


def row(path, what, url):
    s = os.stat(path)
    return dict(path=os.path.relpath(path, lib.REPO).replace('\\', '/'), what=what, source_url=url,
                date=dt.date.fromtimestamp(s.st_mtime).isoformat(), size=s.st_size, by='library')


def main(adopt=False):
    rig_of = {}
    for slug, (_, rig, *_rest) in SEED.items():
        rig_of.setdefault(rig or slug.split('/')[1], slug)
        rig_of.setdefault(slug.split('/')[1], slug)
    demo = lambda slug: f'https://www.circus.fyi/casinos/demo/{slug}'
    rows, unknown, gone = {}, [], []

    def put(name, path, what, url=None):
        slug = rig_of.get(LAYER_NAMES.get(name, name))
        if slug:
            try:
                rows.setdefault(lib.game_id(slug), []).append(row(path, what, url or demo(slug)))
            except FileNotFoundError:
                gone.append(path)  # another agent moved it while we were reading
        return bool(slug)

    for folder, what in ((SPINE, 'from the free demo: '), (LAYERS, 'picture or recording of the free demo: '), (IMG, 'cut from the free demo: '), (SYMBOLS, 'symbol reference: ')):
        base = os.path.join(lib.REPO, folder)
        for e in sorted(os.scandir(base), key=lambda e: e.name) if os.path.isdir(base) else []:
            files = list(walk(e.path)) if e.is_dir() else [e.path]
            name = e.name
            if not e.is_dir():
                stem = re.sub(r'\.\w+$', '', name)
                name = LOOSE.get(stem[:3]) or next((n for n in sorted(list(rig_of) + list(LAYER_NAMES), key=len, reverse=True) if re.match(re.escape(n) + r'([-_.]|$)', stem)), stem)
            ok = [put(name, p, (what if e.is_dir() or folder != SPINE else 'our check sheet made from the rig: ') + KIND.get(os.path.splitext(p)[1].lower(), 'file')) for p in files]
            if files and not any(ok):
                unknown.append((folder.split('/')[-1] + '/' + e.name, len(files)))
    base = os.path.join(lib.REPO, RULES)
    for f in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        stem, ext = os.path.splitext(f)
        slug = next((s for s in SEED if s.split('/')[1] == stem), None)
        if slug:
            put(stem, os.path.join(base, f), 'rules text of the game' if ext == '.txt' else 'official picture of the game', f'https://stake-engine.com/api/insights/games/{slug}' if ext != '.txt' else None)

    raw = os.path.join(lib.RAW, 'games')
    ids = sorted(set(rows) | set(os.listdir(raw) if os.path.isdir(raw) else []))
    changed = listed = adopted = 0
    for gid in ids:
        folder = os.path.join(raw, gid)
        path = os.path.join(folder, 'manifest.json')
        try:
            old = lib.load_json(path) if os.path.exists(path) else []
        except ValueError:
            print(f'  {gid}: manifest.json does not read, left alone')
            continue
        lines = old if isinstance(old, list) else old.setdefault('files', [])
        keep = [x for x in lines if not (isinstance(x, dict) and x.get('by') == 'library')]
        mine = rows.get(gid, [])
        before = {x['path'] for x in lines if isinstance(x, dict) and ORIGIN in str(x.get('what'))}
        if (adopt or before) and os.path.isdir(folder):
            named = [x['path'] for x in keep if isinstance(x, dict) and x.get('path')]
            for p in walk(folder):
                rel = os.path.relpath(p, folder).replace('\\', '/')
                if os.path.basename(p).startswith('manifest') or any(rel == n or rel.startswith(n.rstrip('/') + '/') for n in named):
                    continue
                if not adopt and os.path.relpath(p, lib.REPO).replace('\\', '/') not in before:
                    continue
                try:
                    mine.append(row(p, KIND.get(os.path.splitext(p)[1].lower(), 'file') + ORIGIN, None))
                    adopted += 1
                except FileNotFoundError:
                    gone.append(p)
        new = keep + mine
        listed += len(new)
        if new == lines or not new:
            continue
        lines[:] = new
        changed += lib.save_json(path, old)
    print(f'{len(ids)} games, {listed} files listed, {changed} lists changed' + f', {adopted} of them with no origin written down')
    if gone:
        print(f'{len(gone)} files moved away while this ran. Run it again when the other agents are done.')
    if unknown:
        print('Study files of games that are not in games/ (left out): ' + ', '.join(f'{n} ({c})' for n, c in unknown))


if __name__ == '__main__':
    main('--adopt' in sys.argv)
