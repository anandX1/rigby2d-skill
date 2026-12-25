"""Check the library and say plainly what is missing or in the wrong place. It changes nothing.
    python -X utf8 check.py            short report
    python -X utf8 check.py --all      every line
Checks: missing fields, numbers without a source, raw files nobody listed, reports that show other studios' pictures,
and anything git tracks, or could pick up, that belongs in raw/."""
import os, re, subprocess, sys
import lib

ALL = '--all' in sys.argv
sys.stdout.reconfigure(line_buffering=True)
MEDIA = {'.png', '.jpg', '.jpeg', '.webp', '.avif', '.gif', '.svg', '.ktx2', '.skel', '.atlas', '.webm', '.mp4', '.mov', '.ogg', '.mp3', '.wav', '.m4a', '.flac', '.pdf'}
REPORTS = ('docs/research/dark-comedy', 'docs/research/flirty-comedy', 'docs/research/growing-board', 'docs/research/physical-comedy',
           'docs/research/engine-trends', 'docs/research/category-dec25', 'studio/library/research')
# Folders that hold other studios' files in this repo.
THEIRS = ('spine-refs', 'layer-refs', 'symbol-refs', 'theme-study', 'research/raw', '/cache', 'ideas/thumbs', 'ideas/pictures', 'data/rules')


def show(title, rows, ok, limit=12):
    print(f'\n{title}: ' + (f'{len(rows)} found' if rows else ok))
    for r in rows if ALL else rows[:limit]:
        print('  - ' + r)
    if not ALL and len(rows) > limit:
        print(f'  ... {len(rows) - limit} more, use --all')
    return len(rows)


def git(*args):
    r = subprocess.run(['git', '-C', lib.REPO, *args], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240)
    return [x for x in r.stdout.split('\0') if x] if '-z' in args else r.stdout.splitlines()


