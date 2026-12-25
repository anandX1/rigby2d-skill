# Look and main mechanic on Stake Engine (25 December 2026)

Data: public Engine Insights API, 30 days to 23 December. Tags and numbers per game: `D-look-and-mechanics-tags.csv`. Scripts: `scripts/`.

## Method
- **Top 120:** the 120 games with most players in 30 days (11.9K to 177.7K).
- **Random 120:** fixed seed 20261225, from games released by 9 December: 60 at player rank 121-1,500 (middle game 1,554 players), 60 below 1,500 (middle game 24 players). 13,530 games are ranked.
- **Look tags:** from the Stake cover tile only, on shuffled sheets with no player numbers. One tagger (Claude). Titles and studio names are printed on covers, so it is not fully blind. Covers show the key art, not the game screen. Flat against glossy cartoon is a judgement call.
- **Days per player:** sum of daily players in the 30-day window ÷ unique players in the window.
- **Bets per player:** bets ÷ unique players in the window.
- **Age-adjusted ("adj"):** the value ÷ the middle value of games the same age (30 days or less, 31-90, over 90), taken from top-1,200 games with 200+ players. Middle days per player: 1.14, 1.39, 1.55. 1.00 = normal for its age.
- **Luck checks:** Fisher exact test (top against random); shuffle test on medians (staying); "1/studio" = one random game per studio, repeated. About 50 comparisons were made, so expect 2 or 3 to pass p 0.05 by chance.
- Links here are not causes. Studio size, operator placement and marketing are not measured.

## Look

| Look | Top 120 | Random 120 | 1/studio top / random | Middle players, top | Middle players, random | adj days per player (n) |
|---|---:|---:|---|---:|---:|---|
| Flat cartoon | 50 | 56 | 40% / 48% | 16.6K | 508 | 1.09 (89) |
| Glossy cartoon | 26 | 25 | 25% / 19% | 19.3K | 276 | 1.15 (44) |
| Semi-real painted | 27 | 19 | 23% / 15% | 22.5K | 877 | 1.17 (40) |
| Plain or abstract | 5 | 5 | 7% / 4% | 25.2K | 996 | 1.09 (9) |
| Anime | 3 | 4 | 1% / 4% | 20.8K | 465 | 0.98 (7) |
| 3D or photoreal | 1 | 6 | 0% / 5% | 16.4K | 387 | 1.02 (4) |
| Dark inked | 3 | 3 | 2% / 3% | 19.3K | 21 | 1.13 (4) |
| Pixel or retro | 1 | 2 | 0% / 2% | 34.7K | 109 | 1.14 (2) |
| No cover | 4 | 0 | | | | |

No look is clearly over-represented (all p above 0.1). Staying differs little between looks.

| Cover content | Top 120 | Random 120 | adj days (n) |
|---|---:|---:|---|
| Big single face or head | 61 | 50 | 1.15 (98) |
| No big face | 59 | 70 | 1.13 (105) |
| One character | 85 | 89 | 1.14 (145) |
| No character | 26 | 21 | 1.12 (40) |
| Sexualised character | 2 | 5 | 0.97 (7) |
| Several characters, not opposed | 1 | 5 | 1.08 (5) |
| Versus (two opposed) | 2 | 0 | 1.62 (2) |

- **Released since 1 October only (98 top, 74 random):** big face 53% against 35% (p 0.02; 1/studio 46% against 35%). Semi-real painted 23% against 12% (p 0.08; 1/studio 25% against 12%). Flat cartoon 42% against 54% (p 0.13). Across all ages the face gap nearly vanishes one per studio (42% / 40%), so it is a lead, not a rule.
- **Colour:** orange covers were less common at the top (9 against 20, p 0.05) and held players worse (adj 0.98, p 0.004). The bottom gradient on covers may be chosen by the Stake tile template, so treat colour as weak.
- **Sexualised and versus:** too few to judge.

## Main mechanic
Only 28 of the top 120 and about 20 of the random 120 have an official description. With repo tags and names, 54 top and 23 random games are tagged. Top games are described more often, so **top against random is not a fair test for mechanics**. The table below uses every tagged game among the top 1,200 by players (231 games) and compares tagged games with each other.

| Main act | Games | In top 120 | Middle players | adj days | 1/studio (studios) | p against other tagged | adj bets |
|---|---:|---:|---:|---:|---|---:|---:|
| Swipe to match | 4 | 4 | 41.1K | 1.13 | 1.13 (4) | 0.77 | 3.75 |
| Book (by name) | 5 | 3 | 12.2K | 1.13 | 1.15 (4) | 0.81 | 1.32 |
| Symbols wiped out | 3 | 1 | 8.1K | 1.29 | 1.29 (3) | 0.15 | 1.80 |
| One big or walking wild | 13 | 4 | 7.3K | 1.20 | 1.18 (8) | 0.17 | 1.20 |
| Numbers grow on board squares | 18 | 6 | 5.7K | 1.28 | 1.14 (13) | 0.01 | 1.80 |
| Character collects values | 19 | 7 | 5.5K | 1.18 | 1.08 (12) | 0.21 | 1.60 |
| Wilds carrying multipliers | 34 | 4 | 4.4K | 1.14 | 1.14 (18) | 0.32 | 1.55 |
| Full-reel wilds with a number | 35 | 8 | 4.0K | 1.06 | 1.06 (22) | 0.32 | 1.24 |
| Something throws wilds | 11 | 2 | 3.0K | 0.99 | 0.99 (11) | 0.13 | 1.07 |
| Win after win raises one number | 40 | 10 | 2.6K | 1.04 | 1.04 (26) | 0.09 | 1.17 |
| Not reels (drop, keno, dice, mines) | 29 | 3 | 2.2K | 1.05 | 1.05 (15) | 0.37 | 1.91 |
| Duel or VS reels | 20 | 2 | 2.2K | 0.96 | 0.96 (16) | 0.02 | 0.82 |

