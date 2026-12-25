# Research library: how it is organised

Started 25 December 2026 on the owner's order: every detail of the games that worked, plus broad outside research, kept on this disk so it can be questioned later. It may become a skill together with our Rigby2D work, ONLY when the owner says so.

```
studio/library/research/
  SCHEMA.md            this file
  INDEX.md             what is here, with links (written by the librarian)
  library.sqlite       built from the files below by tools/build.py; never edited by hand
  games/<studio>__<game>/
    facts.json         numbers and lists (fields below)
    DOSSIER.md         our own words: rules, symbols, act, bonuses, wins, look, motion, sound, why it worked, what we may learn, what we may not copy
  topics/<name>/
    NOTES.md           findings in our own words
    sources.csv        one row per source: id, title, author, year, url, type, access date, quality A/B/C, sample size, what it supports
    claims.csv         one row per claim: id, claim, number, source ids, label MEASURED/SOURCE/OPINION, confidence, limits
  raw/                 NOT in git: study files from free demos and open papers
    games/<studio>__<game>/{screens,video,rig,sheets,symbols,effects,audio,rules,maths}/ + manifest.json (path, what it is, source url, date, size)
    topics/<name>/
```

**facts.json fields** (use null and add the reason in "gaps" when unknown; never guess): id, name, studio, released, theme, tone, premise, style, advantages[], stats{players_30d, players_all, bets, turnover, days_per_player_adj, hold, date}, board{cols, rows, win_type, lines}, modes[{name, price, rtp, max, guarantees}], paytable[{symbol, tier, pays{}}], symbols[{name, tier, picture, frame, idle, land, win}], specials[{name, rule}], act{one_sentence, trigger, changes, number, cap}, bonuses[{name, trigger, spins, rule, retrigger}], maths{no_win, below_price, above_price, median_win, odds{2,5,10,50,100,1000}, bonus_one_in, bonus_avg, bonus_median, sd}, wins[{tier, from_x, seconds, beats}], timing{load, spin, small_win, big_win, bonus_intro}, mascot{body, pieces, bones, meshes, springs, animations[{name, seconds, trigger}], expressions[]}, effects[{event, type, seconds, camera}], sound{files, total_mb, music[{role, seconds, bpm, lufs}], effects[{role, seconds, lufs}], ducking}, screen{board_share, mascot_side, colours[]}, sources[], gaps[]

## Rules
- Reports and dossiers: our own words, numbers and charts. Short quotes only (one per source, under 15 words, with a link).
- raw/ is for study on this PC only: never in our games, never pushed to GitHub, never shared. Only what a free public demo loads by itself, and papers their publisher offers openly. No logins, no paywalls, no bypassing blocks; respect robots.txt.
- Every number carries its source and date. Label MEASURED, SOURCE or OPINION. Say what is missing.
- Creator-backed, special-RTP or promoted games are marked in "advantages" and never counted as proof of demand.
- Nothing meant to exploit vulnerable players. Findings about harm are recorded as limits on our design.