def main():
    missing, bare, form, no_dossier = [], [], [], []
    known = set()
    for gid, f, problem in lib.all_games():
        if problem:
            form.append(f'{gid}: {problem}')
            continue
        known.add(gid)
        pct, _ = lib.completeness(f)
        gaps = lib.main_gaps(f)
        if gaps:
            missing.append((pct, f'{gid} ({pct}%): {", ".join(gaps)}'))
        bare += [f'{gid}: {p}' for p in lib.unsourced(f)]
        form += [f'{gid}: {p}' for p in lib.field_problems(f)]
        form += [f'{gid}: source file not found: {s["path"]}' for s in f['sources'] if s.get('path') and not os.path.exists(os.path.join(lib.REPO, s['path']))]
        if not os.path.exists(os.path.join(lib.GAMES, gid, 'DOSSIER.md')):
            no_dossier.append(gid)
    print(f'{len(known)} games checked')
    show('Games with missing parts, best known first', [t for _, t in sorted(missing, reverse=True)], 'none')
    bad = show('Numbers without a source', bare, 'none')
    topics = []
    for t in lib.topic_folders():
        topics += [f'{p}' for p in lib.topic_problems(t)[2]]
        for r in lib.topic_problems(t)[1]:
            if (r.get('number') or '').strip() and not (r.get('source_ids') or '').strip():
                topics.append(f'{t} claim {r.get("id")}: a number without a source')
    bad += show('Problems in the topic tables', topics, 'none')
    bad += show('Facts that do not fit the form', form, 'none')
    bad += show('Games without a dossier', no_dossier, 'none')

    raw, unlisted, gone, strangers, orphans = os.path.join(lib.RAW, 'games'), [], [], [], []
    for gid in sorted(os.listdir(raw)) if os.path.isdir(raw) else []:
        folder = os.path.join(raw, gid)
        if not os.path.isdir(folder):
            continue
        if gid not in known:
            strangers.append(gid)
        path = os.path.join(folder, 'manifest.json')
        try:
            rows = lib.load_json(path) if os.path.exists(path) else []
        except ValueError:
            unlisted.append(f'{gid}: manifest.json does not read')
            continue
        rows = rows.get('files', []) if isinstance(rows, dict) else rows
        n = sum('where it came from is not written down' in str(r.get('what')) for r in rows if isinstance(r, dict))
        if n:
            orphans.append(f'{gid}: {n} files')
        inside = [r['path'].rstrip('/') for r in rows if isinstance(r, dict) and r.get('path') and r.get('by') != 'library']
        inside += [r['path'].split(f'raw/games/{gid}/', 1)[1] for r in rows if isinstance(r, dict) and f'raw/games/{gid}/' in str(r.get('path'))]
        names, dirs = set(inside), tuple(x + '/' for x in inside)
        left = {}
        for base, subs, files in os.walk(folder):
            here = os.path.relpath(base, folder).replace('\\', '/')
            subs[:] = [d for d in subs if (d if here == '.' else f'{here}/{d}') not in names]  # a listed folder counts as one entry
            for x in files:
                rel = os.path.relpath(os.path.join(base, x), folder).replace('\\', '/')
                if x.startswith('manifest') or rel in names or rel.startswith(dirs):
                    continue
                left[rel.split('/')[0]] = left.get(rel.split('/')[0], 0) + 1
        if left:
            unlisted.append(f'{gid}: ' + ', '.join(f'{n} in {k}/' for k, n in sorted(left.items())))
        for r in rows:
            if isinstance(r, dict) and r.get('by') == 'library' and '--files' in sys.argv and not os.path.exists(os.path.join(lib.REPO, r['path'])):
                gone.append(f'{gid}: {r["path"]}')
    bad += show('Raw files without a line in manifest.json (manifest.py --adopt adds plain lines)', unlisted, 'none')
    bad += show('Raw files whose origin nobody wrote down', orphans, 'none')
    if '--files' in sys.argv:
        bad += show('Listed files that are gone', gone, 'none')
    show('Raw folders of games that have no facts yet', strangers, 'none')

    pics = []
    for place in REPORTS:
        for base, dirs, files in os.walk(os.path.join(lib.REPO, place)):
            dirs[:] = [d for d in dirs if d not in ('cache', 'raw', 'node_modules', 'scripts', 'sims') and not d.startswith(('cache-', '.'))]
            rel = os.path.relpath(base, lib.REPO).replace('\\', '/')
            for x in files:
                ext = os.path.splitext(x)[1].lower()
                if ext in MEDIA:
                    pics.append(f'{rel}/{x}: picture, sound or rig file beside a report')
                if ext in ('.md', '.html'):
                    text = open(os.path.join(base, x), encoding='utf-8', errors='replace').read()
                    if x == 'SCHEMA.md':
                        continue
                    for m in re.findall(r'!\[[^\]]*\]\(([^)]+)\)|<img[^>]+src=["\']([^"\']+)', text):
                        link = m[0] or m[1]
                        pics.append(f'{rel}/{x}: shows {link[:80]}' + (' (from a folder with other studios\' files)' if any(t in link for t in THEIRS) else ''))
    bad += show('Pictures inside reports (charts of our own are fine, look at each)', pics, 'none')

    tracked = [p for p in git('ls-files', '-z', '--', 'studio/library', 'docs/research') if os.path.splitext(p)[1].lower() in MEDIA or 'research/raw/' in p or p.endswith('library.sqlite')]
    bad += show('Files in git that belong in raw/ or look like it', tracked, 'none')
    open_ = [p for p in git('ls-files', '-z', '--others', '--exclude-standard', '--', 'studio/library', 'docs/research') if os.path.splitext(p)[1].lower() in MEDIA or 'research/raw/' in p]
    dirs = {}
    for p in open_:
        dirs[os.path.dirname(p)] = dirs.get(os.path.dirname(p), 0) + 1
    bad += show('Pictures and sounds git would take with "git add" (some are our own art; symbol-refs/ is not)', [f'{d}/: {n} files' for d, n in sorted(dirs.items())], 'none')
    print(f'\n{bad} things to look at, {len(missing)} games with gaps. Nothing was changed.')


if __name__ == '__main__':
    main()