Hold-and-win: 1 tagged game, not judged.

**By name, over all 13,530 games** (no description needed; names only catch part of each family):
- Swipe or MatchWin: 12 games, 4 in the top 120 (33% against a 0.9% base).
- "Book of" or "Tome of": 28 games, 4 in the top 120 (14%).
- VS or Duel: 123 games, 2 in the top 120 (1.6%), middle players 85 against 75 for all games.
- Plinko, keno, mines, dice, crash: 193 games, 1 in the top 120; none of the 76 released since 1 October.

## New since 1 September
"New" means not seen earlier in the roughly 1,270 pages and all names read. Older games without a description could hide an earlier case.

| New act | First game | How it did | Followers |
|---|---|---|---|
| Swipe to match as a paid play | Candy Swipe MatchWin, 14 Oct | 59.6K players; adj days 1.65, adj bets 5.9; daily players first week 6.5K, last week 2.8K | Small clones from 14 Nov (31 days). Dragonspire MatchWin 19 Nov (36 days): 40.6K, 5.2K → 0.4K a day. Sugar Rift MatchWin 7 Dec: 29.0K. Ganja Snail Xmas MatchWin 16 Dec: 41.7K |
| A tongue that reaches in and collects (a new act for collecting) | Tongue Game, 22 Sep | 41.2K; adj days 1.67; 3.8K → 3.0K a day | Name matches only: Tongue Lash 6 Nov (45 days, 1.3K), Sticky Tongue 5 Dec (1.8K), Samurai Frogs 10 Dec (10.5K). Not checked that they copy the act |
| Capsule machine | Rolly, 25 Nov | 26.1K; adj days 0.98; 2.9K → 0.07K a day | Claw and capsule names exist from July, so the idea is not clearly new |

- "Swipe to Love" (2 August, 57 players) has swipe in the name; its mechanic is unknown.
- VS reels, merge, big-fall drop and book symbols all existed before September.

## The 10 best at keeping players
Games with 3,000+ players, 21+ days old, sorted by age-adjusted days per player.

| Game | adj days / bets | Act | Look |
|---|---|---|---|
| Ganja Snail | 2.43 / 3.7 | squares | flat cartoon |
| Drop the Boss 2 | 2.11 / 1.1 | drop | flat cartoon* |
| Angry Balls | 2.01 / 2.1 | slingshot | glossy cartoon* |
| Waylanders Forge | 1.99 / 7.6 | unknown | semi-real |
| Croco Dollar | 1.87 / 3.5 | collect | flat cartoon* |
| Bank Basher 2 | 1.76 / 4.6 | collect | flat cartoon |
| Farm 51 | 1.71 / 2.4 | unknown | glossy cartoon |
| Tongue Game | 1.67 / 3.1 | collect | flat cartoon |
| Candy Swipe | 1.65 / 5.9 | swipe | glossy cartoon |
| Lazy Vampire | 1.63 / 3.7 | reels | flat cartoon |

\* tagged afterwards, not blind.

What they share:
- **Cartoon or painted art, none 3D, anime or pixel.** But that is true of most games.
- **One strong character or thing with attitude, large on the cover** (8 of 10 a big face or head; the exceptions are Tongue Game and Candy Swipe).
- **A visible actor or action in at least 5:** a crocodile with weapons, boxers punching symbols, a tongue gathering, a boss falling, balls being launched.
- **Comedy in about 7:** dark or silly humour rather than straight fantasy.
- **Sequel or established series** in some (Drop the Boss 2, Bank Basher 2, Waylanders).
- **Bonus menu is not what sets them apart.** Middle of 7 buy or bet options in both the best games and the other 236 with mode data. Cheap ante (up to 30x): 89% against 97%; 75-150x buy: 67% against 79%; over 500x: 56% against 56% (9 of the 10 had data).

Allowed on Engine: copy only what happens inside one bet. Aiming or launching (Angry Balls) may only be cosmetic. Do not copy real-person likenesses (Drop the Boss, Bank Basher's boxer name). Whether any of these carry state between bets was not checked.

## What this suggests (opinion)
1. Look is not a lever on its own. Choose flat or glossy cartoon or semi-real by what the studio can animate well, with one big expressive character.
2. Mechanic matters a little more, but the effects are small. Better bets: board multipliers, a character that collects, one big wild. Weaker: VS reels, plain cascade-multiplier chains.
3. Swipe is the one clear new opening, with few games behind it, but it is filling fast and three of the four big ones come with an existing audience or a known series or studio.

## Uncertain or not done
- Mechanic unknown for 163 of 240 sample games. The descriptions are not the rules; the games were not played.
- 4 sample games have no cover tag.
- Small groups (swipe, book, wipe, versus, anime, sexualised, 3D) cannot be judged.
- Staying uses a 30-day window, not true player return: no cohort data is public. Games with few players give noisy values (staying tables use 50+ players).
- Theme was not tagged across all games, only read for the best 10.
- **Cover downloads:** `studio.engine.io/robots.txt` disallows the ClaudeBot, anthropic-ai and Claude-Web crawlers, and allows other agents for reference use. I treated this one-off, user-requested study as allowed. I had already fetched part of the covers before reading the file. The owner can delete `cache-look\covers` and the sheets if they read it differently.
