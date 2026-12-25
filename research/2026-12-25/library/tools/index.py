"""Write INDEX.md and the help line under the title of every dossier from what is in the library now. Safe to run again."""
import os, re
import lib

NAMES = {'first': 'Finish these first', 'older ten': 'The older ten', 'sibling': 'Weaker games from the same studios', 'teardown': 'Other games studied for craft'}
WHY = {'first': 'Complete this one first.', 'older ten': 'One of the older ten.', 'sibling': 'Weaker game, kept for comparison.', 'teardown': 'Studied for craft.'}


def help_line(f):
    got = [a for a in f.get('advantages') or [] if isinstance(a, dict)]
    if f.get('advantages') is None:
        text = '**Nobody has checked yet whether this game had help.**'
    elif got:
        text = '**Help it had:** ' + '; '.join(f"{a['type']} ({re.split(r'[:,(]', a['status'])[0].strip().lower()})" for a in got) + '.'
    else:
        text = '**No unfair help found** (not found is not proof).'
    a = f.get('audit') or {}
    if a.get('fairness') is not None:
        text += f" Fairness {a['fairness']} of 3."
    if a.get('usable_for'):
        text += f" Use for: {a['usable_for'].rstrip('.')}."
    return f"{WHY.get(f.get('set'), '')} {text} {(f.get('notes') or '').strip()}".replace('  ', ' ').strip() + ' Learning only; nothing from it goes into our games.'


def dossiers():
    n = 0
    for gid, f, problem in lib.all_games():
        path = os.path.join(lib.GAMES, gid, 'DOSSIER.md')
        if problem or not os.path.exists(path):
            continue
        old = open(path, encoding='utf-8').read()
        lines = old.split('\n')
        i = next((k for k, x in enumerate(lines[1:], 1) if x.strip()), None)
        if i is None or lines[i].startswith('**Rules') or lines[i].startswith('#'):
            lines.insert(1, help_line(f))
        else:
            lines[i] = help_line(f)
        new = '\n'.join(lines)
        if new != old:
            n += 1
            open(path, 'w', encoding='utf-8', newline='\n').write(new)
    return n


def main():
    changed = dossiers()
    rows = {}
    for gid, f, problem in lib.all_games():
        if not problem:
            rows.setdefault(f.get('set'), []).append((lib.completeness(f)[0], f))
    total = sum(map(len, rows.values()))
    out = ['# Research library', '',
           f'Everything we know about {total} games and the subjects around them, in one place on this PC. Learning only: other studios\' pictures, sounds and rigs never go into our games or to GitHub.', '',
           '## What is here',
           '- **games/** one folder per game. `DOSSIER.md` is the readable page, `facts.json` holds the numbers, `rigs.json` every animation and its length.',
           '- **topics/** what we know about a subject, each with its proof: ' + ', '.join(lib.topic_folders()) + '.',
           '- **raw/** lists of the saved study files (pictures, rigs, recordings, rules) and where they are.',
           '- **library.sqlite** the same facts as one database, built by the tools.',
           '- **tools/** the helpers below. How to add new research: [tools/README.md](tools/README.md).', '',
           '## How to ask', 'Open a terminal in F:\\stake and type:', '```',
           'python -X utf8 studio/library/research/tools/ask.py game hard-hat-havoc', 'python -X utf8 studio/library/research/tools/ask.py compare lazy-vampire toon-biker',
           'python -X utf8 studio/library/research/tools/ask.py find "maths.no_win<0.85 and stats.hold>0.6"', 'python -X utf8 studio/library/research/tools/ask.py claims sound',
           'python -X utf8 studio/library/research/tools/ask.py gaps', '```',
           'Or ask Claude in plain words; it uses the same tool. **[!!]** means the game had help (streamer owner, tie to Stake, a push, or a special return), so its player numbers prove nothing about its idea.', '',
           '## How complete each game is',
           'The figure counts 16 parts equally (pay table, symbols, timing, sound and so on). A low figure means "not written down yet", not "bad game".']
    for group in ('first', 'older ten', 'sibling', 'teardown'):
        games = sorted(rows.get(group, []), key=lambda x: (-x[0], x[1]['name']))
        if not games:
            continue
        out += ['', f'### {NAMES[group]}']
        if group == 'teardown':
            out.append(', '.join(f"{f['name']}{' [!!]' if lib.warnings(f) else ''} {p}%" for p, f in games))
            continue
        out += ['| Game | Complete | Fair (0-3) | Still missing |', '|---|---:|---:|---|']
        for p, f in games:
            n = lib.fairness(f)
            out.append(f"| [{f['name']}](games/{f['id']}/DOSSIER.md){' [!!]' if lib.warnings(f) else ''} | {p}% | {'?' if n is None else n} | {', '.join(lib.main_gaps(f)) or 'nothing big'} |")
    out += ['', '## What has been imported']
    listing = os.path.join(lib.TOOLS, 'datasets.csv')
    by = {}
    for r in lib.read_csv(listing) if os.path.exists(listing) else []:
        by.setdefault(r['path'].split('/')[-2] if 'topics/' not in r['path'] else 'topics', []).append(r['name'])
    for folder, names in sorted(by.items()):
        out.append(f'- Tables from **{folder}**: {", ".join(names)}.')
    folder = os.path.join(lib.REPO, 'docs/research/dark-comedy')
    have = {int(m.group(1)): x for x in os.listdir(folder) if (m := re.match(r'(\d+)-.*\.md$', x))}
    out.append('- Finished reports in dark-comedy: ' + ', '.join(f'{n} ({have[n].split("-", 1)[1][:-3].replace("-", " ").lower()})' for n in sorted(have)) + '.')
    out.append('- Not here yet: ' + (', '.join(f'report {n}' for n in range(1, 14) if n not in have) or 'nothing') + '.')
    out += ['', 'When a new report is finished, this one command adds its tables, claims and game facts, rebuilds the database and rewrites this page:', '```',
            'python -X utf8 studio/library/research/tools/ingest.py', '```']
    out += ['', '## Rules', '- Every number has a source and a date. If we do not know, it says so under "gaps".',
            '- These games were picked because they are big or were studied, so they are not a fair sample.', '- The tables come from [SCHEMA.md](SCHEMA.md). This page is written by `tools/index.py`; do not edit it by hand.', '']
    path = os.path.join(lib.LIB, 'INDEX.md')
    text = '\n'.join(out)
    same = os.path.exists(path) and open(path, encoding='utf-8').read() == text
    if not same:
        open(path, 'w', encoding='utf-8', newline='\n').write(text)
    print(f'INDEX.md {"unchanged" if same else "written"}, {changed} dossier lines updated')


if __name__ == '__main__':
    main()
