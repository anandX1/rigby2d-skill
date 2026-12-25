# Growing-board slots

25 December 2026. A growing-board slot is one where numbers, zones or the board itself build up inside one bet or one bonus. This covers what the type does for players, which kinds are taken, the maths traps, and ten ideas where a character causes the growth.

**Labels.** MEASURED = our count from official Insights data (24 Nov to 23 Dec 2026), a rules page, or our own simulation. SOURCE = linked or named. OPINION = our reading. "Luck" is how often a random group of the same size does at least as well.

**Terms.** "Against same age" compares days per player with games of similar age (1.00 = typical). "Same age and size" also matches player count. "Tied" follows [13-ADVANTAGE-AUDIT.md](../dark-comedy/13-ADVANTAGE-AUDIT.md). "None listed" means the studio is not on that list. Most small studios were never checked, so it does not mean clean.

**Files.** [games.csv](games.csv) has 149 rows: 140 Engine games, 9 from elsewhere, with prices, RTP and studio ties. Scripts are in `scripts/`, simulations and their results in `sims/`, raw data in `cache/`.

## Short answer
1. **The type does not keep players better.** Without tied studios, 28 growing boards score 1.00 and 190 other games score 1.00 (MEASURED).
2. **Nothing solid is left in the numbers for a small studio.** Growing boards from untied studios do not reach more players either. The apparent advantage came from Donut, Paperclip and other tied studios, and from their games being bigger. One weak hint remains, more bets per player, and it could be luck.
3. **It does no harm.** The likely range for an untied studio is 0.98 to 1.03, so holding is a reason neither for nor against it.
4. **Doubling squares are crowded.** They are 67 of the 131 growing boards we tagged. About one in six described games released in December is a growing board.
5. **Zones, spreading, changing board size and per-reel numbers are rare.** Rare means open. It does not mean proven.
6. **If a character idea needs growth, start with Sunbed war.** Knock-through and Fence war come next. Their numbers are in part 2.

## 1. Without tied studios: does the type keep or bring players?
**No.** Games with 300+ players, at least 8 days old, with a readable rule. The middle game is shown (MEASURED).

| Studios counted | Growing boards (studios) | Other games (studios) | Same age: growing / other | Luck | Same age and size: growing / other | Luck |
|---|---:|---:|---:|---:|---:|---:|
| All | 46 (37) | 327 (134) | 1.05 / 1.03 | 41% | 1.02 / 1.03 | 71% |
| Without Donut and Valkyrie | 42 (35) | 305 (132) | 1.03 / 1.03 | 51% | 1.01 / 1.02 | 67% |
| **Without any tied studio** | **28 (26)** | **190 (111)** | **1.00 / 1.00** | **41%** | **1.00 / 1.00** | **47%** |
| Also without studios in a Stake prize or shared push | 27 (25) | 159 (101) | 1.00 / 1.00 | 43% | 0.99 / 1.00 | 76% |
| Tied studios only | 18 (11) | 137 (23) | 1.35 / 1.14 | under 1% | 1.13 / 1.10 | 26% |

- **One vote per studio, untied:** 1.00, likely range 0.98 to 1.03.
- **Against their own studio's other games, untied:** 7 of 14 studios did better with the growing board. That is a coin toss.
- **Bets per player, untied:** 1.17 against 1.03, luck 10%. With one vote per studio it is 1.14, likely range 0.93 to 1.41. This is the only hint left, and it is too weak to plan on.
- **Tied studios** look better by age (8 of 11 beat their own other games). Once size is matched too, it is 6 of 11 and nothing clear is left.
- **The earlier finding** of 1.29 against 1.09 used 18 games, most from tied studios. The audit re-ran it without them on 6 games: 1.00 against 1.01. Our larger set agrees.
- **Midas Squares** scores 1.28 where its studio's middle game scores 1.04. It is 21st of Paperclip's 77 games with 300+ players: good, not special. Its last week was 0.80 of its first.

**Reach, untied studios only** (official description, any age, released by 16 December; MEASURED)

