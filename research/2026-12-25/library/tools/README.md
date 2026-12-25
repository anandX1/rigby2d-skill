# Tools of the research library

For people and agents. Run everything from `F:\stake` with `python -X utf8 studio/library/research/tools/<name>`. All tools are safe to run again.

| Tool | What it does | Time |
|---|---|---|
| `ask.py` | answers questions, see [INDEX.md](../INDEX.md) | 1 s |
| `ingest.py` | **the one command after new research**: takes in finished tables and facts, rebuilds the database and INDEX.md. `--dry` only shows what it would do | under 1 min |
| `check.py` | what is missing, unsourced or in the wrong place. `--all` for every line, `--files` also looks for listed files that are gone. Changes nothing | 5 s to 3 min |
| `build.py` | makes `library.sqlite` from the files. `--all` lists every problem | 20 s |
| `manifest.py` | lists the raw study files per game. `--adopt` also lists loose files in `raw/` that nobody described | 40 s |
| `autofill.py`, `from_rigs.py`, `seed_games.py` | fill numbers from the maths atlas, the category tables and the rig files. Only empty fields change, except player numbers | 1 min |
| `index.py` | writes INDEX.md and the help line in every dossier. `ingest.py` calls it | 5 s |

## Adding new research
1. **Reports** stay where they are (`docs/research/<folder>/`). `ingest.py` reads the tables beside them and never changes them.
2. **Any table (.csv)** beside a report in dark-comedy, flirty-comedy, growing-board, physical-comedy, engine-trends or category-dec25 becomes a searchable table: `ask.py table <name> <word>`. A new folder: add its name to `FOLDERS` in `ingest.py`.
3. **Claims and sources.** A table with the columns of `claims.csv` or `sources.csv` (see [SCHEMA.md](../SCHEMA.md)) goes to `topics/<folder>/`. Or write straight into `topics/<name>/`.
4. **Facts about games.** Save a file whose name ends in `facts-for-library.json` or `facts-for-library.csv` beside the report. Only empty fields are filled, nothing is overwritten; values that differ from ours are printed. An unknown game id starts a new game folder, so check the spelling.
   - json: `{"twist__40-tongue-game": {"sound": {"files": 1}, "sources": [{"id": "r9", "what": "report 9", "path": "docs/research/dark-comedy/9-SOUND.md", "date": "2026-12-25", "label": "MEASURED", "fields": ["sound"]}], "gaps": ["..."]}}`
   - csv: columns `game, field, value, source, date, label`, for example `twist__40-tongue-game, sound.files, 1, docs/research/dark-comedy/9-SOUND.md, 2026-12-25, MEASURED`
5. **Raw files** go to `raw/games/<id>/<kind>/` with a line in that folder's `manifest.json`: `path, what, source_url, date, size`. Missing lines: `manifest.py --adopt`.
6. **A new game:** add it to `SEED` in `seed_games.py`, then run `autofill.py`.
7. Then run `ingest.py`, and `check.py` when you have a minute.

Two agents must not run `ingest.py` or `build.py` at the same moment.

## How facts.json is filled in
- `null` or empty = we do not know. Never guess: write a line in `gaps`.
- `sources`: each entry covers the fields named in its `fields` list. A number no source covers is reported by `check.py`.
- `advantages`: `null` = nobody checked, `[]` = checked, nothing found, otherwise one entry per kind of help with its grade and link. `audit` holds the fairness score (0 to 3) and what the game may be used for.
- `not_applicable`: parts a game cannot have (a drop game has no pay table). They do not lower its score.
- `maths`: shares run from 0 to 1, for a spin of the base game. `odds.100` = chance of 100 times the bet or more. `median_win_band` = the middle paid result. `bonus_avg` = return times price, in bets. `sd` = spread of results in bets.
- `stats.hold` = last week's players against the first full week. `days_per_player_adj` = days played per player against games of the same age, 1 = normal.
- `mascot.pieces` counts every slot in the rig, `visible_pieces` what is seen. In `wins`, a "hold" is one loop.
- `modes_by_volatility`: games that let the player choose how wild it is.
- `set`: first, older ten, sibling or teardown.

## Rules
Other studios' pictures, sounds and rigs stay in `raw/` or the study folders git ignores. Never in our games, never on GitHub. Reports hold our own words, numbers and charts.
