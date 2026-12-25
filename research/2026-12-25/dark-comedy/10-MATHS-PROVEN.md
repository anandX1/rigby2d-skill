# 10 · Maths and rules of the proven games

> **Correction, 25 December 2026, 04:17.** Hard Hat Havoc is not a success: 73% of its visits came on 1 and 2 December and about 10 people a day were left two weeks later ([PROVEN-SET.md](PROVEN-SET.md)). Read it below as a craft example only, never as proof. The "best fit" note is an opinion about its act, not about its numbers.
>
> **Small returns under the bet, recomputed** (scripts/inside_studio_rules.py, untied games without the shared-push group, 100+ players in 30 days, 30+ days old, compared inside each studio with age removed): link with playing days +0.03 (373 games, 61 studios, 65% luck), with bets per player -0.10 (11% luck). So there is no clear link either way. The +0.20 below did not repeat, and neither did our older "crumbs hurt loyalty" rule.


25 December 2026, first round. Data: [maths-proven.json](maths-proven.json) (28 games, library field names, full rules and paytables where found) and [maths-proven.csv](maths-proven.csv) (230 rows, one per game and mode). Scripts: `scripts/mp_*.py`. Raw rules and tables: `studio/library/research/raw/games/<game>/{rules,maths}/` (not in git).

**Labels.** MEASURED = our count from exact tables or the official Insights data (30 days to 23 Dec 2026). SOURCE = read from the game's own rules, its free demo page on circus.fyi or its official description. OPINION = our reading.

**Order of trust.** Clean games first (PROVEN-SET list A). List B kept players, but nobody knows why so many came. List C is tied to Stake, a streamer or a prize: craft example only, never proof.

## Short answer
1. **Maths does not explain which game gets big.** Games with the same table differ in players almost as much as any two games of one studio: x1.83 against x1.81 (31 matched pairs, MEASURED).
2. **What the five clean games share:** they beat the bet often, on 11 to 20% of base spins. That is more than 72 to 93% of the market (2,582 games with 300 or more players have this number). List B does not do it (1 to 7%). It could be luck: five games, two of them without reels, and the wider test in point 3 does not confirm it.
3. **Fewer empty spins go with slightly more playing days.** Inside one studio, untied games only: link -0.18 (511 games, 66 studios, 2% chance of luck after all 90 tries). Small returns under the bet show the same (+0.20, 0.2%). It does not go with more players. Our earlier study of another sample said small returns hurt loyalty, so this point is open.
4. **Big maximum wins look good only while tied games are counted.** Link with players: +0.31 in all 1,225 games, +0.12 in 674 untied games, which can be luck.
5. **Hard Hat Havoc is the best plan for us.** Its act is on screen in 26% of base spins, half of the money comes from ordinary spins, and its three bonuses play like three different small games.

## The clean games, and list B, side by side
SOURCE: demo pages and official facts. Player counts MEASURED.

| Game | List | Players 30 d / all | Days, bets per player | RTP, max, SD | Base: nothing / under bet / beats bet | Longest run with no win in 100 spins, middle (1 in 10 worse) | 100x buy beats its price |
|---|---|---|---|---|---|---|---|
| Hard Hat Havoc | A | 12,730 / 12,730 | 1.12, 59 | 96.70, 50,000x, 28.1 | 69.5 / 13.3 / **17.2** | 10 (15) | 26.6% |
| Angry Balls | A | 6,500 / 125,715 | 3.11, 375 | 96.49, 37,168x, 6.8 | 64.0 / 16.0 / **20.0** | 8 (12) | 27.0% |
| Drop the Boss | A | 10,040 / 316,363 | 1.87, 197 | 96.00, 5,419x, 8.8 | 70.0 / 15.9 / **14.1** | 10 (15) | 37.3% |
| Grease Monkey | A | 5,173 / 15,179 | 1.75, 144 | 96.50, 20,000x, 20.5 | 74.0 / 14.6 / **11.4** | 11 (17) | **54.4%** |
| The Deep | A | 1,404 / 104,064 | 2.58, 374 | 96.50, 10,000x, 16.0 | 65.6 / 19.6 / **14.8** | 9 (13) | 24.1% |
| Motherclucker | B | 8,075 / 226,035 | 1.79, 274 | 96.01, 25,000x, 39.5 | 79.3 / 16.0 / 4.7 | 14 (22) | 10.8% |
| Dead Canyon | B | 5,340 / 84,909 | 1.54, 274 | 96.70, 50,000x, 29.5 | 80.7 / 12.2 / 7.1 | 15 (23) | 28.8% |
| Immortal | B | 9,595 / 82,479 | 1.92, 358 | 96.70, 500,000x, 141.7 | 83.0 / 15.8 / 1.2 | 17 (26) | 31.0% |

