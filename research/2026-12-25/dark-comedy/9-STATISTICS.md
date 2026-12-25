# 9 · What can a small studio control?

25 December 2026. Numbers are MEASURED from the public [Engine Insights API](https://stake-engine.com/api/insights/directory) and the public [circus.fyi demo pages](https://circus.fyi/casinos/demo), unless marked OPINION. Files: [games-master.csv](games-master.csv) (6,754 games, 135 columns), [9-failure-rates.csv](9-failure-rates.csv) (every row behind part 1), scripts in `scripts/stats/`.

## 1. What fails least for a small studio with no ties?

**No game type opens better.** What differs is what is left after two months.

1. **Almost everything fades.** Of 4,840 such games at least 60 days old, 21 (0.4%) still have 1,000 players a month and 95 (2%) have 300. The middle game has 10.
2. **Keno, dice, mines, table games and plinko fail least over time.** 18.5% of the non-reel games still have 300+ players a month (29 of 157), against 1.4% of the rest (66 of 4,683). They are 2.3% of releases and 11 of the 21 games that still have 1,000+.
3. **They are not hits.** Fewer pass 1,000 players at launch, and the middle survivor has 717 players a month (highest 3,014).
4. **It holds inside the same studio** (64 studios made both kinds): same launch (-3%, range -24 to +23), then 4.5 times the players in the last 30 days (3.0 to 6.7).
5. **For reel slots, low settings fail most at launch:** max win under 5,000x, volatility (SD) under 12, or fewer than 6 modes. **Later on, only a max win of 50,000x or more** goes with more steady players, also inside the same studio.
6. **Releasing now is much harder.** 86% of games released October 2025 to June 2026 passed 1,000 players in a month. In November 2026 it was 13%.

| Result | Size (95% range), 1 = as expected | How firm |
|---|---|---|
| Non-reel games keep 300+ players after 60 days | 5.5 (3.7-7.9) | **Firm.** Same studio, small studios, normal RTP, early and late releases all agree |
| Non-reel games pass 1,000 at launch less often | 0.79 (0.67-0.90) | Medium. No difference inside one studio |
| Max win under 5,000x passes 1,000 less often | 0.78 (0.68-0.86) | **Firm** at launch |
| Volatility under SD 8 passes 1,000 less often | 0.76 (0.68-0.83) | **Firm** at launch, fades later |
| Up to 4 modes passes 1,000 less often | 0.60 (0.47-0.73) | Firm between studios, autumn 2026 only. Not shown inside one studio |
| Max win 25,000-49,999x; 50,000x+ | 1.10 (1.02-1.18); 1.17 (1.02-1.33) | Medium. A small gain |
| Horror name passes 1,000 more often | 1.21 (1.10-1.31) | Firm at launch. No extra steady players later |
| Sport name passes 1,000 less often | 0.58 (0.44-0.72) | **Firm** at launch |
| Hold and win, swipe, burst (described games) | 1 of 38 passed 1,000, about 10 expected | A lead only, very few games |
| Any main act | 22 games in all | **Cannot be answered** |

### Do the results hold when success means steady daily players?

**Number games and very big top wins hold. Volatility, horror and myth do not.** One-off jumps can fake a hit: Hard Hat Havoc got most of its players on two days ([details](../physical-comedy/PHYSICAL.md)). So we repeated the tests on daily players in the last 30 days, for games at least 45 days old. Launch days never count.

"n.c." = not clear, could be luck. Brackets are 95% ranges. Settings use reel-type games only. The 25 parameters were corrected together; joke names just miss that bar (q = 0.06).

| Finding | At launch | Steady players, all | Same studio | Untied studios | Verdict |
|---|---:|---:|---:|---:|---|
| Number, table or plinko game | -21% | +421% (279 to 616) | +305% (187 to 472) | +503% (345 to 716) | **Holds everywhere** |
| Max win 50,000x+ | +33% | +82% (37 to 141) | +81% (39 to 136) | +56% (24 to 95) | **Holds**, also in small studios (+84%; same studio +44%, 2 to 103) |
| Follow-up to an own game | +31% | +46% (16 to 82) | +46% (18 to 81) | +43% (10 to 87) | Holds, but n.c. for small studios (+28%) |
| Classic reel names (777, fruit, wheel) | -13% n.c. | +121% (54 to 217) | +158% (88 to 253) | +144% (69 to 251) | Holds, but only 72 games and tiny numbers |
| Joke or meme name | +13% n.c. | +33% (2 to 73) | +23% n.c. | +38% (9 to 76) | Leans up in every run |
| **Return of 96.7%** against 95.9-96.6% | +44% | +132% (67 to 221) | **+13% n.c.** (-20 to +60) | +52% (14 to 102) | Between studios only |
| **Modes**, 5 to 7 | +13% | +42% (22 to 64) | **-7% n.c.** | +37% (19 to 57) | Between studios only |
| **Volatility**, SD 10 to 27 | +36% | +22% (8 to 37) | **+5% n.c.** | **+7% n.c.** | A launch effect. Fades |
| **Fewer tiny wins** (from 28% down to 14% of spins) | +3% n.c. | +19% (3 to 38) | +11% n.c. | +15% n.c. | Leans up, small |
| **Horror** name | +26% | **+2% n.c.** | -12% (-22 to -2) | -5% n.c. | Gone |
| **Myth** name | +1% n.c. | **+2% n.c.** | -8% n.c. | -5% n.c. | Nothing |
| Later game in the same week | -8% | -2% n.c. | +1% n.c. | -2% n.c. | Hurts the launch only |

- **Days 14 to 27 tell much the same story** (about 500 random games): volatility +20% (same studio -3%), 96.7% return +44% (+9%), modes +14% (+6%), max win 50,000x+ +29% (+32% n.c.). Max win from 5,000x to 25,000x is not clear there.
- **Big top wins lift the average, not the number of survivors.** Only 3 of 161 untied 50,000x+ games average 20 players a day, as expected. This result is also less certain than the one on number games: among clean games of the same studio it is +37% (-4 to +96). Number games: 21 of 178, where 4.6 were expected.
- **Leaving out the jump games changes these results by 3 points at most.** 33 games had a one-off jump in the last 90 days (1,500+ players in a day, at least five times the week before).
- **But jumps do inflate the hit list.** Of 14 untied games with 10,000+ players released since 25 September, 5 were one-off jumps: Hard Hat Havoc, Golem Mine, Ignite Turkey, King Cranium and DOM. Of 62 with 5,000+, 13 were. Older games cannot be checked, because daily data reaches back only 90 days.

### Who is counted

Studios with no confirmed or likely creator or Stake tie in [the audit](13-ADVANTAGE-AUDIT.md), and no earlier game that reached 10,000 players in a month. Released October 2025 to November 2026: 8,386 games, 2,467 studios. 41% passed 1,000 players in a month, 3.8% passed 5,000, 1.07% (90) passed 10,000.

**With the shared-push group the answer is the same.** It adds only 7 games, the first game of each of those seven studios. All 7 passed 10,000, which is itself unusual.

**"Expected"** is what games of the same release week and studio size did. Launches changed sharply in late September, so raw shares mislead. "4x normal" means four times the launch players normal for that studio's size and week.

### By type, taken from the name (all games)

| Type | Games (studios) | Passed 1,000: seen / expected | Times expected, one vote per studio | Passed 5,000 | Passed 10,000 | 4x normal | Still 300+ a month after 60 days: seen / expected | Times expected | Days per player against age (games) |
|---|---:|---:|---|---:|---:|---:|---:|---|---:|
| No type word in the name (nearly all reel slots) | 8167 (2431) | 3342 / 3320 (41%) | 0.96 (0.92-0.99) | 297 / 297.6 | 83 / 83.1 | 549 / 547.9 | 65 / 89.4 of 4664 | 0.70 (0.48-0.94) | 0.99 (401) |
| **Keno, mines, dice** | 79 (52) | 39 / 47 (49%) | 0.79 (0.59-0.97) | 6 / 6.6 | 2 / 2.5 | 3 / 4.4 | 15 / 2.4 of 62 | 6.31 (3.53-10.40) | 1.03 (23) |
| **Table games** | 39 (24) | 15 / 25 (38%) | 0.62 (0.39-0.84) | 3 / 3.0 | 1 / 0.7 | 1 / 1.7 | 8 / 1.1 of 34 | 7.48 (3.23-14.74) | 0.91 (11) |
| **Plinko** | 48 (38) | 28 / 35 (58%) | 0.77 (0.60-0.93) | 7 / 6.2 | 2 / 2.6 | 4 / 2.1 | 5 / 1.3 of 44 | 3.97 (1.29-9.26) | 1.04 (8) |
| Crash or "drop the..." | 23 (20) | 10 / 11 (43%) | 0.95 (0.60-1.28) | 1 / 1.6 | 0 / 0.4 | 0 / 1.6 | 0 / 0.5 of 15 | 0.00 (0.00-7.46) | - |
| Scratch cards | 4 (4) | too few | - | - | - | - | - | - | - |
| "Cluster" in the name | 21 (21) | 18 / 14 (86%) | 1.28 (1.08-1.50) | 2 / 1.4 | 1 / 0.5 | 2 / 0.8 | 1 / 0.3 of 18 | 3.59 (0.09-20.02) | - |
| **All non-reel types together** | 193 (119) | 94 / 120 (49%) | 0.79 (0.67-0.90) | 18 / 18.0 | 6 / 6.4 | 8 / 10.1 | 29 / 5.3 of 157 | 5.49 (3.67-7.88) | 1.03 (44) |

- **The lasting result holds** with normal RTP only (17 seen, 2.5 expected), small studios only (24 / 4.3), without extreme-bet games (22 / 3.3), and in both early (15 / 3.5) and late releases (14 / 1.7). Plinko alone (5 / 1.3) is not firm by itself.
- **Turnover in the last 30 days** is about 15 times that of other untied games of the same week (range 7 to 29). The middle amounts are small: $5,953 against $349.
- **People do not come back on more days** (1.03 of normal). These games keep getting players, and we cannot see why. Search by game type, long low-stake play (65% more bets per player) or a category page are guesses.
- **Crash and "drop the..." games are not part of this.** None of 15 still has 300 players. Drop the Boss is one case, not a pattern.
- **Cluster is not proven.** Games with "cluster" in the name did better, games described as cluster did not.

### By type, described games only

Only about 400 of these games have a public description, and popular games are described more often. Compare each row with its own "expected", not with the table above.

| Type | Games (studios) | Passed 1,000: seen / expected | Times expected, one vote per studio | Passed 5,000 | Passed 10,000 | 4x normal | Still 300+ a month after 60 days: seen / expected | Times expected | Days per player against age (games) |
|---|---:|---:|---|---:|---:|---:|---:|---|---:|
| Plain reel slots | 204 (131) | 90 / 75 (44%) | 1.20 (1.01-1.42) | 13 / 11.2 | 6 / 4.9 | 48 / 38.5 | 8 / 7.8 of 61 | 1.03 (0.44-2.02) | 0.99 (37) |
| Cluster | 79 (59) | 22 / 25 (28%) | 0.83 (0.55-1.09) | 2 / 2.4 | 0 / 0.7 | 13 / 12.7 | 1 / 1.3 of 20 | 0.77 (0.02-4.29) | - |
| Growing board | 29 (28) | 12 / 10 (41%) | 1.21 (0.85-1.58) | 2 / 2.2 | 2 / 2.0 | 6 / 4.7 | 0 / 0.3 of 7 | 0.00 (0.00-11.07) | 1.12 (4) |
| Hold and win | 15 (15) | 1 / 5 (7%) | 0.22 (0.01-1.22) | 0 / 0.1 | 0 / 0.0 | 0 / 1.9 | 0 / 0.1 of 5 | 0.00 (0.00-27.67) | - |
| Swipe or swap | 10 (10) | 0 / 2 (0%) | 0.00 (0.00-1.49) | 0 / 0.1 | 0 / 0.1 | 0 / 2.2 | 0 / 0.0 of 0 | - | - |
| Burst or drop | 13 (10) | 0 / 3 (0%) | 0.00 (0.00-1.29) | 0 / 0.2 | 0 / 0.1 | 0 / 2.1 | 0 / 0.3 of 3 | 0.00 (0.00-11.07) | - |

**By main act: cannot be answered.** Only 22 of the games in [5-acts-by-game.csv](5-acts-by-game.csv) come from untied studios without an earlier hit. 2 passed 1,000 (5.1 expected). No act has more than 4 games.

### By maths setting

Max win, volatility and RTP use the random sample. Prices use September to November 2026. The max win, modes and price rows leave out plinko, number and table games.

| Setting | Games | Passed 1,000: seen / expected | Times expected (95%) | 4x normal: seen / expected | Still 300+: seen / expected | Days per player against age (games) |
|---|---:|---:|---|---:|---:|---:|
| Max win: under 5,000x | 229 | 161 / 192 | 0.78 (0.68-0.86) | 3 / 7 | 3 / 2.8 | 1.32 (6) |
| Max win: 5,000-9,999x | 392 | 303 / 315 | 0.94 (0.87-0.99) | 7 / 12 | 0 / 3.5 | - |
| Max win: 10,000-14,999x | 516 | 377 / 367 | 0.98 (0.93-1.05) | 18 / 19 | 2 / 4.4 | 1.01 (14) |
| Max win: 15,000-24,999x | 282 | 175 / 176 | 0.98 (0.90-1.07) | 9 / 12 | 3 / 1.8 | 0.99 (6) |
| Max win: 25,000-49,999x | 374 | 213 / 195 | 1.10 (1.02-1.18) | 22 / 18 | 10 / 3.6 | 1.01 (19) |
| Max win: 50,000x+ | 206 | 91 / 76 | 1.17 (1.02-1.33) | 22 / 14 | 0 / 2.0 | 1.00 (10) |
| Volatility: SD under 8 | 410 | 257 / 321 | 0.76 (0.68-0.83) | 11 / 14 | 14 / 10.7 | 0.95 (23) |
| Volatility: 8-12 | 401 | 280 / 294 | 0.89 (0.82-0.96) | 4 / 13 | 4 / 7.0 | 1.12 (6) |
| Volatility: 12-17 | 399 | 282 / 263 | 1.05 (0.99-1.11) | 9 / 15 | 4 / 5.7 | 1.10 (6) |
| Volatility: 17-23 | 324 | 215 / 194 | 1.12 (1.05-1.19) | 15 / 15 | 5 / 4.4 | 0.94 (13) |
| Volatility: 23-30 | 227 | 141 / 132 | 1.03 (0.93-1.12) | 11 / 10 | 3 / 3.4 | 0.99 (11) |
| Volatility: 30-45 | 287 | 178 / 151 | 1.16 (1.06-1.25) | 23 / 14 | 5 / 3.6 | 1.04 (16) |
| Volatility: 45+ | 123 | 66 / 65 | 1.04 (0.90-1.20) | 15 / 6 | 1 / 1.2 | 1.03 (4) |
| RTP: under 95.9 | 303 | 226 / 225 | 0.94 (0.86-1.03) | 4 / 7 | 3 / 6.0 | - |
| RTP: 96.0 | 811 | 548 / 538 | 1.00 (0.94-1.06) | 35 / 31 | 10 / 14.3 | 1.04 (25) |
| RTP: 96.1-96.2 | 189 | 121 / 121 | 0.99 (0.89-1.08) | 5 / 9 | 1 / 3.9 | 0.85 (6) |
| RTP: 96.3-96.4 | 129 | 76 / 79 | 0.91 (0.78-1.03) | 0 / 6 | 3 / 2.4 | 0.99 (5) |
| RTP: 96.5-96.6 | 407 | 222 / 226 | 0.94 (0.86-1.02) | 20 / 19 | 8 / 5.5 | 1.01 (18) |
| RTP: 96.7-96.8 | 197 | 99 / 85 | 1.24 (1.06-1.43) | 23 / 12 | 7 / 2.8 | 1.00 (17) |
| RTP: over 96.8 | 200 | 148 / 166 | 0.91 (0.84-0.98) | 4 / 7 | 9 / 6.0 | 0.95 (14) |
| Modes: up to 4 | 102 | 42 / 66 | 0.60 (0.47-0.73) | 5 / 24 | 0 / 3.2 | 0.96 (4) |
| Modes: 5 | 226 | 134 / 151 | 0.82 (0.72-0.91) | 45 / 54 | 2 / 5.8 | 1.00 (17) |
| Modes: 6 | 378 | 255 / 255 | 0.93 (0.84-1.00) | 85 / 97 | 11 / 11.5 | 1.01 (43) |
| Modes: 7 | 337 | 253 / 233 | 1.02 (0.93-1.09) | 103 / 96 | 10 / 10.6 | 1.08 (59) |
| Modes: 8+ | 275 | 195 / 173 | 0.98 (0.87-1.11) | 119 / 86 | 14 / 5.8 | 1.06 (74) |
| Lowest price above 1x: 1.1-2x | 521 | 319 / 338 | 0.85 (0.78-0.92) | 121 / 148 | 13 / 13.5 | 1.00 (76) |
| Lowest price above 1x: 2-5x | 698 | 504 / 473 | 0.97 (0.90-1.03) | 219 / 184 | 24 / 20.3 | 1.06 (119) |
| Lowest price above 1x: 5-74x | 53 | 27 / 35 | 0.79 (0.58-0.98) | 7 / 13 | 0 / 1.4 | - |
| Lowest price above 1x: 75x+ | 46 | 29 / 32 | 0.79 (0.58-1.00) | 10 / 12 | 0 / 1.8 | - |
| Dearest price: up to 150x | 53 | 22 / 35 | 0.59 (0.38-0.79) | 6 / 14 | 0 / 1.8 | - |
| Dearest price: 151-300x | 259 | 158 / 168 | 0.92 (0.83-1.01) | 43 / 64 | 6 / 6.8 | 1.08 (31) |
| Dearest price: 301-500x | 525 | 356 / 352 | 0.94 (0.87-1.00) | 154 / 142 | 10 / 13.0 | 1.02 (79) |
| Dearest price: 501-1,000x | 424 | 301 / 286 | 0.95 (0.86-1.02) | 129 / 118 | 18 / 13.4 | 1.05 (75) |
| Dearest price: over 1,000x | 57 | 42 / 38 | 1.03 (0.85-1.21) | 25 / 19 | 3 / 2.0 | 1.12 (10) |
| Empty spins: under 55% | 169 | 105 / 111 | 0.87 (0.75-0.99) | 44 / 52 | 5 / 5.2 | 0.94 (22) |
| Empty spins: 55-65% | 285 | 187 / 189 | 0.95 (0.86-1.04) | 76 / 75 | 1 / 7.0 | 1.02 (34) |
| Empty spins: 65-72% | 373 | 224 / 245 | 0.86 (0.78-0.94) | 86 / 97 | 12 / 10.2 | 1.02 (58) |
| Empty spins: 72-80% | 331 | 236 / 219 | 0.98 (0.90-1.06) | 95 / 93 | 9 / 9.2 | 1.05 (47) |
| Empty spins: 80-88% | 121 | 90 / 86 | 0.99 (0.86-1.11) | 40 / 30 | 8 / 4.5 | 1.07 (26) |
| Empty spins: 88%+ | 52 | 43 / 35 | 1.25 (1.08-1.47) | 17 / 11 | 3 / 1.9 | 1.16 (11) |
| Crumbs: under 2% | 32 | 25 / 25 | 1.00 (0.78-1.19) | 4 / 4 | 2 / 0.9 | - |
| Crumbs: 2-8% | 80 | 62 / 55 | 1.10 (0.95-1.27) | 33 / 22 | 4 / 2.6 | 1.15 (20) |
| Crumbs: 8-14% | 196 | 133 / 128 | 0.97 (0.86-1.07) | 51 / 49 | 11 / 6.6 | 1.06 (37) |
| Crumbs: 14-20% | 292 | 186 / 188 | 0.89 (0.80-0.98) | 85 / 87 | 5 / 7.0 | 1.06 (42) |
| Crumbs: 20-30% | 461 | 300 / 308 | 0.91 (0.83-0.97) | 123 / 124 | 9 / 13.3 | 0.98 (66) |
| Crumbs: 30%+ | 270 | 179 / 182 | 0.93 (0.83-1.02) | 62 / 71 | 7 / 7.6 | 1.03 (30) |

- **Taken together** (1,599 reel-type games): one standard step up in max win adds 5.3 points to the chance of passing 1,000 (2.5 to 8.0). Volatility adds 3.6 (1.0 to 6.3). RTP as a straight line adds 0.3 (-1.9 to +2.5). The 96.7% step does stand out with max win and volatility held, but see the steady-player test above: inside one studio nothing is left.
- **With prices known** (1,246 games, autumn only), volatility (+5.8) and number of modes (+5.6) count. Max win, RTP, lowest price, dearest price, empty spins and crumbs add nothing clear.

### By release month

| Released | Games | Passed 1,000 | 5,000 | 10,000 | 4x normal | Middle game, launch players |
|---|---:|---:|---:|---:|---:|---:|
| 2025-10 | 74 | 86% | 25.7% | 13.5% | 6.8% | 3108 |
| 2025-11 | 52 | 92% | 36.5% | 15.4% | 5.8% | 3884 |
| 2025-12 | 67 | 99% | 49.3% | 14.9% | 3.0% | 4952 |
| 2026-01 | 83 | 87% | 33.7% | 12.0% | 3.6% | 3212 |
| 2026-02 | 86 | 91% | 17.4% | 7.0% | 1.2% | 2542 |
| 2026-03 | 176 | 84% | 11.9% | 2.8% | 3.4% | 2369 |
| 2026-04 | 197 | 84% | 12.2% | 3.0% | 1.5% | 2147 |
| 2026-05 | 259 | 81% | 8.1% | 1.9% | 3.1% | 2070 |
| 2026-06 | 253 | 85% | 7.9% | 2.8% | 3.6% | 2171 |
| 2026-07 | 564 | 69% | 4.1% | 0.5% | 2.5% | 1356 |
| 2026-08 | 832 | 66% | 2.4% | 0.4% | 1.6% | 1223 |
| 2026-09 | 970 | 56% | 1.4% | 0.3% | 1.2% | 1104 |
| 2026-10 | 1716 | 30% | 2.0% | 0.3% | 11.2% | 384 |
| 2026-11 | 3057 | 13% | 0.8% | 0.3% | 9.4% | 182 |

The jump in "4x normal" in October and November is the one-day crowd in part 2: about 1 game in 10 gets it and leaves the rest far behind.

**What could be luck.** We corrected 129 comparisons together. No type, theme or setting clearly raised the chance of 10,000. The counts are too small (meme names 6 seen, 2.5 expected; myth names 16 / 9.5).

## 2. Launch curves (all studios)

**Launch players** = the better of the first two months. Middle game, with the 10th to 90th percentile where shown.

| Studio rank by turnover before release | Oct 25 - Mar 26 | Apr - Jul 26 | Oct 26 | Nov 26 | Passed 10,000 in Nov |
|---|---:|---:|---:|---:|---:|
| Top 25 | 25,820 | 21,212 | 14,031 | 6,946 | 39% |
| 26-100 | 3,410 | 2,849 | 2,399 | 2,125 | 5.9% |
| Over 100 | 2,242 | 1,672 (674-3,658) | 452 (160-2,090) | 194 (101-1,352) | 0.3% |
| No earlier turnover | 2,980 | 1,690 (580-4,351) | 309 (120-1,883) | 164 (89-618) | 0.4% |

**What is left of the launch, by month (middle game)**

| Studio | +2 months | +3 | +4 | +6 |
|---|---:|---:|---:|---:|
| Top 25 | 7.5% | 5.3% | 4.0% | 2.3% |
| 26-100 | 3.0% | 2.2% | 1.6% | 1.2% |
| Over 100 | 1.5% (middle half 0.9-3.1) | 1.1% | 0.9% | 0.5% |

**By day** (random games released 25 Sep to 25 Nov): a small-studio game halves in 3 days (n=457), a top-25 game in 4.5 (n=24).

**Small launches now come in two kinds.** Some get a one-day crowd (middle best day 857 players). The others get 37.
- Share with 700+ players in a day: 80-100% until mid-September, 11% by 23 November. The number of games getting it stayed about 80-140 a week while releases tripled.
- If the studio's previous game had the crowd, the next one has it 67% of the time (n=670). If not, 6% (n=2,229).
- Weekday and place in the week hardly matter. **We cannot see what causes it.** Two weeks later 8 against 3 players a day remain, so it is a visit, not an audience.

**The best 10% of small-studio games** (774 of 7,685): 46% come from a studio that already had one, against 10% of the others. They have more bets per player (75 against 48). In November, those released April to August still had 41 players a month, against 9.

## 3. How much the studio alone explains

Share of the differences in launch players between games released in the same week:

| Games | Studio name alone | Its earlier games, used to predict the next |
|---|---:|---:|
| All | **68%** (63-71) | 65% |
| Without Valkyrie, Paperclip, Titan | 66% | 62% |
| Without studios in the top 25 | 57% | 48% |
| Small studios only | **50%** (45-52) | 34% |

"Studio" mixes skill, ownership, placement and loyal players. The data cannot split them. **On later games it had not seen, our model missed 91% of the differences between small-studio launches** (96% without advantaged games). Design choices alone explained about 1%. The ranges in part 4 improve the odds a little. They do not pick winners.

## 4. What you can control, ranked

Each parameter was tested alone, holding release week, studio size and studio history. The three numbers are **all games / same studio / untied studios**. "Steady" is daily players in the last 30 days, at 45+ days old. **Strong** at launch means it survives correction over 361 tests, every clean and untied run, removing the three biggest studios, both halves of the year, and the same-studio test. n.c. = not clear.

| # | Parameter | Launch players | Steady players later | Bets per player; share of launch players kept | Evidence | Range for a small studio (OPINION) |
|---:|---|---|---|---|---|---|
| 1 | Number, table or plinko game | -21% / -5% n.c. / -18% | +421% / +305% / +503% | Bets +65% | **Strong** for lasting | Make one of the four this type |
| 2 | Max win 50,000x+ | +31% / +33% / +21% | +82% / +81% / +56% | Bets +12% / +15% / +10% | **Strong** | 50,000x. 25,000x-49,999x helps the launch; later only between studios. 100,000x+ is too thin |
| 3 | Max win, 5,000x to 25,000x | +25% / +20% / +23% | +25% / +39% / +17% | Bets +9% / +7% / +8%; kept -6% / -5% / -8% (10,000x to 25,000x) | **Strong** at launch, medium later | Never under 10,000x |
| 4 | Follow-up to an own game | +29% / +22% / +24% | +46% / +46% / +43% | n.c. | **Strong** at launch, medium later | Only after a game that beat 1.5x normal: the follow-up then gets 1.64x, otherwise 1.08x |
| 5 | Several releases in one week | -19% / -15% / -20%; each extra game -7% | None | None | **Strong**, launch only | One a week at most |
| 6 | Volatility, SD 10 to 28 | +29% / +12% / +23% | +22% / +5% n.c. / +7% n.c. | Kept -14% / -11% / -14% | **Strong** at launch, fades | SD 20-45 |
| 7 | Number of modes, 5 to 7 | +9% / +6% n.c. / +7% | +42% / -7% n.c. / +37% | Bets +15% / +14% / +19% (6 to 8); kept +22% / +15% / +30% | **Strong** for bets and share kept, medium for the rest | 7-9 in total, 4-6 of them buys |
| 8 | Return of 96.7% against 95.9-96.6% | +44% / +25% / +24% | +132% / +13% n.c. / +52% | RTP 96.0 to 96.5: kept +28% / +4% n.c. / +18% | Medium. We picked this step after seeing the table | 96.7% where Engine's rules allow it |
| 9 | Joke, meme or dark-humour name | +10% n.c. / +15% / +11% n.c. | +33% / +23% n.c. / +38% | None | Weak to medium, leaning up | No harm shown |
| 10 | Classic reel names | -13% n.c. / +5% n.c. / -15% n.c. | +121% / +158% / +144% | - | Medium: 72 games, 4 of 65 untied average 20+ a day | A small, steady earner |
| 11 | Horror words in the name | +22% / +14% / +22% | +2% n.c. / -12% / -5% n.c. | Kept -20% / -6% n.c. / -23% | **Strong**, launch only | Flavour, not a reason |
| 12 | Sport name | -31% / -23% / -32% | -10% n.c. / -30% / -10% n.c. | n.c. | **Strong** at launch | Avoid |
| 13 | Crumbs (wins below the bet), 12% to 26% of spins | None | -16% / -10% n.c. / -13% n.c. (14% to 28%) | Bets -6% / -5% / -4%; kept -7% / -7% / -5% n.c. | **Strong but small** on bets | Under 15% |
| 14 | Dearest price 1,000x+ | +25% / -6% n.c. / +24% | +62% / -32% n.c. / +48% | Bets +19% / +12% / +21% | **Strong** on bets, nothing for players inside a studio | 500-1,000x is enough |
| 15 | Myth or fantasy name | +6% / -2% / +6%, all n.c. | +2% / -8% / -5%, all n.c. | Kept -15% / -8% / -20% | Nothing on players | No reason either way |
| 16 | Flirty name | +36% / +16% n.c. / +32% | +45% / +30% / +40%, all n.c. | None | Medium at launch, 55 games later | - |

**Nothing solid found:** weekday, name length, capitals, animal, food and crime names, odds of the top win. More empty spins go with more steady players between studios (+28%), but not clearly inside one (+9%). **Days per player:** nothing we can control has strong evidence.

**One trap:** games without a cheap 1.1-30x bet keep more players. But 20% of them are number, table or plinko games by name, against 1% of the others, so this looks like row 1 again. We did not test it separately.

## 5. Small studios only (rank over 100, or no earlier turnover)

Same studio in brackets.

- **Launch:** volatility +34% (+14%), max win +29% (+17%), later game in the week -20% (-18%), follow-up +26% (+19%), horror +27% (+15%), sport -36% (-22%).
- **Steady players later:** number and table games +447% (+299%), max win 50,000x+ +84% (+44%), 96.7% return +102% (+7% n.c.), modes +44% (-7% n.c.), volatility +29% (+9% n.c.), joke names +35% n.c. (+25% n.c.), horror +8% n.c. (-19%).
- **Bets per player:** max win +10% (+8%), top price 1,000x+ +24% (+16%).

**Not proven inside one small studio:** more modes, more buys, crumbs, the 96.7% return.
**Too thin:** exact payout tables, art style, big face on the cover, and most described mechanics.

## 6. What disappears without the advantaged games

"Clean" removes RTP outside 95.9-96.8%, top-25 studios, creator-tied games, and games with over 4.3 times the bets per player normal for their age and average bet (394 of 9,894).

| Finding on all games | After cleaning |
|---|---|
| Higher RTP, 96.0 to 96.5, brings launch players (+10%) | +4%, not clear. The 96.7% step alone stays (+34%) |
| A written game page brings players (+17%) and bets (+28%) | -1% and +4% |
| Max win 50,000x+ gives more days per player (+3%) | +1%, not clear |
| Several choices at the 1x price give more days per player (+7%) | +2%, not clear |
| Classic games give more days per player (+14%) | +5%, and -2% inside one studio |
| **Board-square multipliers** give more days per player (+9%, 17 games) | -0% against -1% for others (5 games). **Gone** |
| **Chance of a 50x+ win** gives more days (+4%) and bets (+18%) | **Cannot be tested.** Only 13 of the 98 games with exact tables are clean |
| More buys or a dearer top price bring launch players (+9%, +11%) | Still there between studios, zero inside one |

The extreme-bets rule also removes a few honest keepers (Lazy Vampire, Angry Balls). Results without that rule are in `cache/stats/effects.csv`.

## 7. Earlier notes the data contradicts

- **Crumbs:** the old link with loyalty was -0.64 on 22 games. The same recipe gives -0.24 on 558 games (-0.35 to -0.11), and -0.25 on 202 clean ones. Real, much weaker, and nothing at launch.
- **"50x+ wins hold players":** +0.26 on 21 games, range -0.06 to +0.55, all from advantaged studios. Not shown.
- **Number of modes** does matter for bets per player and the share kept. For steady players it is shown between studios only.
- **Max win:** bigger brings a bigger launch. The share kept is no better, but the larger crowd still leaves more steady players at 50,000x+.
- **Studio share:** 68%, not 37%. The older figure used a different method and fewer games.
- **Follow-ups:** they beat the original only half the time (207 pairs). They pass on success, they do not create it.

## 8. Definitions

| Term | Meaning |
|---|---|
| launch_players | Better of the release month and the next month, unique players |
| best_month | Highest month so far; used for "passed 1,000 / 5,000 / 10,000" |
| month2_share ("kept") | Players two calendar months after release, divided by launch players |
| days_per_player_30d | Sum of daily players in 30 days, divided by unique players. "Against age" divides by the middle of the 200 untied games closest in age |
| bets_per_player, avg_bet_usd | All-time bets per player; turnover per bet |
| studio_rank_release | Rank by turnover in the calendar month before release |
| visits_per_day_30d ("steady") | Sum of daily players in the last 30 days, divided by 30. Used only for games 45+ days old |
| median_players_days14_27, one_off_jump | From daily curves, last 90 days only. A jump is a day after day 2 with 1,500+ players, at least 5 times the middle of the week before, which was under 500 |
| reach_vs_normal | Launch players against games of the same week, studio size and history |
| crumbs | Spins that pay something, but not more than the bet |
| n_buys, n_cheap | Modes priced over 30x; modes priced 1.1x to 30x |
| game_type | From the name, else from a public description (`gametype.py`) |
| theme | Blind tag from the earlier study, else a keyword in the name |
| untied, push_group, earlier_hit | From the audit (`ties.py`); earlier_hit = an earlier game with 10,000+ players in a month |

**Fair samples.** Launch results use every game, or 3,324 games drawn at random inside each release month. Games picked because they had players were never used to judge launch.
**Method.** Straight-line models on the logarithm of each outcome, one parameter at a time, errors grouped by studio. Rerun order: `build_master.py`, `models.py`, `untied.py`, `untied_checks.py`, `extra.py`, `steady.py`, `steady2.py`, `steady3.py`, `steady4.py`, `add_steady.py`, `report_tables.py`.

## 9. Missing values (blank in the CSV, never filled in)

| Columns | Filled | Why |
|---|---:|---|
| RTP, SD, max win | 97-100% | From the API. SD is left out of tests when a game has several 1x modes |
| Modes, prices, empty spins, crumbs | 42% | From demo pages. A fair sample only for releases 1 Sep to 10 Dec 2026; for older games mostly survivors are listed. The fetch stopped early, about 1,000 pages were not read |
| Daily-curve columns | 28-38% | Daily data reaches back 90 days only |
| month2 / 3 / 6 share | 75 / 48 / 21% | Younger games have not got there yet |
| Theme | 61% | The other names say nothing. Keyword themes are often wrong: holiday right 92% of the time, horror 80%, meme 50%, job 38% |
| Look, big face, hand-tagged mechanic | 3% | Too few for conclusions |
| Exact payout tables (x_ columns) | 1% (98 games) | Mostly famous games |

## 10. Gaps

- **Type is unknown for 93% of the untied games:** no word in the name and no description. Of 354 described games without such a word, 95% were reel-type. A few unnamed number games may sit among the "reel" survivors.
- **Failure rate per act** needs descriptions of ordinary, unpopular games. Nobody has them yet.
- **One-off jumps before 25 September 2026 cannot be seen,** so some older "hits" in part 1 may be jumps too.
- **Placement, bonuses and mails** cannot be seen. They may explain the one-day crowd and the lasting number games.
- **"No tie found" is not "no tie".** Only 187 games were audited. An unknown tie would hide among the untied.
- **Art, animation and sound quality** are not in any of this data.
- These are links, not proof of cause. A studio that sets a 25,000x max win may also be better in ways we cannot measure.
