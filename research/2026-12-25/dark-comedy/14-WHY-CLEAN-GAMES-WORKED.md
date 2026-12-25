# 14. What the games people still open every day have, and the failures do not

25 December 2026. Data to 23 December. Daily and monthly numbers: [clean-timeline.csv](clean-timeline.csv). Scripts: `scripts/clean_*.py`.

**Labels.** MEASURED: official Insights API (`stake-engine.com/api/insights`). SOURCE: a public page, linked. "Search extract": only the search summary was read. LIKELY: fits the facts, not proven. OPINION: my reading. Numbers without a label are MEASURED.

**Words.**
- *Untied*: no known streamer owner and no Stake owner (report 13).
- *Push group*: seven studios whose games rose together for a reason nobody found (report 13): Terminal Games, Daedalus, Glass Cannon, Monolith, Hyper Play, Phantom, Pocket Play.
- *Steady*: 90+ days old, 100+ players on a middle day of the last week, last week at least 60% of the first week of the month, no two-day jump.

## 1. The short answer

1. **They are mostly not slots.** 21 untied games are steady. 15 of them are quick games: plinko, blackjack, keno, dice, limbo, craps, or one physical toy (slingshot, falling boss). Only 6 are reel slots, and three of those (Sunnie) were in a [$20,000 Stake prize drive](https://www.whichcasino.com/promotions/stake-20k-the-climb-20261006-0008/) at the time. Of 55 failures that started just as big in the same weeks, about 5 to 8 are quick games (kinds read from names).
2. **Steady is very rare for a studio like ours:** 21 of 3,952 untied games (0.5%). Even 30 players a day is rare: 64 games (1.6%).
3. **A known quick game is about 13 times more likely to keep 30 people a day** than any other game: 28 of 220 (12.7%) against 36 of 3,732 (1.0%). It still fails 7 times in 8. Without the two big quick-game studios, LK7 and Degen Lab, it is still 7 times more likely (14 of 189).
4. **For slots, no number inside the game explains who stays.** In 1,783 untied slots, return, top prize, swing, how often a spin wins and how often a bonus pays back all show almost no link with staying. No theme keeps people either (part 3).
5. **A steady daily line does not prove earned success.** Every older game of Terminal Games (10 of 10), Daedalus (3 of 3) and Glass Cannon (4 of 4) is steady. In the push group 67 of 75 games keep 30+ a day (89%), against 1.6% of untied games. So **Motherclucker, Immortal and Dead Canyon mostly show what their studio gets**, not what the game did. Why is unknown: a lobby place, a campaign, or simply better work.
6. **The earned, steady cases are Angry Balls, Plinko 100000 and Drop the Boss,** then Blackjack 100, Plinko Xtreme and, smaller, Scratch Mania.
7. **Hard Hat Havoc is only a jump,** most likely from a one-week offer that other new games got too (part 7).
8. **New for our launches (LIKELY):** the New Releases row now lasts **one week**, Friday to Thursday. It gives an untied game about 190 players a day, and one in ten is still there the week after (part 4b).

## 2. How rare is a steady game?

Games released by 24 September 2026 (`clean_steady2.py`).

| Group | Games | 100+ a day | 30+ a day |
|---|---:|---:|---:|
| Untied studios | 3,952 | 21 (0.5%) | 64 (1.6%) |
| Push group | 75 | 24 (32%) | 67 (**89%**) |
| Tied to a streamer or Stake | 449 | 127 (28%) | 315 (70%) |
| Untied, known quick game by name | 220 | 10 (4.5%) | 28 (**12.7%**) |
| Untied, everything else | 3,732 | 11 (0.3%) | 36 (1.0%) |
| Small untied studio*, known quick game | 155 | 1 (0.6%) | 12 (7.7%) |
| Small untied studio*, everything else | 2,783 | 4 (0.1%) | 10 (0.4%) |

\* Outside the top 100, or not ranked, before release.
Studio rank does not explain the push group. Untied studios in the top 25 kept 30+ a day in only 16 of 211 games that are not known quick games (7.6%).

## 3. Winners against matched failures

Each untied game that stayed was put beside up to five untied games released within 45 days, whose best month was between half and double its own, and which are now dead. So both started equally big (`clean_steady.py`, `clean_small.py`).

| Trait | 100+ a day (20 games) | Failures (55) | 30+ a day (55) | Failures (171) | Does it separate? |
|---|---|---|---|---|---|
| Known quick game by name | **10** | **2** | **26** | **2** | **Yes, strongly** |
| Bets per player (middle) | 299 | 106 | 287 | 81 | Yes, but it is a result of staying, not a cause |
| Studio rank before release | 18 | 32 | 29 | 66 | A little |
| Return | 96.4% | 96.0% | 96.3% | 96.0% | No: inside each kind it is equal |
| Top prize | 10,620x | 20,000x | 10,620x | 10,000x | No |
| Swing (standard deviation) | 17 | 23 | 16 | 17 | No |
| Base spins that beat the price | 15% | 9% | 15% | 9% | Only because quick games win more often |
| 100x bonus pays its price back | 25% | 22% | 25% | 22% | No |
| Average bet | $1.74 | $1.61 | $1.14 | $1.45 | No |
| Earlier games by the studio | 4 | 4 | 3 | 2 | No |

**Slots only, the wide test** (`clean_wide.py`). 1,783 untied slots with 2,000+ players in the best month. Link with the share left a month later, from -1 to +1:
return +0.08 · top prize -0.07 · swing -0.05 · winning spins -0.01 · empty spins +0.06 · bonus pays back +0.04 · average bet -0.07 · earlier games +0.05 · **studio rank -0.25** (better-ranked studios keep a little more).
**Meaning: maths must be legal, fair and fun, but it did not decide who stayed.** What is left is what this data cannot see: the idea, the act, art, sound, and the place in the lobby.

**Which slots do stay?** 26 untied slots keep 30+ a day. 13 come from two studios: Black Coffee (10 of its 14) and Sunnie (3 of its 4, helped by the prize drive).

**Does a theme keep people?** (`clean_themes.py`, themes read from names and official text.) No. Without those two studios, no theme has more than one slot at 30+ a day: candy 0 of 83, dragons and fantasy 0 of 69, horror 1 of 57, gods 0 of 49, samurai and Asia 0 of 45, western 0 of 30, sea and fishing 0 of 30, crime 1 of 29, chicken and farm 0 of 29, space 0 of 28, cats and dogs 0 of 23. After one month only classic fruit machines stand out a little: 19% left against 7% (30 games). That fits the main finding: people return to what they already know (OPINION). The words cover about a third of the slots.

## 4. The cleanest proof: same studio, different kind

| Studio | Steady (players a day) | Not steady |
|---|---|---|
| **Degen Lab** | **4 of 4 quick games:** Keno Xtreme 1,766, Dice 179, Plinko 122, Limbo 114 | **0 of 8 slots:** 7 to 36. Cyber Ronin began five times bigger than Limbo Xtreme (25,015 against 5,250 players) and now has 24 a day |
| **Mirror Image** | Drop the Boss 513, Drop the Boss 2 344 | Drop The Neta 79, Click Cloning Factory 5, Pachinko Planet 3, Tiki Pachinko 1 |
| **Coreffect** (all toys) | Angry Balls 687, Cut N Crash 176, Golden Goal 124 | Brick Breaker 42, Pool Bonanza 41, Defuse It! 0. (3D Plinko 318, but jumping) |
| **LK7** (known casino games) | 4 of 35: Plinko 635, Blackjack 5000 285, Blackjack 100 212, Dice 104 | 31 of 35. Middle game 15: Crash 57, Wheel 39, Limbo 28, Roulette 24, Split Plinko 18 |

LK7 shows the limit: a known game is not enough. The plain, best-known ones win.

**Money bet in all months:** Angry Balls $134.7M · Drop the Boss $127.8M · Motherclucker $121.8M · Plinko Xtreme $117.0M · The Deep $73.6M · Immortal $48.0M · Dead Canyon $44.8M · Plinko 100000 $42.5M · Blackjack 100 $14.6M · Grease Monkey $8.3M · Scratch Mania $3.7M · Hard Hat Havoc $1.1M.

## 4b. The fairest test we have: same row, same week

From the daily counts I could see which games stood in Stake's New Releases row on 27 November, 4 December and 11 December (`clean_newrow2.py`). They start on Friday, stay level for six or seven days, and drop sharply the next Friday. (The shape is MEASURED. That it is the New Releases row is LIKELY: one game per studio, starting on a Friday.)

| Group | Games in the row | Players a day in the row (middle) | A day in the week after | Kept |
|---|---:|---:|---:|---:|
| Untied | 76 | 186 (half of them 121 to 297) | 18 | **10%** |
| Push group | 22 | 1,461 | 291 | 20% |
| Tied | 20 | 2,240 | 596 | 31% |

- **Same place, same week, eight to twelve times the people.** So the row alone is not what makes the push group and the tied studios big.
- About 40 games a week got the row (38 to 42 that I can see), of 835 to 1,181 released.
- **A good mark for us: keep 20% or more.** Only 8 of 76 untied games did. Free of a second push: Sugar Coated (Mercy Labs) 36%, Jester (studio named Playboy, a famous brand, not checked) 31%, Aphrodite's Revenge (Cloud Studio) 30%, Wild Wet (Scool Games) 27%, Scythe Happens (Valent Studio) and Ice Cold Eddie (Obscure Studio) 20%.
- **Again no maths number goes with keeping people** (75 games): return +0.09, top prize +0.14, swing +0.17, winning spins -0.08, a bonus that pays back often -0.29. Better-ranked studios get a bigger crowd in the row (0.46). Bets per player goes with keeping (+0.46), so it is an early sign that people like a game.
- Report 12 says the row lasts about two weeks. October games still fit that. From 27 November it was one week.
- **Our own Dung Roller (5 December) shows no lift at all** on Friday 11 December: about 10 players a day before and after. Most likely it never stood in the row, so its 124 players say little about the game itself.

## 5. The six main games

### 1. Angry Balls (Coreffect, 1 January 2026): the best model
**What it is.** You fire a ball from a slingshot at a stack of coins and diamonds. Every hit adds to one multiplier for the round. Main act: aim, let go, watch things break. (Official profile)
**Numbers.** Prices 1, 25 (Bomb) and 100 (Max Pigs). Return about 96.5%. Top win 37,168x. 20% of base rounds beat the price, 64% pay nothing.
**Life, players by month from January.** 56,213 · 25,618 · 15,535 · 10,408 · 12,104 · 11,737 · 7,839 · 10,492 · 9,190 · 11,211 · 7,025 · 5,366. About 687 a day now, the same as a month ago.
**Its studio.** Seven older games, all toys. Cut N Crash had the same best month (56,522) and now has a quarter of the daily players.
**Fair test.** Five quick games by untied studios within 30 days (picked by name, not seen):

| Game | Best month | Left after 1 month | Bets per player | Top win | Studio rank |
|---|---:|---:|---:|---:|---:|
| **Angry Balls** | **56,213** | 46% | **375** | **37,168x** | 18 |
| Race Eddie | 5,045 | 23% | 13 | 110x | 69 |
| Drop The Llama | 3,355 | 8% | 31 | 100x | 36 |
| UFO Double Up | 1,987 | 15% | 15 | 512x | 132 |
| Dodge Bomb | 1,196 | 53% | 32 | 9,994x | 24 |
| Tumbler | 146 | 73% | 4 | 100x | none |

Only Angry Balls has a top win over 10,000x and more than 32 bets per player. A good studio rank is **not** unique. It was alone in its kind: no other slingshot game within 120 days. The next, Slingshot Sam (10 July), reached 11,956.
**Other causes.** The 1 January launch: only 468 games existed (13,785 now). The name leans on a famous phone game (LIKELY help, and not something we can do). [win.gg](https://win.gg/play-angry-balls-game/) explained it on 30 January. No streamer or prize found.

### 2. Plinko 100000 (LK7, 16 May 2026)
**What it is.** Plain plinko: 8 to 16 rows, four risk levels, 100 balls at once for 99 bets. Main act: the ball drops.
**Numbers.** Return 96.05%. Top win 100,000x. Very high swing (100).
**Life.** 18,819 · 42,011 · 12,520 · 9,249 · 8,267 · 7,249 · 8,074 · 9,517. **It grew again from 26 November:** about 490 a day before, 635 to 780 after. Stake paid a [bonus](https://dropsiren.com/stake-bonuses) that day and known quick games rose more than others (LIKELY cause).
**Its studio.** 1st of 73 by best month. See part 4.
**Fair test.** Zodiac Plinko 882 players in its best month, Plinko Zero 2,606, Bit-Shot 1,209, Dare to Drop 1,246 (94% return), Plinko Candy 1,937. Zodiac kept players just as well (71%, 35%, 19% after one, two, three months). **So plinko keeps people by itself. What differs is how many came,** and we cannot see why. Only this one pays up to 100,000x, but "Plinko 100,000x" by Inc Games had that promise in its name and reached 971.
**Other causes.** LK7 already had other known games out, and it runs a [player raffle](https://lk7.com/).

### 3. Drop the Boss (Mirror Image, 26 June 2025): the best test
**What it is.** A boss falls from the sky, picks up multipliers, and his landing spot adds a prize. Main act: one long fall.
**Numbers.** Prices 1, 5 and 100. Return 96.0%. Top win 5,419x. 14% of base rounds beat the price.
**Life, October 2025 to December 2026.** 46,951 · 58,602 · 55,591 · 71,667 · 44,993 · 52,626 · 39,691 · 39,199 · 22,391 · 16,138 · 13,512 · 13,435 · 12,108 · 10,505 · 7,788. About 513 a day after 18 months, falling slowly.
**The twin test.** The studio sold **the same maths table three times**. Return and swing are equal to 12 decimals (so a studio may reuse its own table):

| Game | Released | Best month | After 1, 2, 3 months | Now a day |
|---|---|---:|---|---:|
| Drop the Boss | 26 Jun 2025 | 71,667 | 63%, 73%, 55% | 513 |
| Drop The Neta | 28 May 2026 | 30,297 | 26%, 18%, 11% | 79 |
| Drop the Neta Diwali | 30 Oct 2026 | new | - | 48 |

The Neta is the same fall with an Indian-style politician ([Stake page](https://stake.com/casino/games/mirrorimage-drop-the-neta), search extract). At the same age, seven months, Drop the Boss had 71,667 players in the month and The Neta 1,546. **Same act, same maths, a small part of the players. So neither the act nor the maths is the full reason.** What differs: the famous face, being first, and the shelf (61 games then, 1,590 for The Neta).
**Fair test.** Only 61 games existed at launch. Five other untied games of those weeks peaked at 74 to 1,608 players in the months we can see.
**Other causes.** The joke is a real, world-famous politician ([win.gg](https://win.gg/drop-the-boss-stake-game/)): **we never do that.** Stake posted it on X with a [$1,000 leaderboard](https://x.com/Stake/status/1942083537274101864).

### 4. Motherclucker (Terminal Games, 15 May 2026): held, but so did all its brothers
**What it is.** A 5x5 slot with 19 lines. Chickens jump over the board and leave eggs. Each jump over an egg doubles it.
**Numbers.** Prices 1, 3, 100, 300, 300, 1000. Return 96.0%. Top win 25,000x. Only 4.7% of base spins beat the price.
**Life.** 139,556 · 105,556 · 33,959 · 18,657 · 12,324 · 9,841 · 8,454 · 6,637. About 483 a day, flat.
**Its studio.** All ten older Terminal games are steady: 129 to 483 a day, middle 222. Motherclucker is the best, 2.2 times the middle. Only that part can be its own.
**Fair test.** Five chicken and egg slots by untied studios within 30 days:

| Game | Best month | Left after 1 month | Bets per player | Return | Top win | Swing |
|---|---:|---:|---:|---:|---:|---:|
| **Motherclucker** | **139,556** | **76%** | **274** | 96.0% | **25,000x** | 39.5 |
| Cluckout Championship | 4,179 | 4% | 85 | 96.0% | 10,000x | 32.5 |
| Chicken or the Egg? | 4,035 | 4% | 62 | 96.7% | 5,000x | 17.2 |
| Cluck A Doodle | 1,946 | 23% | 46 | 96.3% | 10,000x | 12.2 |
| Forest Friends: Egg Hunt | 1,319 | 7% | 42 | 94.0% | 7,500x | 11.0 |
| Cluck Farm | 670 | 31% | 45 | - | - | - |

Only Motherclucker has a top win over 10,000x and that studio behind it. Top wins do not separate winners in the wide test, so **the studio is the better explanation, for both why people came and why they stay.** Chickens alone did nothing for the other five.
**Other causes.** The unexplained shared push (report 13).

### 5. Immortal (Terminal Games, 15 October 2026)
**What it is.** A 6x5 pays-anywhere slot with falling wins. A pillar in front of the board doubles its multiplier. Eight prices up to 5,000 times the bet, top win 500,000x, return 96.7%.
**Life.** 67,222 · 24,337 · 7,686. First week 10,494 a day, about 550 now. Ten weeks old, so too young for the steady rule.
**Fair test.** 46 Greek slots by untied studios within 30 days: middle best month 470. Spear Slam had doubling marks and 100,000x: 122 players. Only Immortal has 500,000x and Terminal behind it.
**Verdict.** The same studio effect as Motherclucker. It proves nothing about Greek themes.

### 6. Dead Canyon (Daedalus, 24 July 2026)
**What it is.** A western horror slot, 5x4, falling wins, wilds that carry multipliers. Eight prices up to 1,000, top win 50,000x, return 96.7%.
**Life.** 59,124 · 28,474 · 7,737 · 4,535 · 4,780 · 4,494. About 300 a day, flat since October.
**Its studio.** Atlas 336 a day, Cratos 127. Dead Canyon is exactly the middle: **nothing of its own.**
**Fair test.** 28 western slots by untied studios within 30 days: middle 1,416, none above 10,000. Outlaw Uprising (1,891) and Wild Outlaws (2,498) died.

## 6. Grease Monkey (Black Coffee, 31 October 2026)
**What it is.** Falling wins, wilds, free spins and a pick bonus, car theme ([SlotRanker](https://slotranker.com/black-coffee-studios/grease-monkey): 17 votes, 4.6 of 5, no comments). No official text exists. I have not seen the game.
**Numbers.** Eight prices, 1 to 1,000. Return 96.5%. Top win 20,000x.
**Life.** 2,652 (one day) · 10,853 · 3,662. 411 a day a month ago, about 240 since 8 December. Eight weeks old, so not proven yet.
**Its studio.** 20th of 26 Black Coffee games by best month, 0.8 times the middle. **The studio brought the people, not the game.**
**Fair test.** Monkey, ape and garage slots by untied studios within 30 days:

| Game | Best month | Left after 1 month | Swing | Bonus pays its price back | Studio rank |
|---|---:|---:|---:|---:|---:|
| **Grease Monkey** | 10,853 | **34%** | **20.5** | **54%** (100x) | **17** |
| Hyper Monkey (studio's first game) | 11,547 | 16% | 31.7 | 28% (100x) | none |
| Ape Wreckage | 2,521 | 2% | 45.1 | 12% (150x) | none |
| Ape, Ape and Appie | 1,734 | 14% | 144.5 | 16% (100x) | none |
| Shock Monkey | 1,426 | too new | 35.6 | 23% (100x) | none |
| Primal Ape | 307 | 30% | 35.7 | 19% (150x) | none |
| Rift Garage | 253 | 8% | 48.8 | 2% (150x) | none |

Only Grease Monkey has a bonus that pays back half the time, the lowest swing, and a ranked studio. **The kind bonus fails the wide test:** 65 untied slots pay back 35% or more of the time, and they kept 7% after a month, like all others. The studio is the safer explanation.

## 7. Hard Hat Havoc (VANDAL, 24 November 2026): a jump, not a model
**What it is.** A yellow bulldozer robot throws wrecking balls that turn squares wild on a 6x5 board. One bonus knocks down a 12-floor building. Prices 1, 3, 100, 250, 500. Return 96.7%. Top win 50,000x.
**Life by day.** 24 Nov 1,239 · 57 · 32 · 21 · 38 · 49 · 31 · **1 Dec 5,875 · 2 Dec 4,626** · 579 · 419 · 305 · 279 · 254 · 244 · 48 · 37 · 35 · 22 · 14 · 20 · 10 · 9 · 11 · 11 · 8 · 13 · 9 · 13 · 13 (23 Dec).
**Fair test, first week only.** 1,442 players. CraneGang, also about wrecking a tower: 117 in its best month. Domino City 188, Wreck the Bank 224, Dynamite Mole 545, BlockFoundry 103. VANDAL's own middle game 258. So it began better than all of them, and still had only 21 to 57 a day before the jump. **The act did not hold people.**
**It was a timed offer, not a discovery (LIKELY).** The same shape hit one or two games each day, only Monday to Thursday, in two weeks (30 November to 3 December, 7 to 10 December). Thousands on day one, a tail, then a hard step down **on day 9** (`clean_jump_shape.py`). Something ran for one week and ended.

| Game | Start | A day before | Days 1 to 8 | Days 9 to 11 |
|---|---|---:|---|---|
| Clash of Freedom (Black Coffee) | 30 Nov | 73 | 5,397 · 980 · 719 · 595 · 524 · 527 · 523 · 300 | 171 · 155 · 145 |
| Outlaw Coast (Laser PvP) | 30 Nov | 31 | 4,869 · 4,098 · 688 · 468 · 368 · 361 · 299 · 278 | 58 · 39 · 43 |
| **Hard Hat Havoc (VANDAL)** | 1 Dec | 38 | 5,875 · 4,626 · 579 · 419 · 305 · 279 · 254 · 244 | **48 · 37 · 35** |
| Mummy Issues (Maskon) | 1 Dec | 74 | 9,592 · 1,022 · 682 · 480 · 516 · 496 · 412 · 236 | 95 · 85 · 81 |
| Mummy Mayhem (Madlab) | 3 Dec | 174 | 5,307 · 4,144 · 749 · 507 · 395 · 398 · 436 · 397 | 141 · 117 · 85 |
| Hellglaive (Clover Labs) | 7 Dec | 39 | 6,391 · 532 · 299 · 287 · 215 · 174 · 139 · 92 | 43 · 28 · 30 |
| Golem Mine (Wild Goose) | 8 Dec | 19 | 5,315 · 4,186 · 750 · 498 · 399 · 315 · 358 · 278 | 80 · 44 · 42 |

Tied studios had it too: 123, Hades 100K, Soul Collector, Super Aces, Wild Jester 2. The people played with their own bet sizes (49 to 270 bets each, about $1 to $4), so it was probably a challenge or a featured place, not free spins. The offer itself was not found.
**This makes a fair test of the games.** All got the same kind of crowd. Two weeks later Hard Hat Havoc had about 10 a day, the lowest of the seven. Only Clash of Freedom and Golem Mine still had what they had before the jump. The other five had about a quarter to a half of it. **A jump leaves nothing.** Over the whole month, 20 games jumped to 20 times their normal day: the middle one went from 52 players to 4,163, and has 44 a day now.

## 8. The other games, in short

| Game | Life by month | Now a day | Against its studio | Fair test | Verdict |
|---|---|---:|---|---|---|
| **Blackjack 100** (LK7, 25 May): blackjack where gold cards multiply a win, up to 100x ([LK7](https://lk7.com/games/blackjack-100000/)). 96.05% | 4,738 · 35,856 · 20,276 · 11,696 · 9,165 · 6,568 · 4,879 · 3,655 | 212 | 2nd of 73 | BlackJack 1000 (3,930) and Extreme Blackjack (1,539) also kept 56% and 42% after a month | Blackjack keeps people for everyone. Reach differs |
| **Plinko Xtreme** (Degen Lab, 17 Nov 2025): plinko with up to 100 rounds in a click. 96.0-96.5%, 10,000x | 19,145 · 44,413 · 35,693 · 23,707 · 14,646 · 10,316 · 7,048 · 5,003 · 4,302 · 3,268 · 2,508 · 2,394 · 1,842 · 1,437 | 122 | First game. 2nd of 24 | Of five plinkos, two kept as well (Bonus Ball 87%, Of Gates 61%) but reached only 3,300-3,500 | The kind keeps. Reach looks like luck. A streamer's $5M win on it in May (report 13) did not lift it: 10,316 in April, 7,048 in May |
| **Scratch Mania** (Iron Panda, 31 Jan): comic scratch card. 96.5%, 5,575x | 539 · 15,418 · 14,194 · 10,541 · 8,212 · 7,378 · 5,778 · 1,982 · 2,037 · 1,709 · 1,493 · 846 | 54 | First game. Its sequel: **860** | First scratch card on the Engine that we can find. Boom Boom Scratch, 11 weeks later: 3,222, kept 68% | Being first helped. The sequel shows luck |
| **The Deep** (Black Coffee, 20 Mar): undersea slot, ship-wheel wilds that multiply each other. 96.5%, 10,000x | 31,324 · 64,198 · 22,218 · 5,289 · 17,505 · 4,319 · 3,356 · 2,497 · 1,893 · 1,122 | 109 | 1st of 26 by best month | Sea Mobsters 2,190, Atlantis Lost Treasure 6,855 and three more; their studios ranked 92nd or lower, this one 18th | Best clean slot here. Small [prizes at launch](https://next.io/win/us/stake-us-casino-launches-the-kraken-slot-by-black-coffee-with-exclusive-challenges/). July jump unexplained |
| **Sugar Factory 2** (Knockout Labs, 17 Oct): candy clusters, each reel's multiplier doubles. 96.7%, 100,000x | 15,345 · 4,103 · 1,296 | 88 | 3rd of 22 | Candy Squish had the same idea: 232. Candy Heist 100K: 5,130 | Fell to 351 a day in five days. Then one week in the New Releases row, 23-29 October, about 1,900 a day (LIKELY). A normal fall after that |
| **Ice Bite** (Loody, 10 Jul): burst game, play not seen. 96.2%, 1,000x | 11,419 · 15,779 · 2,773 · 1,692 · 1,405 · 876 | 54 | 1st of 7, 8 times the middle | 16 ice and fishing games: one above 10,000 | Quick, small, still alive |
| **Five Horsemen** (Terminal, 29 May): colours call growing wilds. 96.0%, 25,000x | 40,169 · 80,412 · 13,983 · 9,177 · 6,532 · 5,712 · 5,727 · 5,853 | 393 | 2nd of 10 a day | Undead Outlaw had nearly the same return, top win and swing: 2,948 | Studio effect. Same maths failed elsewhere |
| **Lilith's Curse** (Monolith, 8 Oct): a full-reel wild walks and doubles. 96.7%, 50,000x | 50,335 · 7,944 · 5,668 | 325, falling | 1st of 12 | 63 demon and vampire slots: 7 above 10,000, five of them from push studios | Push, then normal |
| **Skull Gates** (Glass Cannon, 7 Aug): no text found. 96.7%, 50,000x | 56,578 · 3,697 · 2,188 · 3,308 · 2,641 | 172 | All four older games are steady | 29 dark slots: 2 above 10,000 | Kept 7% after a month, **below normal** (11%) |
| **Titan Storm** (Freaky Lab, 21 Oct): no text found. 96.7%, 25,000x | 6,256 · 1,777 · 915 | about 38 | 1.0 times the middle | 7 of 49 Greek slots did better | A normal launch, not a success |
| **Treasure Hunt** (Voidstudios, 30 Sep): no text found. 96.0%, 20,000x | 1,342 · 5,283 · 572 · 973 | 20, then a jump to 182 on 18 Dec, 73 now | 1.2 times the middle | 3 of 35 did better | Dead by November (20 a day) |
| **Dead And Breakfast** (Hotspot, 15 Dec): vampire hotel, coffins become full wild reels. 96.5%, 25,000x | 4,018 in 9 days | 272, falling | 1.2 times the middle | 2 of 96 did better | Too new. Its brothers also start with 3,000+, unexplained |

## 9. Small untied studios that did it: 22 games

Outside the top 100 or unranked at release, 90+ days old, 30+ people a day now. **17 of 22 are not reel slots** (from names). 11 were the studio's first game.
- **Quick or toy:** Drop the Boss 513 · Craps 130 · Plinko Xtreme 122 · Plinko 2 95 · Keno X 91 · Luck Engine 68 · Casino Poker 65 · Keno 2 62 · Bonus Keno 59 · Plinko Original 100000 57 · Scratch Mania 54 · Ice Bite 54 · AI Blackjack 43 · Brick Breaker 42 · Keno 2X 37 · Dice X 34 · Mines 2 34.
- **Slots:** Treasure Diving Extreme 224 · Da Hacker 138 · Big Lunker Bass Clusters 46 · Rise of Agartha 46 · Huff and Puff 35.

**Be honest about size.** Most of these are alive but tiny. Only 4 of the 22 have more than 125 a day. In November the middle one took $277,000 in bets, so players lost about $10,000 on it, before the studio's share. The middle small untied game of the same age took $402 in bets.

## 10. What earned success looks like

Six earned cases: Angry Balls, Plinko 100000, Drop the Boss, Blackjack 100, Plinko Xtreme, Scratch Mania.

| Trait | How many | Do same-kind failures have it too? | Counts? |
|---|---|---|---|
| Not a reel slot | 6 of 6 | In the matched test: no (about 5 to 8 of 55) | **Yes** |
| Rules known before the first bet (plinko, blackjack, scratch card, slingshot) | 5 of 6 | Yes, other plinkos and blackjacks. They kept players too, but few came | **Yes for staying, no for reach** |
| One single act per round | 6 of 6 | Yes | Only for staying |
| First or alone in its kind | 3 of 6 (slingshot, fall, scratch card) | No | **Yes, for reach** (three cases, so LIKELY) |
| First game of the studio | 3 of 6 | Yes | No |
| Low swing | 5 of 6 | Yes | No |
| Return, top win (100x to 100,000x), prices | Nothing shared | - | No |
| Slow fall: 30% to 92% left after a month (normal 10% to 17%) | 6 of 6 | - | This is the sign of earned success, not a cause |

**Looks like luck.** Which plinko wins. Scratch Mania against its own sequel (15,418 and 860). Every two-day jump.
**Two people can repeat.** (1) One well-known game, or one physical toy, kept plain. Toys are the bigger risk: five from the same weeks as Angry Balls died. (An own character on top is our opinion, not a finding.) (2) A kind that nobody has on the shelf yet. (3) A round that is understood before the first bet. (4) A small series of the same quick game: Degen Lab 4 of 4, LK7's blackjacks 2 of 3. (5) Release so that every game gets its one week in the New Releases row, and then judge it by what it keeps. The odds stay low: 12 of 155 kept 30+ a day, against 10 of 2,783 for everything else.
**Two people cannot repeat.** A real politician. The empty shelf of 2025. LK7's 73 games. The unexplained source behind Terminal, Daedalus and Glass Cannon. A jump.
**For our slots (OPINION).** Do not expect maths to hold people, and do not copy a theme because Motherclucker or Dead Canyon had it. Judge a slot against its own studio and against dead slots, not against its total.
**Care.** Many bets per player is a sign, never a target. It is also what harm looks like.

## 11. Ranking: how much can we learn?

1. **Angry Balls**: earned, still 687 a day after a year, and the act can be replaced by our own toy.
2. **Drop the Boss**: the twin test. Never the politician.
3. **Plinko 100000** with LK7's 31 failures.
4. **Plinko Xtreme** with Degen Lab's 8 dead slots. *Not on the list but bigger: **Keno Xtreme**, 1,766 a day after a year, the steadiest untied game of all 3,952. Warning: streamer Trainwreckstv won about $2.5M on it in January 2026 ([win.gg, 20 January](https://win.gg/trainwreckstv-win-stake-keno-xtreme/)), and its average bet is high.*
5. **Blackjack 100**. 6. **Scratch Mania** and its sequel.
7. **Motherclucker**: only for what makes it 2.2 times its brothers.
8. The Deep. 9. Ice Bite. 10. Dead Canyon. 11. Immortal. 12. Five Horsemen. 13. Grease Monkey. 14. Sugar Factory 2. 15. Lilith's Curse. 16. Hard Hat Havoc, as a jump. 17. Skull Gates. 18. Dead And Breakfast, too new. 19. Titan Storm. 20. Treasure Hunt.

## 12. What I could not see, and limits

- I read numbers and texts only. No screens, sound, or lobby places.
- No official text exists for Grease Monkey, Skull Gates, Titan Storm, Treasure Hunt, Plinko Xtreme and Scratch Mania.
- Kinds are read from names. Quick games with odd names sit under "everything else".
- 21 steady games is a small number. The 30+ a day test (64 games) and the same-studio test point the same way.
- Player counts before October 2025 are not published. December covers 23 to 24 days.
- "Untied" means report 13 and I found no tie. "Nothing found" is not proof. Only the main studios were searched. The Originals (Craps, AI Blackjack, 98% return) was not.
- Prices and winning-spin shares come from the maths atlas and cover about 4 in 10 slots.
- I opened one next.io page before I checked its rules for robots. They forbid it, so I stopped. Sites that forbid readers were not used.