Hard Hat Havoc has been out for only a month, so its low days and bets per player say nothing about holding yet.

## What each game does
Complete paytables, every mode and every special rule are in the json.

**Hard Hat Havoc** (6x5, 8 or more anywhere, wins clear and new symbols fall). Before a spin is checked, the robot can throw 1 to 3 wrecking balls; every cell hit turns Wild. 3, 4 or 5 beacons open three different games: 8 spins with sticky balls that grow by 1 per win; a 12-floor building with 3 hard hats and a doubling vault; a dirt field of cash times multipliers. No retriggers. *Its own odds file gives exact facts:*

| Bonus | Natural odds | Average | Share of all returns |
|---|---|---|---|
| Swing Shift | 1 in 373 | 102x | 28% |
| Tear Down | 1 in 1,529 | 204x | 14% |
| Pay Dirt | 1 in 9,067 | 607x | 7% |
| Any bonus | 1 in 290 | 138x | 49% |
| Ordinary spins | | | 51% |

29% of 100-spin sessions see a bonus. With Overtime (3x price) it is 82%, and bonuses then carry 82% of returns.

**Angry Balls** (no reels). One slingshot throw. Bronze +0.25, silver +1, gold +5, diamond +10; balls can split, grow, pass walls; multipliers multiply all; clearing everything opens a wheel. The player picks one of six angles before the bet, and each angle has its own table. That is a real choice, and it is allowed.

**Drop the Boss** (no reels). A man falls: hats +0.2, coins +2, flips +0.1, metres +1; a cloud halves the total; the landing zone multiplies it (x5, x50, x100, squared) or adds 5,000x. Median win 0.91x, wins of 10x 1 in 55. Real politician: never for us.

**Grease Monkey** (6x6, 8 or more anywhere). A row of numbers above the board starts at x2 and doubles after each winning cascade. Remover skips a step, Tripler triples, Locker keeps the number for the rest of the bonus.

**The Deep** (5x4, 14 lines). Wilds of x2 to x10 add up on a line. In the bonus they stay and grow by 2 (Super: 4) each hit. A hidden bonus opens when four scatters stop in the four corners; it cannot be bought.

**Motherclucker** (5x5, 19 lines). A chicken jumps over the board and leaves egg Wilds with its number (x2 to x100); jumping over a fresh egg doubles it.

**Dead Canyon** (5x4, 1,024 ways). Each win leaves one Wild behind worth double the last (x2, x4, x8). In the bonus the number never resets: exactly 10 spins.

**Immortal** (6x5, 8 or more anywhere). The front pillar multiplies every win and doubles after it. Bonus from x2, Super x8, Epic x32, Omega x64.

## Winner against sibling
**Same or nearly the same table, very different players** (MEASURED players, SOURCE maths).

