# Research library

Everything we know about 79 games and the subjects around them, in one place on this PC. Learning only: other studios' pictures, sounds and rigs never go into our games or to GitHub.

## What is here
- **games/** one folder per game. `DOSSIER.md` is the readable page, `facts.json` holds the numbers, `rigs.json` every animation and its length.
- **topics/** what we know about a subject, each with its proof: acts, casual-games, comedy, community, craft, engine-rules, industry, look, market, mascots, maths, mechanics, science, sound.
- **raw/** lists of the saved study files (pictures, rigs, recordings, rules) and where they are.
- **library.sqlite** the same facts as one database, built by the tools.
- **tools/** the helpers below. How to add new research: [tools/README.md](tools/README.md).

## How to ask
Open a terminal in F:\stake and type:
```
python -X utf8 studio/library/research/tools/ask.py game hard-hat-havoc
python -X utf8 studio/library/research/tools/ask.py compare lazy-vampire toon-biker
python -X utf8 studio/library/research/tools/ask.py find "maths.no_win<0.85 and stats.hold>0.6"
python -X utf8 studio/library/research/tools/ask.py claims sound
python -X utf8 studio/library/research/tools/ask.py gaps
```
Or ask Claude in plain words; it uses the same tool. **[!!]** means the game had help (streamer owner, tie to Stake, a push, or a special return), so its player numbers prove nothing about its idea.

## How complete each game is
The figure counts 16 parts equally (pay table, symbols, timing, sound and so on). A low figure means "not written down yet", not "bad game".

### Finish these first
| Game | Complete | Fair (0-3) | Still missing |
|---|---:|---:|---|
| [HARD HAT HAVOC](games/vandal__hard-hat-havoc/DOSSIER.md) | 49% | 2 | paytable, symbols, maths, wins, timing, mascot, effects, sound, screen |
| [Drop The Boss](games/mirror-image-gaming__drop-the-boss/DOSSIER.md) [!!] | 48% | 2 | maths, wins, timing, mascot, effects, sound, screen |
| [Angry Balls](games/coreffect-interactive__angry-balls/DOSSIER.md) | 47% | 2 | maths, wins, timing, mascot, effects, sound, screen |
| [Immortal](games/terminal-games__immortal/DOSSIER.md) [!!] | 46% | 1 | paytable, symbols, maths, wins, timing, mascot, effects, sound, screen |
| [Motherclucker](games/terminal-games__motherclucker/DOSSIER.md) [!!] | 45% | 2 | paytable, symbols, maths, wins, timing, mascot, effects, sound, screen |
| [Plinko 100000](games/lk7__plinko-100000/DOSSIER.md) | 45% | 3 | maths, wins, timing, effects, sound, screen |
| [The Deep](games/black-coffee-studios__the-kraken/DOSSIER.md) | 37% | 2 | paytable, symbols, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Dead Canyon](games/daedalus__dead-canyon/DOSSIER.md) [!!] | 26% | 2 | board, paytable, symbols, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Grease Monkey](games/black-coffee-studios__grease-monkey/DOSSIER.md) | 19% | 2 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |

### The older ten
| Game | Complete | Fair (0-3) | Still missing |
|---|---:|---:|---|
| [Lazy Vampire](games/paperclip__lazy-vampire/DOSSIER.md) [!!] | 90% | 0 | nothing big |
| [Ganja Snail](games/donut-gaming__ganja-snail/DOSSIER.md) [!!] | 84% | 0 | timing |
| [Bank Basher 2 Vegas](games/twist__48-bank-basher-2/DOSSIER.md) [!!] | 77% | 0 | paytable, timing |
| [Tongue Game](games/twist__40-tongue-game/DOSSIER.md) [!!] | 77% | 0 | paytable, wins, timing |
| [Candy Swipe MatchWin™](games/coreffect-interactive__candy-swipe/DOSSIER.md) [!!] | 68% | 1 | symbols, wins, timing, mascot, sound |
| [Odins Vault](games/valkyrie__odins-vault/DOSSIER.md) [!!] | 66% | 0 | paytable, timing, sound, screen |
| [Rack City Baddies](games/donut-gaming__rack-city-baddies/DOSSIER.md) [!!] | 49% | 0 | paytable, symbols, wins, timing, mascot, effects, sound, screen |
| [Drop the Boss 2: Maralago](games/mirror-image-gaming__drop-the-boss-2-maralago/DOSSIER.md) [!!] | 48% | 0 | maths, wins, timing, mascot, effects, sound, screen |
| [Midas Squares](games/paperclip__midas-squares/DOSSIER.md) [!!] | 48% | 0 | paytable, symbols, wins, timing, mascot, effects, sound, screen |
| [Haunted Duels](games/evoslot__haunted_duels/DOSSIER.md) [!!] | 47% | 0 | paytable, symbols, wins, timing, mascot, effects, sound, screen |

### Weaker games from the same studios
| Game | Complete | Fair (0-3) | Still missing |
|---|---:|---:|---|
| [Samurai Dogs 2](games/twist__58-samurai-dogs-2/DOSSIER.md) [!!] | 43% | 0 | paytable, symbols, maths, wins, timing, mascot, effects, sound, screen |
| [Gym Rat](games/donut-gaming__gym-rat/DOSSIER.md) [!!] | 41% | 0 | paytable, symbols, maths, wins, timing, mascot, effects, sound, screen |
| [Bouncy Skelly](games/coreffect-interactive__bouncy-skelly/DOSSIER.md) [!!] | 25% | 2 | specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Drop The Neta](games/mirror-image-gaming__drop-the-neta/DOSSIER.md) | 20% | 2 | modes, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Gates of Destiny](games/donut-gaming__gates-of-love/DOSSIER.md) [!!] | 19% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Cattle Clash](games/donut-gaming__cattle-clash/DOSSIER.md) [!!] | 18% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Tiki Wiki Wild](games/valkyrie__tiki-wiki-wild/DOSSIER.md) [!!] | 18% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Zephyrs Blessing](games/paperclip__zephyrs-blessing/DOSSIER.md) [!!] | 18% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Clock](games/twist__46-clock/DOSSIER.md) [!!] | 17% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [PumpOween](games/evoslot__pumpoween/DOSSIER.md) [!!] | 16% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |
| [Toon Biker](games/paperclip__toon-biker/DOSSIER.md) [!!] | 16% | 0 | board, paytable, symbols, specials, act, bonuses, maths, wins, timing, mascot, effects, sound, screen |

### Other games studied for craft
Hot Tub Kuck [!!] 67%, Lazy Viking [!!] 67%, Xmas Xpand [!!] 67%, Phoenix 2000 [!!] 66%, Alice [!!] 64%, Glitch World [!!] 64%, Zeus Dash [!!] 62%, Deal with the Devil [!!] 61%, Toon Sailor [!!] 60%, Stinking Rich [!!] 58%, Goat God [!!] 57%, XXXL [!!] 57%, Chonk [!!] 53%, Soul Strings [!!] 53%, Arch Angel [!!] 52%, Hooked [!!] 52%, Rivals [!!] 51%, Snippet [!!] 51%, Day Zero Outbreak [!!] 50%, Waylanders Forge [!!] 50%, Kraken Slayer [!!] 47%, Apocalypse [!!] 46%, Pop Up Atlas [!!] 45%, Retail Rampage [!!] 45%, Super Aces [!!] 45%, chop [!!] 44%, Joe 43%, Private Jet [!!] 43%, Sugar Nana [!!] 43%, Minedrop 2 [!!] 42%, Candy Dash 2 [!!] 41%, Lazy Santa [!!] 41%, Golden Scales [!!] 40%, Santa Vs Kramp 40%, Cut N Crash [!!] 38%, Puppetmaster [!!] 38%, Underworld 2 [!!] 38%, Fat Streamer [!!] 37%, Graffiti Ways [!!] 35%, Kaiju Crashout [!!] 33%, Santa Paws [!!] 33%, Fenrir Unchained [!!] 28%, Gingy House [!!] 28%, Dr Cheddar [!!] 27%, Super Team [!!] 24%, Porky 23%, Hellborn [!!] 21%, Ink Fold [!!] 20%, Jack In The Box [!!] 12%

## What has been imported
- Tables from **category-dec25**: b_sample_launches, c_studio_releases, d_look_and_mechanics_tags, games_tagged.
- Tables from **dark-comedy**: acts_by_game, failure_rates, acts, advantages, animation, art_effects, census, clean_timeline, games_master, industry, maths_proven, screens, situations, sound, taken, timeline.
- Tables from **engine-trends**: scored_games.
- Tables from **flirty-comedy**: flirty_comedy_census.
- Tables from **growing-board**: games.
- Tables from **physical-comedy**: physical_comedy_games.
- Tables from **topics**: casual_games_acts, community_statements, industry_charts, industry_cohort_pragmatic_2019_2021.
- Finished reports in dark-comedy: 1 (engine census), 2 (industry), 3 (comedy), 4 (acts), 5 (mechanics), 6 (screens), 7 (sound), 8 (animation), 9 (statistics), 10 (maths proven), 11 (art effects), 12 (why they worked), 13 (advantage audit), 14 (why clean games worked), 15 (player bursts).
- Not here yet: nothing.

When a new report is finished, this one command adds its tables, claims and game facts, rebuilds the database and rewrites this page:
```
python -X utf8 studio/library/research/tools/ingest.py
```

## Rules
- Every number has a source and a date. If we do not know, it says so under "gaps".
- These games were picked because they are big or were studied, so they are not a fair sample.
- The tables come from [SCHEMA.md](SCHEMA.md). This page is written by `tools/index.py`; do not edit it by hand.