| | Growing boards (82) | Other games (501) | Luck, two-sided |
|---|---:|---:|---:|
| Middle players in 30 days | 177 | 187 | no real gap |
| Passed 1,000 players | 7 (9%) | 75 (15%) | 17% |
| Passed 5,000 players | 0 | 16 (3%) | 15% |
| Studio's first game passed 1,000 | 0 of 19 | 10 of 128 (8%) | 36% |

Two untied doubling games did get big in December: Viking Dash (15,245 players) and Sugar Free (14,171). They are not in the table because they have no description, and we found them by looking through large games with candy or dash names. They show it can happen, not how often. Viking Dash also has an unusual average bet of $9.00, and both were under three weeks old.

**The main hole:** only 3 untied growing boards are over a month old (Lab Breach, Storm of Zeus, Da Guinea). Nobody can yet say how the type holds over months for a small studio.

**With tied studios the picture looks very different,** which is where the idea came from. Their 18 growing boards have a middle of 10,070 players, against 3,369 for their 137 other described games (300+ players, MEASURED). We cannot split the studio from the board here: a few very strong studios made most of these 18. Untied studios show no such gap, so do not count on it (OPINION).

## 2. The best rules: ten twists where a character causes the growth
All OPINION. Every character is an invented adult from no named country. Titles are working titles. We only checked them against Engine game names.

| # | Idea | The rule in one sentence | Resets | Cap | Closest rival | Unlike our games | Main reason to say no |
|---:|---|---|---|---|---|---|---|
| **1** | **Sunbed war** | An early riser throws towels on loungers as each spin starts, and a win touching a towel pays × the number of towels, doubled per full row, then all its squares get towels | Each spin; stays in the bonus | 49 towels = top win | Midas Squares | Nothing hidden to open; squares are counted | "×14" looks smaller than "×1,024" |
| **2** | **Knock-through** | A home improver who wants "a bit more space" knocks out the wall or ceiling a win touches, the board gains a reel or row, and the number behind it joins one total for every later win | Each spin; stays in the bonus | 8×8 | Pirots, Bomboclock | None of ours changes size | Squares shrink on phones; most work to build |
| **3** | **Fence war** | A neighbour owns the left reel, a win on his land pays × his number, and a win at his fence makes him shove it one reel on | Each spin; stays in the bonus | 7 reels, ×50 | Midas Squares | Land is not wild and nobody fights, unlike Butcher vs Glutton | Nearest to one known game; fences are not familiar everywhere |
| 4 | Fly that will not die | After each winning drop he swings something bigger (1 square, 2×2, 3×3, 5×5, whole board), and every smashed square gets a new symbol and +1 | Each spin; weapon never shrinks in the bonus | Whole board, fifth swing | Helper blasts as in Grand Twerk Auto | Missprint's tools open tiles; this is one act that escalates | The fly is tiny on a phone |
| 5 | Queue pusher | Winning squares leave a ×2, then granny rams her trolley along one row and equal numbers that meet merge into double | Each spin; stays in the bonus | ×1,024 | Lab Breach | None of ours merges numbers | Numbers move while symbols stay; slow to follow |
| 6 | Uncle's dance circle | Each winning drop his hip bump widens the circle (2×2 up to 5×5) and everyone inside turns into one symbol | Each spin; circle stays in the bonus | 7×7 | Honey Rush | Chuckles makes wilds; this makes one big group | Every circle is itself a win, so it feeds itself and needs a hard stop |
| 7 | One plug too many | Each winning square plugs a lead into its reel for +1, and a win pays × the sum of its reels | Each spin; stays in the bonus | ×25 a reel, all full = blackout | We're Cooked | No reel counters in ours | Almost the same rule exists; unsafe act must stay absurd |
| 8 | The hoarder | Each winning drop she stuffs the bottom row with junk, so the board loses a row and the number doubles | Each spin; junk stays in the bonus | Last row, ×64 | The Devil's Squeeze (outer reels close, numbers rise; 2,913 players in its first week) | Ours never shrink | A smaller board wins less, so the feature chokes itself |
| 9 | Noise from above | Each winning drop she bangs the ceiling with a broom, and new symbols falling through the crack carry its number (×2, ×3, ×5, ×10) | Each spin; crack stays in the bonus | Fifth bang, the neighbour's bathtub drops in | Tumble multipliers | New symbols carry it | Under the picture it is an old mechanic |
| 10 | The gossip | A win starts a rumour, and with every drop it jumps to the next square and is worth +1 more | Each spin; stays in the bonus | ×20 a square | Axoweed, Infected | None of ours spreads | Grows without the player seeing why; whispering needs words |