| Games | Nothing / beats bet / 100x buy | Players, all time |
|---|---|---|
| Dead Canyon, Charon, Cratos | 80.7 / 7.1 to 7.4 / 29 to 30% | 84,909 · 38,549 · 29,384 |
| Final Boss, Short Order, Carat Crater (Grease Monkey's studio) | 71.9 / 12.7 / 27.5% | 17,876 · 13,101 · 8,737 |
| Sky Forge, Kaiju Crashout, Beeserk (same studio) | 71.9 / 12.2 / 54.5% | 25,088 · 21,209 · 9,401 |
| Drop the Boss, Drop the Neta, Neta Diwali | same RTP, SD and maximum | 316,363 · 53,355 · 3,667 |

Release dates differ, so do not read the counts as a race.

**Hard Hat Havoc against its studio's games of the same weeks.** 12,730 players against 1,188 to 2,044 (4 games, 16 Nov to 11 Dec). The three with page numbers beat the bet on 13.7 to 21.5% of spins, so hit rate is not the reason. Hard Hat Havoc has the smaller maximum (50,000x against 100,000x) and lower SD (28 against 41 to 46). What it does differently on screen: one character who acts all the time (OPINION).

**What separates games inside each studio** (rank links, release month removed; in brackets the chance that luck gives this after all 90 tries). Untied = no creator, Stake or audit tie.

| Feature | Players, all games | Players, untied games | Days per player, untied games |
|---|---|---|---|
| Number of bet modes | +0.35 (0%) | +0.19 (2%) | +0.19 (3%) |
| Biggest win | +0.31 (0%) | +0.12 (40%) | +0.05 |
| Dearest mode | +0.24 (0%) | -0.06 | -0.04 |
| SD | +0.19 (0%) | +0.10 (79%) | -0.01 |
| RTP | +0.08 (48%) | +0.12 (44%) | +0.10 |
| Empty spins | -0.02 | -0.04 | **-0.18 (2%)** |
| Small returns under the bet | +0.06 | +0.02 | **+0.20 (0.2%)** |
| Spins that beat the bet | +0.01 | +0.04 | +0.07 |
| A 100x buy beats its price | +0.02 | +0.05 | +0.01 |

No bracket means luck explains it. 413 to 1,279 games per line. All real links are weak. More modes may simply mark games the studio worked harder on.

## The older ten: craft examples only
Exact tables (MEASURED, maths atlas). "End ahead" = share of 5,000 simulated sessions of 100 spins that finish above the start.

| Game | Nothing / beats bet | Median win | 10x, 50x, 100x: 1 in | End ahead | 100 bets last, middle |
|---|---|---|---|---|---|
| Ganja Snail | 89.2 / 7.6 | 2.00x | 69, 256, 747 | 29% | 236 spins |
| Odin's Vault | 95.2 / 1.1 | 0.20x | 144, 265, 621 | 19% | 114 |
| Tongue Game | 83.2 / 4.0 | 0.61x | 56, 139, 857 | 41% | 384 |
| Haunted Duels | 74.5 / 1.4 | 0.61x | 98, 193, 364 | 31% | 195 |
| Rack City Baddies | 91.2 / 2.4 | 0.26x | 117, 246, 358 | 28% | 138 |
| Lazy Vampire | 80.5 / 7.6 | 0.78x | 113, 310, 545 | 24% | 175 |
| Candy Swipe | 7.2 / 4.9 | 0.35x | 112, 396, 920 | 25% | 302 |
| Midas Squares | 80.5 / 6.3 | 0.51x | 103, 298, 553 | 24% | 173 |
| Bank Basher 2 | 85.5 / 10.1 | 1.51x | 103, 165, 372 | 37% | 259 |
| Drop the Boss (clean, for scale) | 70.3 / 14.2 | 0.91x | 55, 1,163, 1,906 | 33% | 589 |

Lessons worth keeping:
- **Small win or a proper hit.** Tongue Game, Bank Basher 2 and Ganja Snail almost never pay 5x to 10x. We did not test whether weaker games do the same.
- **Where returns come from.** Lazy Vampire: any bonus 1 in 218, and at least 31% of returns come from ordinary spins (our arithmetic on its published odds). For most others the split is not known.
- **Weaker siblings with "better" maths did worse.** PumpOween beats the bet 11.7% of the time with a higher RTP and has 1,665 players; Haunted Duels, 1.4%, has 25,218. Gym Rat pays 97.7% RTP and did badly.

## Recipes
Categories are our four. Keep only ranges and structure. Never copy a paytable, a price list or a named rule: Engine refuses copies of one game's maths.

| From | Fits | Keep | Must not copy | Free lane for us? |
|---|---|---|---|---|
| **Hard Hat Havoc** | physical comedy | act on about 1 spin in 4; 15 to 20% of spins beat the bet; SD 25 to 30; half the money in ordinary spins; any bonus near 1 in 290; three bonuses that play differently | building, vault and dirt game, its numbers | **Yes, best fit** (its maths is not proof: see points 1 and 2) |
| **Grease Monkey** | dark comedy | one visible chain that doubles per cascade; a 100x buy that beats its price in about half of tries | Remover, Tripler, Locker set | Yes; choose this or Immortal's idea, not both |
| **The Deep** | any | calm table: SD about 16, 10,000x maximum, 34% of spins pay something; Wilds that grow by a fixed step; one bonus that cannot be bought | four-corner trigger | Yes, none of ours is this calm |
| Angry Balls | physical comedy | one throw, one growing number, a real choice before the bet; SD about 7 | slingshot, layouts, coin values | Partly: near Dung Roller |
| Motherclucker | dark comedy | a character walks and leaves the winning cells behind; tiny line pays, big numbers | chicken and egg rules; its harsh 100x buy | Idea yes, table no |
| Dead Canyon | dark comedy | each win creates the next chance; no reset in the bonus | its table (three games use nearly the same one) | Too near Butcher and Chuckles unless reshaped |
| Immortal | none | one rule anyone understands | 500,000x and SD 142 | No |
| Drop the Boss | physical comedy | readable adds, one multiplier at the end | person, zones | No, Dung Roller 2 uses its buy shape |
| Lazy Vampire (tied) | dark comedy | player picks one of five volatility levels, same RTP | vampire numbers | Yes, nothing of ours has it |
| Ganja Snail (tied) | growing board | numbers live on the board; 49% of money in 10x to 100x wins | smoking tools | No, Butcher is here |
| Rack City Baddies (tied) | flirty comedy | one full-reel reveal | everything else | Weak: 91% empty spins |

**Flirty comedy and growing board have no clean example in this list.** Their maths is a bet, not a proven pattern.

Our own games on the same ruler (nothing / beats bet / SD): MR. CHUCKLES 88.7 / 3.8 / 29. Butcher vs Glutton 87.0 / 5.0 / 28. Missprint 86.0 / 14.0 / 14. A 17% game with SD 28 would be new for us.

## What is missing
1. **Full odds tables for every clean and list B game and most siblings.** The page gives nothing, beats-the-bet, maximum odds and each mode, not the odds of 10x, 50x, 100x or medians. The full table opens only by hand in a browser. Drop the Boss is the exception (rebuilt table, 0.35 points off the official RTP).
2. So session results for those games stop at the longest run with no win.
3. Natural bonus odds: only Hard Hat Havoc, Lazy Vampire and Midas Squares publish them.
4. Paytables not found: Tongue Game (a picture), Bank Basher 2, Rack City Baddies (script holds a template that does not fit), Odin's Vault. Ganja Snail only for the smallest and biggest cluster. Midas Squares' size steps unnamed.
5. Siblings: numbers yes; rules only for Zephyrs Blessing. No page numbers for Gym Rat, Drop the Neta and Drop the Boss 2.
6. Small doubts: The Deep and Motherclucker have left-over lines in their rules text; both are noted in the json.
7. The link tests use the tie marks in games-master.csv as they stood at 03:25. They show links, not causes. A first run used that file's `clean` flag; it was thrown away because the flag also filters on bets per player.
8. `lab.py proof` and `lab.py lint` were not run.