Situations 1, 4, 5, 6, 7 and 9 also score well in [3-COMEDY.md](../dark-comedy/3-COMEDY.md). Fence war ranked only 42nd there.

### The best three, simulated
Natural random play, no weighting: 1,000,000 base spins and 60,000 bonuses of 10 spins each, priced at 100. A feasibility check, not production maths (`sims/sim_grow.py`, results in `sims/results.txt`). Each run took about a minute on a busy PC, and the script now uses smaller defaults.

- **Sunbed war:** 7×7, 1 to 5 towels each spin. The bonus starts with 2 and he throws one more each spin.
- **Knock-through:** 5×5 at the start, numbers of ×1 to ×100 behind the walls. The bonus starts with a total of 5.
- **Fence war:** 7×7, he starts with 1 reel, sometimes 2 or 3. Ladder ×2, 3, 4, 5, 6, 8, 50. The bonus starts with 2 reels.

| | Sunbed war | Knock-through | Fence war | Real growing boards |
|---|---:|---:|---:|---:|
| Whole game pays nothing | 78.6% | 75.8% | 78.5% | 74 to 89% |
| Base spin beats the bet | 21.2% | 10.7% | 17.3% | 6.5 to 13% |
| Growth pays or moves in a base spin | 4.2% | 17.1% | 7.1% | not known |
| Character acts | every spin | 17.1% | 7.1% | not known |
| 10×+ | 1 in 103 | 1 in 85 | 1 in 108 | 1 in 69 to 191 |
| 100×+ | 1 in 936 | 1 in 634 | 1 in 1,108 | 1 in 553 to 940 |
| 1,000×+ | 1 in 85,000 | 1 in 76,000 | 1 in 86,000 | 1 in 11,000 to 62,000 |
| Bonus comes | 1 in 300 | 1 in 236 | 1 in 260 | |
| Bonus average / middle | 100 / 58 | 100 / 54 | 99 / 47 | 96 to 97 / 17 to 71 |
| Bonus under a quarter of price | 27% | 31% | 26% | 17 to 55% |
| Bonus beats its price | 32% | 33% | 23% | 19 to 31% |
| Bonus of 1,000×+ | 1 in 283 | 1 in 323 | 1 in 330 | |

"Real" is the base mode and the 100× bonus of the nine growing boards with full tables in our atlas (not every one sells a 100× bonus).

**What the numbers say**
- All three give ordinary, healthy shapes without tricks, and all stop by themselves.
- **All three are thin at the top.** 1,000× is rarer than in the real games, and no run reached the 25,000× cap. Each needs a high-start single spin or a richer last step.
- 1,000× odds rest on about 200 bonuses each, so they are good to roughly 15%.

**1. Sunbed war, our pick.** One throw is a simple, quick move. A lost spin still shows towels. One number is easy to read on a phone. The end is clear without words: no lounger left. Weak spot: growth adds, so full rows must carry the thrill.

**2. Knock-through.** Growth shows most often, and a wall coming down is the strongest hit. The board is also the richest at 100×. Weak spots: the most dead bonuses, shrinking squares, and the most screen work.

**3. Fence war.** The easiest to explain: his side keeps getting bigger. Weak spot: the closest to Midas Squares, so the fence rule and the ladder must stay clearly our own.

## 3. Gaps, and what could be luck
- **Coverage.** We asked the official API about the top 1,200 games, but only about 20% have any text. Large growing boards with no text can be missing. We opened the public demos of 38 more, chosen by name, and 24 gave readable rules.
- **Tagging.** One reader tagged 140 games by hand from descriptions. Eight rules are marked "low" confidence.
- **Ties** come from the audit. Most small studios were not checked, so an untied studio may have help nobody found.
- **Many tests.** We ran dozens of comparisons. One or two at 10% luck are expected even if nothing is there.
- **Small groups.** Zone, spread, board size and per-reel results rest on 1 to 4 untied games each.
- **No proof for the ideas.** Nothing here shows that players want sunbeds, walls or fences.
- **Not done:** no game was timed on video or viewed on a phone. Rules of Nitropolis, Snake Arena, Fat Rabbit, Infectious 5 and the growth step in Jammin' Jars were not confirmed. SlotCatalog and review pages are second-hand. Names were not cleared outside Engine.
- **Simulation limits.** Real reels, scatters inside the board, extra modes and the exact 96% were not built. Bonus odds are what a 96% game would allow.

## 4. The games
| Game | Studio tie | Released | Players | Days per player | Against same age | Same age and size | How it grows | Resets (base) | Cap | Bonus | Max win |
|---|---|---|---:|---:|---:|---:|---|---|---|---|---:|
| Ganja Snail | creator | 2026-07-28 | 177,747 | 3.78 | 2.45 | 2.06 | Winning square lights up, then doubles; three helper symbols double more. A win pays × the sum of its squares | each spin, and in the normal bonus | ×4,096 or MAX | stays only in the 300× bonus | 50,000× |
| Hot Tub Kuck | creator | 2026-12-03 | 70,408 | 1.59 | 1.49 | 1.11 | First win ×2, later wins +2. Every 10 winning squares fire one of five helpers | each base spin | ×4,096 or MAX | squares and charge stay 10 spins | 50,000× |
| Sugar Nana | tied | 2026-11-25 | 68,855 | 1.57 | 1.46 | 1.07 | Candy bombs leave numbers. Numbers under one win are multiplied together | each base spin | not stated | stays; dearer ones start with 1 or 2 numbers | 100,000× |
| Zeus Dash | tied | 2026-11-26 | 59,572 | 1.77 | 1.64 | 1.20 | Winning square doubles, thunderbolts help, sum | each base spin | ×4,096 or MAX | stays 10 spins; Super starts at ×2 | 100,000× |
| Candy Dash 2 | tied | 2026-08-27 | 25,225 | 2.44 | 1.60 | 1.32 | Starts at ×2, then doubles. Some symbols blast 3×3 | each base spin | ×4,096 | stays | 50,000× |
| Chonk | tied | 2026-11-17 | 24,939 | 1.52 | 1.19 | 1.01 | Lit, then ×2, then doubles. Every 25 winning symbols fire a helper | each base spin | ×512 | stays; dearer ones start lit, ×2, ×4 or ×8 | 50,000× |
| Midas Squares | tied | 2026-11-02 | 21,980 | 1.73 | 1.28 | 1.14 | One golden zone. A win touching it doubles its number and adds a row or column | each base spin | full 7×7 board | starts 3×3, keeps size and number 10 spins | 25,000× |
| Viking Dash | none listed | 2026-12-07 | 15,245 | 1.59 | 1.48 | 1.20 | Marked, then doubles. Hammer and rainbow wilds help | each base spin | ×4,096 | stays 10 spins; dearer ones start with random marks | 50,000× |
| Sugar Free | none listed | 2026-12-16 | 14,171 | 1.24 | 1.16 | 0.97 | ×2, then doubles | each base spin | ×8,192 | stays 8 to 10 spins; dearer ones start at ×2 or higher | 50,000× |
| Gummy Outlaws | tied | 2026-11-20 | 13,962 | 1.72 | 1.38 | 1.26 | Square numbers grow and stay in the bonus (exact rule not read) | not stated | not stated | stays 10 spins | 25,000× |
| Candy Dash | tied | 2025-10-13 | 10,104 | 2.43 | 1.62 | 1.39 | Numbers that land stay in the bonus | each base spin | not stated | stays 10 spins | 5,010× |
| Waylanders Cup | creator | 2026-06-17 | 10,036 | 2.26 | 1.46 | 1.29 | Doubles with each win landing on it | each base spin | not stated | stays | 100,000× |
| Sugar Rift 1K | tied | 2026-06-06 | 6,939 | 2.27 | 1.47 | 1.29 | Marked, ×2, doubles | each base spin | ×1,024 | three kinds, not read further | 50,000× |
| Jawsome | tied | 2025-05-01 | 6,015 | 1.18 | 0.79 | 0.73 | Bubble, ×2, doubles | each base spin | ×1,024 | stays | not checked |
| Viking Roos 1k | tied | 2026-09-25 | 4,421 | 1.78 | 1.16 | 1.13 | ×2 up to ×1,024 | each base spin | ×1,024 | not described | 50,000× |
| Lab Breach | Stake prize | 2026-10-19 | 4,117 | 1.79 | 1.19 | 1.15 | Slime patches carry numbers, touching patches add | not stated | not stated | two kinds, not read further | 20,000× |
| Infected | none listed | 2026-12-10 | 3,915 | 1.12 | 1.04 | 0.96 | Zombie head spreads the infection, infected wins multiply (opening screen only) | not stated | ×4,142 shown | three kinds, not read further | 25,000× |
| Gym Rat | creator | 2026-05-28 | 3,651 | 1.71 | 1.11 | 1.04 | Glowing zone, 1 square to 3×3, rising number | each base spin | ×4,096 | 6 spins, number stays | 25,000× |
| Seventh Eye II: The Gaze | none listed | 2026-12-02 | 1,206 | 1.03 | 0.97 | 0.95 | In one bonus a full row opens the next row | bonus only | 6×6 | respins | 50,000×\* |
| Bomboclock | none listed | 2026-12-19 | 985 | – | – | – | A compass adds a row or a reel, 5×3 to 8×8 | each base spin | 8×8 | size stays | 1,000,000×\* |

\* Largest number in its own text, not checked. Players are the 30 days to 23 December. Newer games had fewer days to collect them.

Usual price list: 1×, 3×, 100×, 300×, 500× and one or two single spins at 1,000× to 2,500×. Exact prices per game are in games.csv.

**Outside Engine (SOURCE)**

| Game | Released | Growth rule | Resets | Cap | Bonus | Max win |
|---|---|---|---|---|---|---:|
| [Sugar Rush](https://slotcatalog.com/en/slots/Sugar-Rush) (Pragmatic) | Jun 2022 | Winning spot is marked, next win makes ×2, then doubles. Numbers add | Each base spin | ×128 | Spots stay for 10 to 30 spins | 5,000×, 1 in 2.34M |
| [Sugar Rush 1000](https://slotcatalog.com/en/slots/Sugar-Rush-1000) | Mar 2024 | Same rule | Each base spin | ×1,024 | Spots stay. Dearer bonus starts with ×16 in the centre | 25,000×, 1 in 12.8M |
| [Le Bandit](https://slotcatalog.com/en/slots/Le-Bandit) (Hacksaw) | Aug 2023 | Winning squares turn gold, a rainbow opens them into coins, clovers and pots | After opening | 10,000× | Three tiers, each keeps more | 10,000× |
| [Pirots](https://slotcatalog.com/en/slots/Pirots) (ELK) | Mar 2023 | Bombs collected by birds push the board from 5×5 to 8×8 | Each base spin | 8×8 | Size and gem levels carry over | 20,000× on that page |
| [Fire in the Hole xBomb](https://www.casinos.com/slots/fire-in-the-hole-xbomb) (Nolimit) | not read | 3 of 6 rows open, each collapse opens more | Each base spin | 6 rows | Coins, 3 lives | 60,000× |
| [Cubes 2](https://www.slotstemple.com/us/free-slots/cubes-2/) (Hacksaw) | not read | Wins add rings to the board | Each base spin | 11×11 | Size stays | 11,000× |
| [PopWins games](https://casinobeats.com/2021/09/02/avatarux-popwins-defines-us-and-is-part-of-our-brand-identity/) (AvatarUX) | not read | A winning symbol leaves two, so the reel grows | Each base spin | By game | By game | By game |
| [Honey Rush](https://slotcatalog.com/en/slots/Honey-Rush) (Play'n GO) | Oct 2019 | A meter of 20, 40, 80 and 160 winning symbols lays bigger colonies of one symbol | Not stated | 37 symbols | Not read | 9,000× |
| [Pirots 4](https://www.olbg.com/slots/games/pirots-4) (ELK) | not read | 6×6 to 8×8 | Each base spin | 8×8 | Not read | 10,000× |

[Jammin' Jars](https://slotcatalog.com/en/slots/Jammin-Jars) (Sep 2018, 20,000×) is a neighbour: its moving wilds keep their numbers through the free spins. The page does not give the growth step.

## 5. The kinds compared
Untied games released 1 October to 16 December (MEASURED). For scale, other described untied games released to 9 December have a middle of 172 players, and 13% pass 1,000. Groups under 10 games say almost nothing. Doubling squares include Viking Dash and Sugar Free, which we looked for by name.

| Kind | Tagged on Engine | Untied, recent | Middle players | Passed 1,000 | Our reading |
|---|---:|---:|---:|---:|---|
| Doubling squares | 67 | 34 | 240 | 6 | **Crowded.** Needs a famous studio or a much better look |
| A symbol or character drops numbers | 18 | 12 | 178 | 1 | Busy |
| Marked squares opened for prizes | 14 | 11 | 146 | 0 | **Weak so far** for small studios |
| Squares climb by steps | 10 | 6 | 173 | 0 | No sign of an edge |
| Board gains rows, reels or cells | 8 | 4 | 452 | 1 | **Open** |
| One zone grows | 5 | 1 | 4,117 | 1 | **Open.** That one game (Lab Breach) had a Stake prize push |
| One number per reel grows | 5 | 3 | 98 | 0 | Rare, and small so far |
| Squares pass it to neighbours | 4 | 3 | 133 | 1 | **Open,** hardest to control |
| One wild creature grows (neighbour type) | 9 | 4 | 254 | 0 | Paperclip owns it: Xmas Xpand, Alice |

**Also open:** a board that gets smaller while the number rises. We know one, The Devil's Squeeze, and did not search for others.

**Clear disappointments:** Jawsome (0.79, 45th of 46 Massive games) and Gym Rat (18th of 29 Donut games, despite a creator owner and 97.7% RTP). The rule alone saved neither.

**Crowding by month:** growing boards were 5 of 50 described games in September, 10 of 114 in October, 44 of 236 in November and 56 of 328 in December.

**A character already causes the growth in:** Mudgut (troll slams the floor), Gull Gang (gulls peck), Gangster's Cut (boss stamps), Dad Bod (thrown ball), Sewer Flush (tide), Axoweed (pollen), Iron Curtain Call (falling men), Fire Demon, Late Bloomer. These nine have 4 to 509 players. Three did better: Infected (3,915), Grand Twerk Auto (guns, 1,414) and Miss Claws (1,376). An act alone guarantees nothing.

## 6. What makes growth readable and exciting
We looked at screenshots of 4 to 6 demo spins each of six games (MEASURED, small sample).

| What we saw | Game |
|---|---|
| A framed gold zone with one big ×8 is on the board in every spin, even lost ones | **Midas Squares** |
| Lost spin shows no trace of growth at all | Zeus Dash, Sugar Nana, Infected |
| First win leaves a pale lilac tile on white, easy to miss. A donut fills beside the board (11/25) | Chonk |
| Winning squares get thick green frames, the rest goes dark, a bar fills (6/10) | Hot Tub Kuck |

**Growth hardly shows by itself (MEASURED, our simulation of plain doubling squares without helpers, 1M spins).**
- A win lands on an already marked square in only 3.9% of base spins.
- When it does, the highest square usually ends at ×2, and at ×4 or less in 99 of 100.
- In a 10-spin bonus the middle highest square is ×8. One bonus in 100 reaches ×128. The ×1,024 on the poster is almost never seen.
- So five of the seven doubling or stepping games whose rules pages we read add **helpers** that push squares or force more wins: lighters, bolts, gems, meters (Ganja Snail, Hot Tub, Zeus Dash, Chonk, Cosmic Trinity). Viking Dash adds special wilds. We saw none in Sugar Free.

**What to do (OPINION)**
1. Put the growth on the board as the spin starts, so a lost spin still shows it. Real values only.
2. Use one big number for the board. A 7×7 board on a 390-pixel phone gives about 50 pixels a square, too small for "×1,024".
3. Give each step its own look: empty, claimed, strong, top. Colour and shape first, digits second.
4. Let the character cause every step in under about a second, without covering the board.
5. Show the end point: a full beach, a full lawn, a house with no walls left.

**Common faults**
- **Slow bleed.** Base spins that pay something but no more than the bet: Zeus Dash 15.5%, Sugar Rift 13.1%, Midas Squares 13.0%, Chonk 11.6%, Hot Tub 8.5%, Ganja Snail 3.2% (MEASURED). Our [Mr. Chuckles study](../../../games/mr-chuckles/docs/MATHS-RESEARCH-2026-12-23.md) links such crumbs with lower loyalty (−0.64 across 22 games, weaker at one vote per studio, so likely, not proven).
- **Long tumbles.** Our bonuses average 4 to 8 winning drops, but the longest had 15 to 30. At a second each, that needs a skip and a faster late pace.
- **Clutter.** Meter, side panels, square numbers and win amounts together, as in Chonk.

## 7. Maths traps

| Trap | Evidence | What to do |
|---|---|---|
| **Growth runs away** | Same doubling game, same paytable: the bonus is worth 16 bets, then 133, then 462, as symbols clump a little more (10%, 20%, 25%). Start every square at ×2 and 133 becomes 750. (MEASURED, 30,000 bonuses each) | Fix the reels first, then the starting board, then pays. Change one at a time. Prefer growth that stops itself: a full board, a last wall |
| **Claiming every winning square** | In our first Sunbed version, 12% of bonuses hit the top win | Only wins that touch a towel add towels |
| **Dead bonuses** | 100× bonuses that return under a quarter of the price: Candy Dash 55%, Sugar Rift 42%, Candy Dash 2 28%, Ganja 27%, Chonk 25%, Sugar Nana 25%, Zeus 24%, Hot Tub 17% (MEASURED, real tables) | Aim for 25% or less. Start the bonus with some growth already there |
| **Thin top end** | Base top win: Candy Dash 1 in 200 million, Hot Tub 1 in 52 million, Midas Squares 1 in 2 million (MEASURED). Engine's guide is 1 in 10 million (our `studio/library/maths/benchmarks.md`) | Sell the top through a single spin that starts high, and make the full board a real, reachable result |
| **Too many empty spins** | Ganja Snail's base pays nothing 89.2% of the time. Midas Squares on Extreme reaches 96.5%. Engine's maths page says 90% "may be grounds for rejection" (SOURCE, our note of 24 Dec) | Stay under about 87% |
| **Book size** | At most 20 modes ([math file format](../../stake-engine/math/math-file-format.md)). Our `methods.md` gives 10M rounds and about 4 GB per file, 1 MiB per round | Store only the squares that change, not the whole board each drop |
| **Copying one game's maths** | Engine refuses it (ticket 5730, in PROVEN-SET.md) | Take the shape of the table, not one game's rule and numbers |

**Tables to start from** (maths atlas): base from `paperclip/midas-squares` (80.5% nothing, 100×+ 1 in 553) or the base-classic family (86.5% nothing, 100×+ 1 in 737). The 100× bonus from `titan/chonk` or `paperclip/zeus-dash` (middle about 0.5 of price, a quarter dead).

## What we would do with this
Do not choose a growing board because of statistics. Pick the character and the act first. Use growth only if the act needs it, take a rare kind, keep one number on the board, and test Sunbed war as a grey-box before any art.
