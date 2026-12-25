# C · What the big Engine studios changed after many releases

Pulled 25 Dec 2026 from the public Engine Insights API (mode prices partly from circus.fyi public demo pages). Release list: `C-studio-releases.csv` (574 games, 15 studios). Scripts and cached responses: `cache-studios/` (run `fetch.py`, `modes.py`, `an.py`, `st.py`, `st2.py`, `mk.py`).

## How to read the numbers
- **Peer index** = a game's players in its better month (release month or the next), divided by the median of all study-studio games released that month. 1.0 = typical for these 15 studios that month. This removes platform growth and crowding.
- **The platform fell hard underneath everyone.** Random sample of up to 90 releases a month: median first-full-month players 1,151 (Oct 2025 releases), 328 (Mar 2026), 224 (Jul), 122 (Oct), 52 (Nov). The study studios' own median peak went 61k -> 30k -> 8k (Nov, partial and flooded). Raw player counts of old and new games are not comparable.
- **Players data starts Oct 2025.** Older games have no first-month figure, and their all-time count misses earlier months. Nov 2026 first full month is December up to the 24th. December releases have none.
- Only games still live are listed, so dropped games are invisible (survivorship).
- Theme is my hand coding from names and descriptions. Mechanic is published for only about a quarter of games.
- Max win for Massive is unreadable in the API (0-250) and is excluded.
- Peers are 15 successful studios, so "below 1.0" is still far above the platform median.

## Studios
| studio | games | first | per month (life / last 60d) | >10k | >50k | top 1 / top 2 share | peer index early half -> late half | top2 share of turnover |
|---|---|---|---|---|---|---|---|---|
| paperclip | 79 | 2025-05 | 4.1 / 5.0 | 69/70 | 49/70 | 6% / 11% | 1.20 -> 1.89 (n=59) | 35% |
| titan | 86 | 2025-05 | 4.3 / 4.5 | 71/78 | 38/78 | 7% / 13% | 1.27 -> 1.15 (n=60) | 18% |
| uppercut | 111 | 2025-10 | 7.8 / 29.0 | 56/58 | 19/58 | 5% / 9% | 0.77 -> 0.77 (n=88) | 20% |
| twist | 54 | 2025-05 | 2.7 / 3.0 | 42/49 | 19/49 | 10% / 18% | 1.40 -> 1.56 (n=25) | 23% |
| massive | 46 | 2025-05 | 2.3 / 0.0 | 43/46 | 24/46 | 7% / 13% | 0.87 -> 1.42 (n=22) | 26% |
| valkyrie | 28 | 2025-11 | 2.2 / 3.0 | 23/23 | 18/23 | 15% / 27% | 1.19 -> 1.44 (n=26) | 75% |
| donut-gaming | 30 | 2026-01 | 2.7 / 5.5 | 20/20 | 8/20 | 33% / 38% | 0.54 -> 0.93 (n=23) | 55% |
| pocket-play | 65 | 2026-03 | 7.2 / 17.0 | 32/32 | 6/32 | 10% / 17% | 0.55 -> 0.68 (n=49) | 27% |
| terminal-games | 22 | 2026-05 | 3.0 / 5.0 | 13/13 | 10/13 | 17% / 26% | 1.80 -> 1.02 (n=18) | 32% |
| coreffect-interactive | 9 | 2025-08 | 0.6 / 0.5 | 8/9 | 4/9 | 45% / 63% | 0.95 -> 0.60 (n=6) | 73% |
| mirror-image-gaming | 7 | 2025-06 | 0.4 / 0.5 | 5/7 | 3/7 | 53% / 80% | 0.64 -> 1.76 (n=4) | 94% |
| evoslot | 20 | 2025-12 | 1.7 / 3.0 | 15/15 | 2/15 | 22% / 37% | 0.29 -> 0.63 (n=17) | 44% |
| daedalus | 8 | 2026-07 | 1.6 / 1.5 | 5/5 | 2/5 | 28% / 52% | 1.50 -> 1.12 (n=7) | 73% |
| giga | 2 | 2025-12 | 0.2 / 0.0 | 2/2 | 2/2 | 83% / 100% | 0.71 -> 3.35 (n=2) | 100% |
| sunnie-gaming | 7 | 2026-05 | 1.0 / 1.0 | 5/5 | 4/5 | 21% / 41% | 0.54 -> 1.32 (n=6) | 45% |
Studios were chosen as the top ten by all-time players and turnover (Paperclip, Titan, Twist, Valkyrie, Massive, Donut, Uppercut) plus Terminal, Pocket Play, Evoslot, and five small ones (Coreffect, Mirror Image, Giga, Daedalus, Sunnie).

## Cross-studio patterns

### What they do more of now than in their first 5 games
Compared first 5 games with last 10, for the 10 studios with 15+ games.

| Pattern | Count | Numbers | Read with care |
|---|---|---|---|
| Higher max win | 8 of 9 (Terminal flat at 50,000x; Massive excluded) | Paperclip 5,010x -> 40,000x; Titan 10,000x -> 50,000x; Donut 10,000x -> 50,000x | The whole platform did the same: median max 5,000x (2025) -> 25,000x (Sep-Dec 2026). Following the market, not a secret. |
| More bet modes | 6 of 9 up clearly (Massive has no mode data) | Paperclip 3 -> 10, Titan 4 -> 10, Uppercut 4 -> 9 | Games with 8+ modes do **not** get more players (index 1.00, against 1.02 for 5-7 and 1.10 for 4 or fewer). Counter-examples: Valkyrie 5 -> 4, Pocket flat at 10. |
| Sequels and series | 8 of 10 have one in their last 10 (none could in the first 5) | Titan 10 sequel games, Twist 10, Paperclip 12, Uppercut 24 | Counter-examples: Terminal (0 sequels, highest median index 1.65), Pocket (2 of 65, neither in last 10). |
| Faster releases | 8 of 10 (Titan flat 4.3 -> 4.5; Massive stopped) | Uppercut 7.8 -> 29 a month, Pocket 7.2 -> 17, Donut 2.7 -> 5.5 | The two that flood most sit below typical: Uppercut index 0.77, Pocket 0.61. Volume did not buy quality. |
| Meme / crime / modern-life themes | 5 up, 3 down (mixed) | average share 11% -> 19% | Weak: a first-5 sample is tiny. |
| Holiday skins | 6 up, 0 down | 0% -> 6% | Season (Nov-Dec), not strategy. |

### What they stopped or cut back
- **Pirate/sea:** share fell in 4 of 10 studios, rose in none (7% -> 0% of last 10). Pirate index 0.80.
- **Candy/food:** down in 4, up in 1 (7% -> 3%). But candy index is 0.98, so this is not clearly a loser.
- **Myth** is mixed (4 up, 3 down): it stays the biggest block. Valkyrie moved from all-myth (first 5) to myth plus horror.
- **Uppercut's two template series** ("... 1000" and "... Doubles") stayed at about 1-2 a month while the other releases jumped to 28 in November. The series index is 0.76.

### What performs, across studios (peer index, all 15 studios)
| Theme | games | median index | share at 2x+ | studios above 1.0 |
|---|---|---|---|---|
| Meme / crime / modern life | 45 | 1.18 | 31% | 5 of 10 |
| Myth | 66 | 1.15 | 27% | 8 of 11 |
| Sci-fi | 29 | 1.20 | 14% | 5 of 10 |
| Animal cartoon | 42 | 1.06 | 26% | 6 of 8 |
| Horror | 42 | 1.06 | 14% | 6 of 11 |
| Candy / food | 24 | 0.98 | 25% | 4 of 8 |
| Pirate / sea | 20 | 0.80 | 10% | 3 of 8 |
| Generic fantasy | 63 | 0.73 | 6% | 3 of 9 |
| Sport | 12 | 0.59 | 0% | 2 of 7 |

(Asian/anime 1.35 on only 8 games in 3 studios. Gaps between the middle themes are small; the clear signal is that generic fantasy, sport and pirate sit low.)

**Mechanics** (only where published, so biased towards better-known games; unpublished games have index 0.89): collect / hold-and-win 2.29 (n=5), cluster 1.67 (n=26, 9 studios, 8 above 1.0), scatter pays 1.42 (n=7), wild features 1.24 (n=15), paylines 1.08 (n=28), burst/physics 0.90 (n=12). The repo's `MECHANICS-NUMBERS.csv` tags ("numbers grow on board squares", "reel wilds with a number", "collects prizes") score 2.3-3.7 here, but those games were picked for being hits, so that is **not** evidence.

**Max win:** index 2.2 above 50,000x (n=25), 1.46 at 25-50k, 0.93 at 10-25k, 0.86 at 10,000x or less. Confounded: studios give flagships the high cap, and high caps are newer.

### Later games against early games
Peer index, early half -> late half (10 studios with 15+ indexed games): **up** in Donut (0.54 -> 0.93), Evoslot (0.29 -> 0.63), Massive (0.87 -> 1.42), Paperclip (1.20 -> 1.89), Twist (1.40 -> 1.56), Valkyrie (1.19 -> 1.44), Pocket (0.55 -> 0.68, small). **Flat:** Uppercut. **Down:** Titan (1.27 -> 1.15), Terminal (1.80 -> 1.02, its first game is still its biggest).
This is where fame and placement matter most: Engine orders New Releases by the team's 30-day Insights ranking (`docs/stake-engine/promote/promote.md`), and sells paid promotion. A studio that already has players gets a better slot for its next game, so "they learned" cannot be separated from "they are placed higher".

### Sequels
- 36 sequel/series games (10 studios) have median index 1.54 against 0.98 for new ones; all 10 studios have a sequel median above 1.0.
- Against their own original: 23 of 36 did better (median 1.2 -> 1.6).
- **But if the original was already a 2x hit, only 2 of 9 sequels beat it** (8 of 9 still stayed above typical, median 1.93). Sequels keep the audience; they rarely grow a big hit.
- Counter-examples: Uppercut's template series (0.76); Ganja Snail 500k -> Xmas MatchWin 41k (a new mechanic on a known name, and only two weeks old); Mirror's Diwali re-skin 3k.
- Reskins with identical maths (same max win, RTP and standard deviation) are rare: 2 of 574, both Mirror Image's "Neta" games. Near-copies would not be caught by this test.

### Dependence on the best 1-2 games
Large catalogues are spread: top two games hold 9-18% of summed players at Uppercut, Paperclip, Titan, Massive, Pocket, Twist. Small ones depend on them: Donut 38%, Evoslot 37%, Sunnie 41%, Daedalus 52%, Coreffect 63%, Mirror 80%, Giga 100%. Money is more concentrated than players: Valkyrie's top two hold 75% of its turnover, Mirror's 94%.

### Narrow or spread?
Reel-slot studios **spread**: among the 10 studios with 15+ games, the top theme in the later half is 38% or less in 9 (Massive: 42% animal), e.g. Pocket 25%, Paperclip 26%, Titan 27%. Valkyrie widened from Norse-only. The narrow ones are specialists: Mirror (satirical drop games), Coreffect (sport/physics burst and swipe), Daedalus (Greek myth).

## Small studios that broke through

| Studio | Games | Total players | What made them known (first game over 50k) | Note |
|---|---|---|---|---|
| Coreffect | 9 | 510k | Burst/physics: 3D Plinko (4th game), then Angry Balls; later swipe-to-match Candy Swipe 319k | New input (player makes the move) |
| Mirror Image | 7 | 462k | **Drop the Boss**, 1st game: satire drop game, 316k | 80% of players in that game plus its sequel |
| Giga | 2 | 271k | **Sword Drop** 250k, burst (Galactic Warrior also 51k) | |
| Daedalus | 8 | 166k | **Dead Canyon**, 1st game: western horror, cascading multiplier wilds, 50,000x | Then turned to Greek myth |
| Sunnie | 7 | 173k | Treasure Diving Extreme, 1st game | 4 of 5 mature games over 50k |
| Terminal (new in May 2026, big now) | 22 | 452k | **Motherclucker**, 1st game: cartoon chicken, payline cascades, 226k | |
| Valkyrie (now top) | 28 | 698k | Norse myth; Waylanders Forge 2nd game, 98% RTP on special terms | Not copyable |

Three of the five smallest broke through with **non-reel burst/physics** games. Burst/swipe games also kept collecting players longer (all-time / first-two-months 1.7x against 1.34x for reel slots, only 10 burst games, so weak). Counter-point: a typical burst game is not above typical at launch (index 0.90), and the platform's burst hits are a few outliers. The small reel-slot breakthroughs used a strong first game, not a volume of games. None of this shows who had streamer backing or paid placement.

## What the studios say (OPINION, self-description, not tested)
- Mirror Image's COO: they start from the gameplay, not a slot mechanic, and see younger players preferring player-choice mechanics ([G3 Newswire](https://g3newswire.com/how-mirror-image-gaming-is-redefining-burst-games/)).
- Coreffect: fast physics games where the player makes the move ([Insights profile](https://stake-engine.com/api/insights/publishers/coreffect-interactive?range=all)).
- Paperclip: weekly releases, "stacked bonus mechanics", own weekly raffles (Insights profile; [site](https://paperclipgaming.com/)). Valkyrie: high RTP on purpose, personality, battle pass and streams. Donut: weekly community challenges. These three show promotion beside the games.
- Bottle Cap Gaming (not in this study): 3 stars decides visibility; make features visible within a short session; art coherence drove the rating ([blog](https://bottlecapgaming.com/blog/stake-engine-approval-2026/)).
- Inkration (Valkyrie's art partner) credits a world players return to; press-release quote only ([article](https://inkration.com/waylanders-forge-hits-1-on-stake-engine-with-3-25b-in-turnover-and-616m-bets/)).
- Twist and Massive now also sell outside Stake through Juice ([G3 Newswire](https://g3newswire.com/company-behind-stakes-exclusive-games-launches-as-juice/)), which may explain Massive having no release since 8 Oct.

I found no interview, dev blog or Reddit post from Paperclip, Titan, Twist, Valkyrie, Donut, Uppercut, Terminal, Pocket or Evoslot about lessons learned. Discord and X were not searched.

## What a small studio can take from this (inference)
1. Pick themes with a clear character or joke (meme/modern-life, myth, animal hero, horror). Avoid generic fantasy, sport and pirate.
2. Consider one of the four games as a burst or player-input game: that is where unknown studios broke through. It is high-variance.
3. Cluster or collect-style boards have the best numbers among published mechanics; check against the maths atlas before choosing.
4. Do not count on extra bet modes or a huge max win to bring players.
5. Make a sequel only after a game has proved itself, and expect it to hold, not grow.

## Not done / uncertain
- No first-30-days figure exists for past games (the API only gives calendar months and the last 30 days); used first full month and the peer index.
- Mechanics unknown for most games; no release-order mechanic history per studio.
- Cannot separate studio skill from team-rank placement, paid promotion, streamers, or 98% RTP terms.
- Small cells (5-10 games) are leads, not findings. No significance testing.

## Appendix: every game in release order

Columns: date · name · theme (hand-coded from the name) · mechanic (blank = not published) · max win · number of bet modes · first full month players · all-time players · peer index · S = sequel/series of. Mode names and prices are in the CSV.

### coreffect-interactive

- 2025-08-14 · Brick Breaker · other · burst/physics (not reels) · 12,500x · 6 modes · n/a · 11,063 · -
- 2025-08-26 · Defuse It! · scifi · burst/physics (not reels) · 1,000x · ? modes · n/a · 2,432 · -
- 2025-09-29 · Pool Bonanza · sport · burst/physics (not reels) · 2,500x · 10 modes · 13,826 · 42,716 · -
- 2025-11-05 · 3D Plinko 10000x · other · burst/physics (not reels) · 1,125x · 10 modes · 7,065 · 51,411 · 0.62
- 2026-01-01 · Angry Balls · sport · Not reels at all · 3,725x · 10 modes · 25,618 · 125,715 · 0.95
- 2026-03-24 · Cut N Crash · sport · burst/physics (not reels) · 10,000x · ? modes · 56,522 · 92,812 · 1.15
- 2026-06-16 · Golden Goal · sport · burst/physics (not reels) · 500x · ? modes · 17,338 · 43,799 · 0.6
- 2026-10-14 · Candy Swipe MatchWin™ · candy_food · Swipe to match · 49,520x · 6 modes · 188,309 · 319,855 · 6.29
- 2026-10-29 · Bouncy Skelly · pirate_sea · burst/physics (not reels) · 10,000x · 10 modes · 10,238 · 14,770 · 0.34

### daedalus

- 2026-07-24 · Dead Canyon · horror · cascade multiplier wilds · 50,000x · 8 modes · 28,474 · 84,909 · 1.5
- 2026-08-21 · Cratos · myth · - · 50,000x · 8 modes · 2,832 · 29,384 · 0.61
- 2026-09-10 · Atlas · myth · scatter pays · 50,000x · 8 modes · 13,570 · 73,930 · 2.11
- 2026-10-01 · Athena · myth · paylines · 50,000x · 6 modes · 2,502 · 17,552 · 0.47
- 2026-10-22 · Charon · myth · ways · 50,000x · 8 modes · 8,128 · 38,549 · 1.05
- 2026-11-12 · Kronos · myth · - · 50,000x · 7 modes · 4,052* · 32,926 · 3.81
- 2026-11-26 · Cerberus · myth · - · 50,000x · 7 modes · 9,454* · 16,189 · 1.2
- 2026-12-09 · Achilles · myth · - · 50,000x · 7 modes · n/a · 10,335 · -

### donut-gaming

- 2026-01-25 · Crown Quest · fantasy · - · 10,000x · ? modes · 3,731 · 11,620 · 0.08
- 2026-02-05 · Hot College · crime_urban_meme · - · 10,000x · ? modes · 1,305 · 39,220 · 0.77
- 2026-02-16 · Truck Mania · crime_urban_meme · - · 10,000x · ? modes · 866 · 17,879 · 0.27
- 2026-04-10 · Cupidon In Paris · other · - · 10,000x · ? modes · 1,782 · 15,297 · 0.27
- 2026-04-21 · Solar Girl · scifi · - · 10,000x · 6 modes · 20,463 · 50,711 · 0.54
- 2026-04-29 · Check Mate · other · - · 10,000x · 6 modes · 4,931 · 10,023 · 0.13
- 2026-05-05 · Wild Voltage · scifi · - · 10,000x · ? modes · 3,238 · 32,105 · 0.69
- 2026-05-14 · Gates of Destiny · myth · - · 20,000x · 6 modes · 16,071 · 48,531 · 0.52
- 2026-05-21 · Rack City Riches · crime_urban_meme · - · 20,000x · 6 modes · 26,381 · 76,022 · 0.93
- 2026-05-28 · Gym Rat · crime_urban_meme · scatter pays · 25,000x · ? modes · 20,801 · 42,845 · 0.58
- 2026-06-11 · Kick Off · sport · - · 25,000x · ? modes · 10,329 · 50,247 · 0.97
- 2026-06-19 · Cattle Clash · sport · - · 25,000x · 6 modes · 8,554 · 37,101 · 0.38
- 2026-06-26 · Cursed Kitchen · horror · slot - wild features · 25,000x · ? modes · 35,097 · 51,534 · 1.0
- 2026-07-10 · Don Vito · crime_urban_meme · paylines · 50,000x · ? modes · 9,874 · 44,875 · 0.53
- 2026-07-28 · Ganja Snail · animal · Numbers grow on the board squares · 50,000x · 7 modes · 146,030 · 500,057 · 3.71
- 2026-09-07 · Arch Angel · myth · Full-reel wilds with a number · 25,000x · 7 modes · 9,800 · 46,115 · 0.85
- 2026-09-23 · Day Zero Outbreak · horror · paylines · 25,000x · 5 modes · 17,107 · 50,704 · 0.65
- 2026-10-03 · Rack City Baddies · crime_urban_meme · Full-reel wilds with a number · 25,000x · 9 modes · 21,656 · 84,482 · 2.23 · S:Rack City Riches
- 2026-10-17 · Blades of Honour · fantasy · slot - other · 20,000x · 7 modes · 8,883 · 29,315 · 0.62
- 2026-10-29 · Black Out · crime_urban_meme · - · 100,000x · 7 modes · 39,619 · 51,015 · 1.32
- 2026-11-13 · Retail Rampage · crime_urban_meme · Win after win raises one number · 50,000x · 8 modes · 10,396* · 38,206 · 4.12
- 2026-11-14 · Soul Slayer · fantasy · - · 20,000x · ? modes · 4,267* · 7,465 · 0.57
- 2026-11-20 · Novarado · scifi · - · 20,000x · 7 modes · 7,319* · 19,374 · 1.83
- 2026-12-03 · Hot Tub Kuck · sport · Numbers grow on the board squares · 50,000x · 7 modes · n/a · 70,408 · -
- 2026-12-05 · Submission · horror · - · 25,000x · 7 modes · n/a · 22,789 · -
- 2026-12-07 · Dr Cheddar · other · - · 50,000x · 8 modes · n/a · 8,438 · -
- 2026-12-10 · Hakuna Banana · animal · - · 25,000x · 7 modes · n/a · 16,178 · -
- 2026-12-16 · Ganja Snail Xmas MatchWin™ · holiday · swipe-to-match · 50,000x · 10 modes · n/a · 41,693 · - · S:Ganja Snail
- 2026-12-16 · Punk City · crime_urban_meme · - · 50,000x · 7 modes · n/a · 2,423 · -
- 2026-12-21 · Jingle Ops · crime_urban_meme · - · 50,000x · 7 modes · n/a · 4,130 · -

### evoslot

- 2025-12-28 · Deadly Duels · western · - · 17,500x · 6 modes · 16,720 · 29,261 · 0.26
- 2026-02-07 · Eddies Vaults · crime_urban_meme · - · 15,000x · ? modes · 1,099 · 18,622 · 0.4
- 2026-03-19 · Multivision · other · - · 20,000x · ? modes · 1,461 · 11,659 · 0.15
- 2026-04-12 · Madame Mystery · other · - · 20,000x · ? modes · 1,294 · 14,030 · 0.28
- 2026-05-09 · Sweet Party · candy_food · - · 10,000x · ? modes · 3 · 10,996 · 0.3
- 2026-05-29 · Disco Candy · candy_food · - · 10,000x · 6 modes · 7,340 · 14,854 · 0.2
- 2026-06-11 · Coins Paradise · western · - · 50,000x · 6 modes · 1,819 · 14,792 · 0.29
- 2026-06-29 · Nuclear Bombs · scifi · scatter pays · 50,000x · 7 modes · 49,892 · 77,414 · 1.42
- 2026-07-16 · Pirate Royale · pirate_sea · - · 15,000x · 7 modes · 1,537 · 16,856 · 0.32
- 2026-08-03 · Muffin Madness · candy_food · - · 30,000x · 6 modes · 984 · 11,174 · 0.22
- 2026-08-22 · Sweet Infinite · candy_food · - · 50,000x · 6 modes · 9,198 · 21,581 · 0.29
- 2026-09-07 · Haunted Duels · horror · Full-reel wilds with a number · 100,000x · 7 modes · 52,881 · 114,573 · 2.37 · S:Deadly Duels
- 2026-09-21 · Nuclear Bombs 2 · scifi · slot - wild features · 52,000x · 7 modes · 18,332 · 33,263 · 0.63
- 2026-10-17 · Croco Dollar · crime_urban_meme · A character collects prizes · 100,000x · 7 modes · 30,546 · 48,556 · 1.02
- 2026-10-26 · PumpOween · horror · - · 67,666x · 7 modes · 5,336 · 12,386 · 0.25
- 2026-11-15 · Legend of Underworld · myth · - · 88,888x · 7 modes · 1,944* · 10,297 · 1.17
- 2026-11-26 · Plushy Power · scifi · - · 25,000x · 7 modes · 5,243* · 10,884 · 0.86
- 2026-12-03 · Rainbow Rivers · scifi · Something throws a row of wilds · 25,000x · 7 modes · n/a · 34,121 · -
- 2026-12-11 · Slime Syndicate · other · - · 25,000x · 7 modes · n/a · 7,035 · -
- 2026-12-19 · Xmas Duels · holiday · - · 30,000x · 7 modes · n/a · 4,576 · - · S:Deadly Duels

### giga

- 2025-12-11 · Galactic Warrior · scifi · - · 10,000x · 5 modes · 3,702 · 51,227 · 0.71
- 2026-03-19 · Sword Drop · other · burst/physics (not reels) · 10,000x · 5 modes · 118,286 · 250,462 · 3.35

### massive

- 2025-05-01 · Bonsai Banzai · animal · paylines · ? · ? modes · n/a · 82,524 · -
- 2025-05-01 · Broadsiders! · pirate_sea · - · ? · ? modes · n/a · 9,792 · -
- 2025-05-01 · Buffaloads · animal · cluster · ? · ? modes · n/a · 28,567 · -
- 2025-05-01 · Drac's Stacks · horror · paylines · ? · ? modes · n/a · 82,928 · -
- 2025-05-01 · Funkin Donuts · candy_food · - · ? · ? modes · n/a · 9,967 · -
- 2025-05-01 · Hot Rocks · other · - · ? · ? modes · n/a · 19,768 · -
- 2025-05-01 · Hyde and seek · horror · - · ? · ? modes · n/a · 18,005 · -
- 2025-05-01 · Jawsome · pirate_sea · cluster · ? · ? modes · n/a · 28,180 · -
- 2025-05-01 · Jokerjam · animal · - · ? · ? modes · n/a · 18,718 · -
- 2025-05-01 · License to Squirrel · animal · paylines · ? · ? modes · n/a · 25,530 · -
- 2025-05-01 · Mac and Cheese · candy_food · - · ? · ? modes · n/a · 13,453 · -
- 2025-05-01 · Roosters Revenge · animal · paylines · ? · ? modes · n/a · 50,263 · -
- 2025-05-01 · Serpentina · other · - · ? · ? modes · n/a · 11,893 · -
- 2025-05-01 · Super Mega Monsters · horror · - · ? · ? modes · n/a · 16,141 · -
- 2025-05-01 · The Ringmaster's Whopping Wins · other · - · ? · ? modes · n/a · 15,483 · -
- 2025-05-01 · Zombie Rabbit Invasion · horror · - · ? · ? modes · n/a · 22,091 · -
- 2025-05-15 · Roosters Return · animal · paylines · ? · ? modes · n/a · 74,540 · - · S:Roosters Revenge
- 2025-05-26 · Hexappeal · animal · scatter pays · ? · ? modes · n/a · 86,015 · -
- 2025-06-18 · Gold Mega Stepper · scifi · - · ? · ? modes · n/a · 13,426 · -
- 2025-07-03 · Super Wild Cat · animal · slot - wild features · ? · ? modes · n/a · 63,495 · -
- 2025-07-21 · Maximus Multiplus · candy_food · - · ? · ? modes · n/a · 35,793 · -
- 2025-08-13 · Bling King Camel · animal · - · ? · ? modes · n/a · 28,539 · -
- 2025-09-04 · Roosters 3 · animal · slot - wild features · ? · ? modes · 54,142 · 176,750 · - · S:Roosters Revenge
- 2025-09-29 · Battlesheeps · animal · - · ? · ? modes · 42,437 · 54,455 · -
- 2025-10-06 · Funkenstein · horror · scatter pays · ? · ? modes · 34,099 · 72,966 · 0.69
- 2025-11-05 · Five Little Pigs · animal · - · ? · ? modes · 37,736 · 159,346 · 2.28
- 2025-11-17 · Incredible X · candy_food · slot - wild features · ? · ? modes · 36,328 · 96,533 · 1.1
- 2025-12-03 · Twistin my melon · candy_food · - · ? · ? modes · 3,867 · 44,631 · 0.6
- 2025-12-16 · Swamp Things · animal · - · ? · ? modes · 51,815 · 99,260 · 0.85
- 2026-01-22 · Cashtopher Columbus · other · - · ? · ? modes · 26,503 · 66,017 · 0.75
- 2026-01-29 · Wild Don Donkey · animal · paylines · ? · ? modes · 60,756 · 79,875 · 1.02
- 2026-02-11 · Golden Geese · animal · - · ? · ? modes · 11,142 · 85,711 · 2.01
- 2026-02-24 · Cactus Cassidy · western · - · ? · ? modes · 79,197 · 94,591 · 2.07
- 2026-02-25 · Gold Mine Monsters · other · - · ? · ? modes · 33,276 · 72,364 · 0.87
- 2026-03-11 · Chameleon Bonaparte · animal · - · ? · ? modes · 2,855 · 48,287 · 0.85
- 2026-04-16 · Magic Stacks · other · slot - wild features · ? · ? modes · 13,478 · 79,607 · 1.78
- 2026-04-29 · Pyramid Scheme · scifi · - · ? · ? modes · 60,127 · 64,423 · 1.58
- 2026-05-13 · Ham Busters · sport · - · ? · ? modes · 3,195 · 56,853 · 1.42
- 2026-05-28 · Professor Lightning · scifi · - · ? · ? modes · 43,417 · 61,147 · 1.2
- 2026-06-10 · Thors Hammered · western · - · ? · ? modes · 3,888 · 47,353 · 1.24
- 2026-06-25 · JitteryCritters · animal · - · ? · ? modes · 15,552 · 28,766 · 0.44
- 2026-07-16 · Double Flux · scifi · paylines · ? · ? modes · 42,719 · 115,115 · 2.15
- 2026-07-30 · Rolling the bones · other · - · ? · ? modes · 68,408 · 77,092 · 1.74
- 2026-08-13 · Raising Hell · horror · - · ? · ? modes · 2,643 · 37,450 · 0.89
- 2026-09-02 · Bee Dazzled · animal · - · ? · ? modes · 7,200 · 72,276 · 2.23
- 2026-10-08 · Grannies VS Aliens · scifi · - · ? · ? modes · 1,311 · 8,573 · 0.23

### mirror-image-gaming

- 2025-06-26 · Drop The Boss · crime_urban_meme · burst/physics (not reels) · 5,148x · 3 modes · n/a · 316,363 · -
- 2025-08-01 · Pachinko Planet · pirate_sea · burst/physics (not reels) · 25x · ? modes · n/a · 20,104 · -
- 2025-08-01 · Tiki Pachinko · other · burst/physics (not reels) · 3,054x · ? modes · n/a · 2,122 · -
- 2025-10-15 · Drop the Boss: Click Cloning Factory · crime_urban_meme · burst/physics (not reels) · 1,967x · ? modes · 4,701 · 42,817 · 0.43 · S:Drop The Boss
- 2026-05-28 · Drop The Neta · crime_urban_meme · burst/physics (not reels) · 5,148x · ? modes · 30,297 · 53,355 · 0.84 · S:Drop The Boss
- 2026-06-11 · Drop the Boss 2: Maralago · crime_urban_meme · burst/physics (not reels) · 20x · ? modes · 51,442 · 157,733 · 3.42 · S:Drop The Boss
- 2026-10-30 · Drop the Neta Diwali · crime_urban_meme · burst/physics (not reels) · 5,148x · ? modes · 2,992 · 3,667 · 0.1 · S:Drop The Neta

### paperclip

- 2025-05-23 · Borrowed Time · horror · - · 5,010x · 4 modes · n/a · 12,176 · -
- 2025-05-23 · Deadspin Bonanza · pirate_sea · - · 5,010x · 3 modes · n/a · 12,793 · -
- 2025-05-23 · Scrollkeeper · fantasy · - · 5,010x · 3 modes · n/a · 12,123 · -
- 2025-06-12 · Bluebeard's Ghost · horror · - · 10,010x · 4 modes · n/a · 13,284 · -
- 2025-06-26 · Pinball Peak · other · - · 104x · 3 modes · n/a · 10,006 · -
- 2025-07-08 · Candy Pantry · candy_food · - · 5,010x · 4 modes · n/a · 44,917 · -
- 2025-07-18 · Crown Conquest · fantasy · - · 5,010x · 5 modes · n/a · 8,205 · -
- 2025-07-29 · Forged in Fire · fantasy · - · 5,010x · 4 modes · n/a · 30,596 · -
- 2025-08-05 · Balance · other · - · 5x · 6 modes · n/a · 12,436 · -
- 2025-08-11 · Penguins Can Fly · animal · - · 10,004x · 3 modes · n/a · 53,567 · -
- 2025-08-18 · Round Robin · other · - · 5,010x · 3 modes · n/a · 47,295 · -
- 2025-08-25 · Maze Quest · other · - · 5,000x · 4 modes · n/a · 24,751 · -
- 2025-08-26 · Manor Gray · horror · - · 5,010x · 5 modes · n/a · 41,676 · -
- 2025-09-08 · Minedrop · other · burst/physics (not reels) · 5,010x · 3 modes · 17,638 · 270,739 · -
- 2025-09-15 · Pigeon Mail · animal · - · 5,010x · 4 modes · 9,431 · 57,669 · -
- 2025-09-22 · Pinball Street · scifi · - · 5,055x · 3 modes · 8,447 · 24,873 · -
- 2025-09-29 · Farm and Merge · other · - · 5,010x · 3 modes · 34,547 · 50,822 · -
- 2025-10-06 · Knight Shift · fantasy · - · 10,010x · 3 modes · 23,095 · 101,718 · 1.0
- 2025-10-13 · Candy Dash · candy_food · Numbers grow on the board squares · 5,010x · 4 modes · 126,989 · 368,471 · 2.09
- 2025-10-27 · Witchy Wilds · horror · - · 10,000x · 3 modes · 72,864 · 91,852 · 1.2
- 2025-11-03 · Valoreel · other · - · 10,000x · 3 modes · 0 · 22,864 · 0.39
- 2025-11-13 · Konbini · crime_urban_meme · - · 20,000x · 5 modes · 9,803 · 57,599 · 0.73
- 2025-11-24 · Eggventure · fantasy · - · 10,000x · 4 modes · 57,102 · 86,596 · 1.0
- 2025-12-07 · Solar Eclipse · myth · - · 10,000x · 5 modes · 14,563 · 72,345 · 0.8
- 2025-12-15 · Xmas Link · holiday · - · 10,000x · 4 modes · 34,759 · 132,626 · 1.59
- 2025-12-28 · Dragonspire · myth · cluster · 10,000x · 5 modes · 211,606 · 333,145 · 3.33
- 2026-01-05 · Motor Ways · other · - · 10,000x · 4 modes · 4,169 · 64,112 · 0.9
- 2026-01-12 · Afternoon Nap · animal · - · 10,000x · 5 modes · 13,145 · 90,666 · 1.26
- 2026-01-19 · Ritual · horror · - · 10,000x · 4 modes · 35,338 · 91,566 · 1.0
- 2026-01-26 · Lazy Viking · myth · - · 10,000x · 5 modes · 44,478 · 76,164 · 0.75
- 2026-02-02 · Forged in Plasma · fantasy · - · 10,000x · 4 modes · 7,768 · 93,935 · 2.23 · S:Forged in Fire
- 2026-02-09 · Toon Pilot · animal · - · 10,000x · 4 modes · 21,659 · 108,235 · 2.25
- 2026-02-16 · Knight Fall · fantasy · - · 10,000x · 3 modes · 39,110 · 101,275 · 1.57
- 2026-02-23 · Red Robin · animal · - · 10,000x · 3 modes · 38,249 · 61,288 · 1.0
- 2026-03-02 · Off the Rails · crime_urban_meme · - · 10,000x · 4 modes · 5,245 · 65,164 · 1.2
- 2026-03-09 · Candy Dream · candy_food · - · 5,000x · 4 modes · 6,566 · 52,159 · 0.83
- 2026-03-16 · Summer Day · other · - · 10,000x · 3 modes · 5,072 · 31,648 · 0.49
- 2026-03-23 · Lazy Pirate · pirate_sea · - · 10,000x · 4 modes · 22,562 · 51,282 · 0.46 · S:Lazy Viking
- 2026-03-30 · Potions · horror · - · 10,000x · 4 modes · 70,955 · 86,572 · 1.45
- 2026-04-06 · Dungeon Run · fantasy · - · 10,000x · 3 modes · 2,053 · 24,628 · 0.5
- 2026-04-10 · Tavern Drop · fantasy · slot - wild features · 10,000x · 5 modes · 11,800 · 90,635 · 1.67
- 2026-04-13 · Link Quest · fantasy · - · 10,000x · 6 modes · 6,257 · 39,564 · 0.77
- 2026-04-20 · The Frontier · western · - · 10,000x · 6 modes · 48,757 · 101,531 · 1.63
- 2026-04-27 · Crazy Chef · candy_food · - · 20,000x · 7 modes · 82,107 · 99,295 · 2.16
- 2026-05-04 · Lazy Knight · fantasy · - · 20,000x · 6 modes · 6,529 · 70,889 · 1.71 · S:Lazy Viking
- 2026-05-11 · CTRL ALT DELETE · crime_urban_meme · - · 20,000x · 7 modes · 10,204 · 90,120 · 2.19
- 2026-05-18 · MIKO · scifi · - · 10,000x · 7 modes · 19,859 · 67,615 · 1.27
- 2026-05-25 · Puppetmaster · other · - · 20,000x · 9 modes · 32,660 · 55,796 · 0.9
- 2026-06-01 · Dragonspire Frostfall · myth · cluster · 20,000x · 6 modes · 36,726 · 181,053 · 2.86 · S:Dragonspire
- 2026-06-10 · Eggs Marks the Spot · other · - · 10,000x · 8 modes · 6,523 · 68,613 · 1.75
- 2026-06-19 · Soul Rush · horror · - · 20,000x · 8 modes · 10,081 · 56,350 · 1.37
- 2026-06-22 · Toon Biker · crime_urban_meme · - · 20,000x · 8 modes · 26,543 · 56,559 · 0.83 · S:Toon Pilot
- 2026-06-29 · Hex Bloom · other · - · 20,000x · 8 modes · 92,333 · 110,786 · 2.63
- 2026-07-06 · King of Gods · myth · - · 25,000x · 8 modes · 10,987 · 84,437 · 1.88
- 2026-07-13 · Knight Watch · fantasy · - · 25,000x · 5 modes · 10,601 · 67,050 · 1.5
- 2026-07-20 · Cybersaurus · scifi · paylines · 25,000x · 8 modes · 15,333 · 49,626 · 0.9
- 2026-07-27 · Minedrop 2 · other · Not reels at all · 50,000x · 8 modes · 122,646 · 233,521 · 3.12 · S:Minedrop
- 2026-08-03 · Lazy Thief · crime_urban_meme · - · 25,000x · 8 modes · 5,114 · 52,316 · 1.18 · S:Lazy Viking
- 2026-08-10 · Loan Shark · crime_urban_meme · cluster · 25,000x · 8 modes · 16,925 · 107,252 · 2.44
- 2026-08-17 · Smite of Vulcan · myth · - · 25,000x · 8 modes · 9,478 · 53,761 · 1.2
- 2026-08-27 · Candy Dash 2 · candy_food · Numbers grow on the board squares · 50,000x · 10 modes · 74,813 · 135,915 · 1.93 · S:Candy Dash
- 2026-08-31 · Zephyrs Blessing · myth · - · 25,000x · 8 modes · 39,396 · 45,432 · 1.02
- 2026-09-07 · Cursed King · fantasy · - · 25,000x · 8 modes · 4,086 · 57,954 · 1.89
- 2026-09-14 · Toon Sailor · pirate_sea · paylines · 25,000x · 8 modes · 10,618 · 49,922 · 1.47 · S:Toon Pilot
- 2026-09-21 · Sky Drop · other · cluster · 25,000x · 8 modes · 24,311 · 49,894 · 1.0
- 2026-09-28 · Cyber Blade · scifi · cluster · 25,000x · 8 modes · 46,120 · 52,252 · 1.59
- 2026-10-05 · Ghost Rush · fantasy · cluster · 25,000x · 8 modes · 4,550 · 69,416 · 2.24
- 2026-10-12 · Conductor of Death · horror · cluster · 25,000x · 8 modes · 8,950 · 61,423 · 1.89
- 2026-10-18 · Lazy Vampire · horror · Full-reel wilds with a number · 50,000x · 10 modes · 56,527 · 130,837 · 3.19 · S:Lazy Viking
- 2026-10-26 · Deal with the Devil · horror · A character collects prizes · 66,666x · 10 modes · 68,507 · 93,674 · 2.29
- 2026-11-02 · Midas Squares · other · One big wild grows or walks · 25,000x · 10 modes · 17,406* · 67,907 · 7.21
- 2026-11-05 · Private Jet · crime_urban_meme · Full-reel wilds with a number · 77,777x · 8 modes · 16,294* · 165,386 · 20.38
- 2026-11-09 · Kraken Slayer · horror · - · 55,555x · 10 modes · 5,464* · 50,780 · 6.18
- 2026-11-19 · Dragonspire MatchWin™ · myth · Swipe to match · 25,000x · 10 modes · 16,392* · 65,876 · 7.1 · S:Dragonspire
- 2026-11-22 · Berserk · fantasy · - · 25,000x · 10 modes · 12,743* · 26,433 · 2.16
- 2026-11-26 · Zeus Dash · myth · Numbers grow on the board squares · 100,000x · 10 modes · 40,758* · 59,572 · 5.15
- 2026-12-03 · Alice · fantasy · One big wild grows or walks · 30,000x · 10 modes · n/a · 83,303 · -
- 2026-12-10 · Xmas Xpand · holiday · One big wild grows or walks · 25,000x · 10 modes · n/a · 131,070 · -
- 2026-12-17 · Lazy Santa · holiday · - · 50,000x · 10 modes · n/a · 75,191 · - · S:Lazy Viking

### pocket-play

- 2026-03-26 · Wild Ruin · scifi · - · 10,000x · 10 modes · 53,507 · 103,850 · 1.19
- 2026-04-02 · Bank Blast · pirate_sea · - · 10,000x · ? modes · 17,078 · 144,369 · 3.35
- 2026-04-09 · Wild Goose Chase · animal · - · 10,000x · ? modes · 2,599 · 26,255 · 0.56
- 2026-04-16 · Fat Fruits · candy_food · - · 10,000x · 10 modes · 36,563 · 64,377 · 0.96
- 2026-04-25 · Royal Gates · fantasy · - · 10,000x · ? modes · 4,346 · 19,653 · 0.34
- 2026-04-30 · Coral Cove · animal · - · 10,000x · 10 modes · 16,520 · 20,659 · 0.44
- 2026-05-07 · Crown Swap · fantasy · - · 10,000x · 10 modes · 1,798 · 24,664 · 0.58
- 2026-05-14 · Three Dragons · myth · - · 10,000x · 10 modes · 4,878 · 44,255 · 1.01
- 2026-05-21 · Ghostblade · horror · - · 10,000x · 10 modes · 26,635 · 87,016 · 1.66
- 2026-05-28 · Coins of the Sea · pirate_sea · - · 10,000x · 10 modes · 12,205 · 23,385 · 0.34
- 2026-06-04 · Pirate Party · pirate_sea · - · 10,000x · 10 modes · 1,846 · 27,207 · 0.68
- 2026-06-11 · Dragon Keeper · fantasy · - · 10,000x · 10 modes · 1,811 · 22,002 · 0.54
- 2026-06-18 · Battle Sharks · pirate_sea · - · 10,000x · 10 modes · 10,063 · 63,431 · 1.57
- 2026-06-25 · Tropic Rush · animal · - · 10,000x · 10 modes · 5,083 · 16,553 · 0.3
- 2026-07-02 · Tanks a Lot · pirate_sea · - · 25,000x · 10 modes · 4,173 · 33,236 · 0.72
- 2026-07-09 · Clawmageddon · horror · - · 25,000x · 10 modes · 1,546 · 22,715 · 0.52
- 2026-07-16 · Quest for Gold · fantasy · - · 25,000x · 10 modes · 4,212 · 26,263 · 0.54
- 2026-07-23 · Campfire · other · - · 25,000x · 10 modes · 4,824 · 22,667 · 0.46
- 2026-07-30 · Mystery Dungeon · fantasy · - · 25,000x · 10 modes · 16,426 · 26,388 · 0.42
- 2026-08-06 · Eggs Squared · candy_food · - · 25,000x · 10 modes · 5,791 · 44,494 · 0.93
- 2026-08-13 · Octo Shop · candy_food · - · 25,000x · 10 modes · 1,641 · 21,008 · 0.48
- 2026-08-20 · Trojan Horse · other · - · 25,000x · 10 modes · 2,034 · 19,699 · 0.44
- 2026-08-27 · Frog Hop · animal · - · 25,000x · 10 modes · 9,970 · 21,788 · 0.32
- 2026-09-03 · Leviathan · myth · - · 25,000x · 10 modes · 2,167 · 28,107 · 0.87
- 2026-09-10 · Anubis Strike · myth · - · 25,000x · 10 modes · 979 · 14,487 · 0.44
- 2026-09-17 · Mecha Mayhem · scifi · - · 25,000x · 10 modes · 2,787 · 24,432 · 0.75
- 2026-09-24 · Arcane Orbs · fantasy · cluster · 25,000x · 10 modes · 6,982 · 22,271 · 0.56
- 2026-10-01 · Treasure Of Aset · myth · - · 25,000x · 10 modes · 742 · 14,849 · 0.47
- 2026-10-08 · Chalice Of Olympia · myth · slot - wild features · 25,000x · 10 modes · 924 · 20,561 · 0.66
- 2026-10-15 · Fiendish Friends · horror · paylines · 25,000x · 10 modes · 1,465 · 22,804 · 0.72
- 2026-10-21 · Pumpkin Panic · horror · cluster · 25,000x · 10 modes · 23,467 · 59,885 · 1.45
- 2026-10-28 · Bomb Squad · other · - · 25,000x · 10 modes · 20,383 · 27,987 · 0.68
- 2026-11-03 · Bakers Dozen · candy_food · - · 25,000x · 10 modes · 814* · 6,388 · 0.72
- 2026-11-03 · Road Work · animal · - · 25,000x · 10 modes · 1,046* · 7,656 · 0.87
- 2026-11-04 · Battle Beetle · animal · - · 25,000x · 10 modes · 669* · 19,573 · 2.43
- 2026-11-09 · Mystery Mansion · horror · - · 25,000x · 10 modes · 845* · 5,510 · 0.61
- 2026-11-10 · Viking Vault · fantasy · - · 25,000x · 10 modes · 767* · 4,244 · 0.46
- 2026-11-10 · Wild Hades · myth · - · 25,000x · 10 modes · 2,094* · 9,494 · 0.99
- 2026-11-11 · Farm Invasion · other · - · 25,000x · 10 modes · 749* · 17,235 · 2.12
- 2026-11-12 · Alchemy Engine · fantasy · - · 25,000x · 10 modes · 1,383* · 4,990 · 0.48
- 2026-11-16 · Too Many Cooks · horror · - · 25,000x · 10 modes · 1,444* · 7,832 · 0.85
- 2026-11-17 · Yeti Fling · crime_urban_meme · - · 25,000x · 10 modes · 816* · 7,922 · 0.93
- 2026-11-18 · Candy Cannon · candy_food · Something throws a row of wilds · 25,000x · 10 modes · 3,288* · 21,368 · 2.45
- 2026-11-22 · Fat Fruits 2 · candy_food · Win after win raises one number · 25,000x · 10 modes · 30,418* · 50,358 · 3.85 · S:Fat Fruits
- 2026-11-23 · Ghost Kitchen · horror · - · 25,000x · 10 modes · 1,337* · 4,682 · 0.45
- 2026-11-24 · Noodle Panda · candy_food · - · 25,000x · 10 modes · 1,752* · 4,989 · 0.45
- 2026-11-25 · Pharaoh Paws · animal · - · 25,000x · 10 modes · 4,109* · 8,042 · 0.6
- 2026-11-26 · Monster Mash · horror · - · 25,000x · 10 modes · 2,615* · 4,273 · 0.33
- 2026-11-30 · Legend of Baba Yaga · fantasy · - · 25,000x · 10 modes · 650* · 762 · 0.08
- 2026-12-01 · Eggs Cubed · candy_food · Win after win raises one number · 25,000x · 10 modes · n/a · 17,364 · - · S:Eggs Squared
- 2026-12-01 · Fish Out of Water · animal · - · 25,000x · 10 modes · n/a · 651 · -
- 2026-12-06 · Gates of Oz · fantasy · - · 25,000x · 10 modes · n/a · 456 · -
- 2026-12-07 · Stinking Rich · crime_urban_meme · - · 25,000x · 10 modes · n/a · 13,927 · -
- 2026-12-08 · Laughing Stock · crime_urban_meme · - · 25,000x · 10 modes · n/a · 321 · -
- 2026-12-09 · Cloudy Cafe · candy_food · - · 25,000x · 10 modes · n/a · 11,980 · -
- 2026-12-09 · Vulture Capital · animal · - · 25,000x · 10 modes · n/a · 8,237 · -
- 2026-12-14 · Over The Moon · animal · - · 25,000x · 10 modes · n/a · 467 · -
- 2026-12-14 · When Pigs Fly · animal · - · 25,000x · 10 modes · n/a · 6,937 · -
- 2026-12-16 · Banhammer · crime_urban_meme · - · 25,000x · 10 modes · n/a · 5,824 · -
- 2026-12-16 · Banquest · fantasy · - · 25,000x · 10 modes · n/a · 407 · -
- 2026-12-17 · Elf Made · holiday · - · 25,000x · 10 modes · n/a · 11,859 · -
- 2026-12-21 · Out of Pocket · crime_urban_meme · - · 25,000x · 10 modes · n/a · 328 · -
- 2026-12-21 · Tokyo Mart · crime_urban_meme · - · 25,000x · 10 modes · n/a · 2,425 · -
- 2026-12-23 · Joke's on You · crime_urban_meme · - · 25,000x · 10 modes · n/a · 35 · -
- 2026-12-23 · Raptor King · animal · - · 25,000x · 10 modes · n/a · 3,096 · -

### sunnie-gaming

- 2026-05-17 · Treasure Diving Extreme · fantasy · slot - other · 25,000x · ? modes · 5,249 · 57,472 · 0.21
- 2026-06-18 · Golden Boot · sport · - · 15,000x · 5 modes · 7,450 · 25,158 · 0.54
- 2026-07-31 · Sol Phoenix · myth · - · 15,000x · 8 modes · 34,807 · 61,392 · 0.88
- 2026-09-23 · Sol Reactor · scifi · slot - wild features · 25,000x · 6 modes · 38,366 · 58,472 · 1.32 · S:Sol Phoenix
- 2026-10-19 · Lab Breach · scifi · slot - other · 20,000x · 6 modes · 24,389 · 55,442 · 1.21
- 2026-11-13 · Last One Standing · scifi · - · 20,000x · 4 modes · 1,945* · 22,572 · 2.71
- 2026-12-09 · Sol Reborn · scifi · - · 25,000x · 5 modes · n/a · 15,426 · - · S:Sol Phoenix

### terminal-games

- 2026-05-15 · Motherclucker · animal · paylines+cascade · 25,000x · 6 modes · 105,556 · 226,035 · 3.86
- 2026-05-29 · Five Horsemen · horror · Full-reel wilds with a number · 25,000x · 6 modes · 80,412 · 117,487 · 2.22
- 2026-06-12 · Wage Slave · crime_urban_meme · cluster · 50,000x · 6 modes · 10,794 · 74,279 · 1.73
- 2026-06-26 · Kill Switch · horror · paylines+cascade · 50,000x · 6 modes · 39,782 · 79,932 · 1.31
- 2026-07-10 · Made Men · crime_urban_meme · paylines+cascade · 50,000x · 6 modes · 8,941 · 79,745 · 1.83
- 2026-07-24 · Monkey Business · animal · paylines+cascade · 50,000x · 6 modes · 42,413 · 96,936 · 1.57
- 2026-08-07 · Mutiny · pirate_sea · cluster · 50,000x · 6 modes · 7,892 · 91,740 · 2.2
- 2026-08-21 · Geeked · horror · paylines+cascade · 50,000x · 6 modes · 21,930 · 70,036 · 1.35
- 2026-09-04 · Wasted · crime_urban_meme · paylines+cascade · 50,000x · 6 modes · 3,434 · 56,005 · 1.8
- 2026-09-17 · Legion · crime_urban_meme · Something throws a row of wilds · 100,000x · 7 modes · 7,231 · 29,976 · 0.77
- 2026-10-01 · Moonshine · asian · slot - other · 69,420x · 7 modes · 3,783 · 34,116 · 1.02
- 2026-10-15 · Immortal · myth · scatter pays · 500,000x · 8 modes · 24,337 · 82,479 · 2.25
- 2026-10-29 · Doom Lord · fantasy · - · 50,000x · 7 modes · 20,690 · 29,609 · 0.69
- 2026-11-05 · Plague Warden · fantasy · - · 100,000x · 7 modes · 3,224* · 14,548 · 1.53
- 2026-11-12 · Bearclaw · animal · - · 40,000x · 7 modes · 6,772* · 54,302 · 6.52
- 2026-11-19 · Dragon Lord · fantasy · - · 50,000x · 7 modes · 2,800* · 8,728 · 0.83
- 2026-11-23 · Snake Bite · animal · - · 50,000x · 7 modes · 5,860* · 12,475 · 0.98
- 2026-11-26 · Rivals · crime_urban_meme · Full-reel wilds with a number · 100,000x · 7 modes · 29,304* · 48,056 · 3.7
- 2026-12-03 · The Regent · crime_urban_meme · Cheap symbols get wiped out · 50,000x · 7 modes · n/a · 32,388 · -
- 2026-12-07 · Blade King · fantasy · - · 50,000x · 7 modes · n/a · 2,900 · -
- 2026-12-10 · XXXL · crime_urban_meme · Full-reel wilds with a number · 50,000x · 7 modes · n/a · 56,798 · -
- 2026-12-17 · Tiamat · myth · - · 5,000x · 7 modes · n/a · 25,057 · -

### titan

- 2025-05-01 · Athena vs Ares · myth · - · 10,000x · ? modes · n/a · 11,874 · -
- 2025-05-01 · Dragon Fiesta · fantasy · - · 10,000x · ? modes · n/a · 7,961 · -
- 2025-05-01 · Hercules VS Hydra · myth · - · 15,000x · ? modes · n/a · 7,359 · -
- 2025-05-01 · Juice Monsters · candy_food · - · 10,000x · 4 modes · n/a · 14,238 · -
- 2025-05-01 · Maximus · myth · - · 10,000x · ? modes · n/a · 7,145 · -
- 2025-05-01 · Medusa · myth · - · 10,000x · ? modes · n/a · 8,598 · -
- 2025-05-01 · Poseidon Vs Apollo · myth · paylines · 10,000x · ? modes · n/a · 9,020 · -
- 2025-05-01 · Puffer Stacks · scifi · cluster · 10,000x · 6 modes · n/a · 22,196 · -
- 2025-05-01 · Underworld · myth · - · 10,000x · 4 modes · n/a · 18,475 · -
- 2025-05-01 · Untamed · other · - · 10,000x · ? modes · n/a · 12,886 · -
- 2025-05-01 · Walking Wilds · scifi · - · 10,000x · ? modes · n/a · 9,632 · -
- 2025-05-01 · Wild West Wins · western · paylines · 15,000x · 6 modes · n/a · 33,343 · -
- 2025-05-01 · WildOrbs · animal · - · 10,000x · 3 modes · n/a · 12,078 · -
- 2025-06-27 · Ninja Rabbit · animal · - · 20,000x · 7 modes · n/a · 37,535 · -
- 2025-07-16 · Battle Of Gods · myth · - · 15,000x · 7 modes · n/a · 32,201 · -
- 2025-08-01 · Call of Zuma · crime_urban_meme · - · 20,000x · ? modes · n/a · 8,459 · -
- 2025-08-13 · Wizard 1000 · fantasy · - · 100,000x · 7 modes · n/a · 73,082 · -
- 2025-08-27 · Gems · other · - · 20,000x · 6 modes · n/a · 30,050 · -
- 2025-09-08 · Lost Tribe · other · - · 15,000x · 7 modes · 13,998 · 26,039 · -
- 2025-09-16 · Sweet Boom · candy_food · - · 15,000x · 7 modes · 28,305 · 52,750 · -
- 2025-09-23 · Farmageddon · other · - · 20,000x · 7 modes · 62,693 · 120,992 · -
- 2025-09-30 · Massive X · candy_food · - · 25,000x · 6 modes · 78,067 · 91,290 · -
- 2025-10-07 · Slash · sport · - · 20,000x · 7 modes · 5,389 · 42,900 · 0.58
- 2025-10-14 · Plunder Bonanza · pirate_sea · - · 20,000x · ? modes · 12,358 · 69,734 · 0.98
- 2025-10-21 · Boomtown · other · - · 25,000x · ? modes · 55,958 · 120,447 · 1.29
- 2025-10-28 · Pirates of the Dawn · pirate_sea · - · 25,000x · 8 modes · 107,549 · 128,065 · 1.77
- 2025-11-04 · The Bandit · western · - · 50,000x · 6 modes · 13,484 · 72,198 · 1.04
- 2025-11-11 · Beasts of Savannah · animal · - · 20,000x · ? modes · 6,862 · 52,537 · 0.83
- 2025-11-19 · Juicy Harvest · candy_food · - · 20,000x · ? modes · 31,459 · 88,397 · 1.14
- 2025-11-25 · Akimbo Outlaw · western · - · 50,000x · 7 modes · 106,856 · 134,693 · 1.87
- 2025-12-02 · Million X · scifi · - · 1,000,000x · 6 modes · 126,556 · 391,325 · 4.28
- 2025-12-08 · Airstrike · scifi · cluster · 50,000x · 10 modes · 18,056 · 109,257 · 1.46
- 2025-12-15 · Eye of Anubis · myth · - · 20,000x · 10 modes · 24,578 · 89,359 · 1.12
- 2025-12-22 · Puffer Stacks 2 · animal · cluster · 25,000x · 10 modes · 93,518 · 147,676 · 1.47 · S:Puffer Stacks
- 2025-12-29 · Switchcraft · other · - · 25,000x · 10 modes · 77,870 · 85,821 · 1.23
- 2026-01-06 · Dust Devil · western · - · 50,000x · ? modes · 7,181 · 73,616 · 1.13
- 2026-01-13 · Zeus God of Thunder · myth · - · 25,000x · ? modes · 22,271 · 95,592 · 1.34
- 2026-01-20 · Dojo Duel · asian · slot - other · 25,000x · 10 modes · 161,428 · 280,744 · 2.72
- 2026-01-27 · Magic 1000 · fantasy · - · 25,000x · ? modes · 25,427 · 39,396 · 0.43
- 2026-02-05 · Duel of Olympus · myth · - · 50,000x · ? modes · 21,617 · 94,871 · 1.8
- 2026-02-10 · Pirate Rush · pirate_sea · - · 20,000x · ? modes · 5,654 · 46,381 · 1.09
- 2026-02-17 · Crystal Peak · other · - · 25,000x · ? modes · 11,950 · 40,584 · 0.82
- 2026-02-24 · Sea Shanty · pirate_sea · - · 25,000x · ? modes · 35,200 · 47,865 · 0.92
- 2026-03-03 · Wild Frontier · western · - · 50,000x · 10 modes · 9,874 · 118,863 · 2.31
- 2026-03-10 · Orbs of Magic · fantasy · - · 25,000x · ? modes · 23,195 · 108,536 · 1.91
- 2026-03-17 · Gambit · other · - · 20,000x · 10 modes · 59,637 · 109,543 · 1.25
- 2026-03-26 · Puffer at Dawn · animal · - · 25,000x · ? modes · 40,380 · 61,762 · 0.82 · S:Puffer Stacks
- 2026-03-30 · Airstrike 2 · scifi · - · 50,000x · 10 modes · 94,190 · 125,069 · 1.92 · S:Airstrike
- 2026-04-07 · Lucky Mans Chamber · other · - · 20,000x · ? modes · 19,408 · 97,769 · 2.23
- 2026-04-15 · Fireball · other · - · 25,000x · ? modes · 35,556 · 65,883 · 1.0
- 2026-04-21 · Dream Princess · fantasy · - · 20,000x · ? modes · 27,123 · 69,753 · 1.32
- 2026-04-29 · Trickster · other · - · 25,000x · 10 modes · 52,048 · 56,561 · 1.37
- 2026-05-05 · Wizard 2000 · fantasy · slot - wild features · 200,000x · 10 modes · 38,158 · 170,489 · 3.44 · S:Wizard 1000
- 2026-05-14 · Bone and Bullets · western · - · 50,000x · ? modes · 7,330 · 49,648 · 1.17
- 2026-05-18 · Chicken Delivery · animal · - · 25,000x · ? modes · 15,042 · 49,693 · 0.97
- 2026-05-28 · Puffer Stacks 3 · animal · cluster · 50,000x · 10 modes · 58,012 · 76,899 · 1.6 · S:Puffer Stacks
- 2026-06-04 · De Frog · animal · - · 25,000x · ? modes · 2,310 · 26,816 · 0.7
- 2026-06-12 · Coin Berserk · other · - · 50,000x · ? modes · 2,761 · 26,021 · 0.67
- 2026-06-18 · Canyon Gold Bonanza · western · - · 20,000x · ? modes · 12,014 · 63,334 · 1.58
- 2026-06-24 · Buckshot Benny · western · - · 25,000x · ? modes · 20,069 · 45,964 · 0.84
- 2026-07-01 · Monkey Bay · animal · - · 25,000x · ? modes · 3,222 · 50,664 · 1.23
- 2026-07-06 · Airstrike 3 · scifi · - · 50,000x · 10 modes · 8,614 · 46,918 · 1.0 · S:Airstrike
- 2026-07-13 · Magic Wand · fantasy · - · 15,000x · ? modes · 3,768 · 37,211 · 0.76
- 2026-07-21 · Dojo Duel 2 · asian · slot - other · 50,000x · 10 modes · 44,628 · 94,571 · 1.53 · S:Dojo Duel
- 2026-07-29 · Ninja Rabbit 2 · animal · paylines · 50,000x · ? modes · 43,460 · 59,611 · 1.1 · S:Ninja Rabbit
- 2026-08-04 · Colin Flint · western · - · 25,000x · ? modes · 1,718 · 40,443 · 1.0
- 2026-08-13 · Captain Croc · animal · slot - wild features · 25,000x · ? modes · 3,640 · 45,368 · 1.1
- 2026-08-18 · Wheel of Anubis · myth · - · 50,000x · ? modes · 8,268 · 53,396 · 1.2
- 2026-08-25 · Hog Gone Wild · animal · - · 50,000x · ? modes · 21,865 · 45,803 · 0.69
- 2026-09-01 · Taste of Vengeance · horror · - · 25,000x · ? modes · 2,821 · 33,817 · 1.06
- 2026-09-08 · Ranging Guild · fantasy · - · 25,000x · 10 modes · 1,107 · 28,943 · 0.98
- 2026-09-15 · Haunted Carnival · horror · - · 25,000x · 10 modes · 3,144 · 38,335 · 1.26
- 2026-09-22 · Loaded Six · western · slot - wild features · 50,000x · 10 modes · 5,767 · 22,238 · 0.61
- 2026-09-29 · Lily Leap · animal · paylines · 20,000x · 10 modes · 20,020 · 21,972 · 0.69
- 2026-10-05 · Gemstone Golem · other · cluster · 25,000x · 10 modes · 2,018 · 38,591 · 1.25
- 2026-10-15 · Wheel of Thunder · myth · paylines · 50,000x · 10 modes · 15,659 · 57,929 · 1.6 · S:Wheel of Anubis
- 2026-10-20 · Olympus Vacation · myth · slot - wild features · 25,000x · 10 modes · 6,844 · 38,676 · 1.14
- 2026-10-28 · Fat Gamba · crime_urban_meme · - · 66,666x · 10 modes · 65,846 · 76,699 · 2.2
- 2026-11-05 · Dr Rip · crime_urban_meme · - · 50,000x · 10 modes · 2,033* · 41,786 · 5.18
- 2026-11-10 · Ares No Mercy · myth · - · 44,444x · 10 modes · 4,261* · 51,718 · 6.34
- 2026-11-17 · Chonk · animal · Numbers grow on the board squares · 50,000x · 10 modes · 8,941* · 44,258 · 4.96
- 2026-11-25 · Sugar Nana · candy_food · Numbers grow on the board squares · 50,000x · 10 modes · 49,031* · 68,855 · 6.2
- 2026-12-02 · Underworld 2 · myth · Win after win raises one number · 66,666x · 10 modes · n/a · 42,614 · - · S:Underworld
- 2026-12-09 · Loki Ways · myth · - · 100,000x · 10 modes · n/a · 37,930 · -
- 2026-12-16 · Devil's Diary · crime_urban_meme · - · 66,666x · 10 modes · n/a · 30,148 · -
- 2026-12-23 · Chained · fantasy · - · 25,000x · 8 modes · n/a · 753 · -

### twist

- 2025-05-01 · Biker Bucks · crime_urban_meme · - · 10,000x · 4 modes · n/a · 13,583 · -
- 2025-05-01 · Bluebeard's Treasure · pirate_sea · - · 10,000x · 4 modes · n/a · 8,675 · -
- 2025-05-01 · Brains for Breakfast · horror · - · 10,000x · 5 modes · n/a · 11,963 · -
- 2025-05-01 · Carp Diem · other · - · 5,000x · 6 modes · n/a · 9,387 · -
- 2025-05-01 · Clash of Fangs · horror · - · 5,000x · 6 modes · n/a · 10,042 · -
- 2025-05-01 · Festive Frost · holiday · - · 5,000x · 5 modes · n/a · 15,025 · -
- 2025-05-01 · Immortal Lightning · myth · - · 5,000x · 5 modes · n/a · 14,582 · -
- 2025-05-01 · Jade Fate · asian · - · 8,888x · 7 modes · n/a · 9,068 · -
- 2025-05-01 · Jeff's Gems · other · - · 10,000x · 5 modes · n/a · 12,432 · -
- 2025-05-01 · Lab of Lunacy · horror · - · 5,000x · 7 modes · n/a · 14,876 · -
- 2025-05-01 · Mining Mayhem · candy_food · - · 5,000x · 5 modes · n/a · 9,481 · -
- 2025-05-01 · Payback Posse · western · - · 10,000x · 4 modes · n/a · 6,413 · -
- 2025-05-01 · Pixel Cafe · candy_food · - · 10,000x · 5 modes · n/a · 23,709 · -
- 2025-05-01 · Pixel Farm · other · - · 5,000x · 5 modes · n/a · 28,996 · - · S:Pixel Cafe
- 2025-05-01 · Realm of Rats · animal · - · 10,000x · 4 modes · n/a · 21,645 · -
- 2025-05-01 · Samurai Dogs · animal · - · 5,000x · 6 modes · n/a · 18,369 · -
- 2025-05-01 · Samurai Dogs Unleashed · animal · - · 10,000x · 5 modes · n/a · 9,613 · - · S:Samurai Dogs
- 2025-05-01 · Skyship Raiders · pirate_sea · - · 5,000x · 5 modes · n/a · 10,186 · -
- 2025-05-01 · Spin Reaper · horror · - · 5,000x · 5 modes · n/a · 10,548 · -
- 2025-05-01 · Wallaby Wilds · animal · paylines · 5,000x · ? modes · n/a · 10,878 · -
- 2025-05-01 · Wild Savannah · animal · - · 5,000x · ? modes · n/a · 5,507 · -
- 2025-05-07 · Cult of Cash · horror · - · 10,000x · 3 modes · n/a · 18,329 · -
- 2025-06-12 · Krakens Curse · horror · - · 10,000x · 3 modes · n/a · 25,770 · -
- 2025-07-03 · Win.exe · crime_urban_meme · - · 10,000x · 3 modes · n/a · 40,264 · -
- 2025-08-07 · Pixel Castle · fantasy · - · 10,000x · 3 modes · n/a · 31,559 · - · S:Pixel Cafe
- 2025-09-18 · Reel Racing · sport · - · 10,000x · 2 modes · 20,331 · 50,714 · -
- 2025-10-09 · Golden Boy · sport · - · 10,000x · 10 modes · 23,272 · 120,277 · 1.5
- 2025-11-11 · Realm Of Rats 2 · animal · - · 10,000x · 3 modes · 33,243 · 106,341 · 1.28 · S:Realm of Rats
- 2025-12-16 · Hen's Night · crime_urban_meme · - · 10,000x · 3 modes · 36,573 · 93,058 · 0.82
- 2025-12-28 · Bank Basher · crime_urban_meme · A character collects prizes · 10,000x · 4 modes · 131,045 · 230,130 · 2.06
- 2026-01-27 · Wicked Brew · fantasy · - · 10,000x · ? modes · 64,476 · 85,138 · 1.09
- 2026-02-17 · Lion Stacks · animal · - · 10,000x · 6 modes · 29,727 · 76,223 · 1.29
- 2026-02-24 · LepreCash · other · - · 10,000x · 3 modes · 72,364 · 98,079 · 1.89
- 2026-03-23 · Cult of Cash WINSAFE · crime_urban_meme · - · 10,000x · 6 modes · 55,347 · 77,493 · 1.13 · S:Cult of Cash
- 2026-04-07 · Lab Leak · crime_urban_meme · - · 10,000x · 5 modes · 9,746 · 91,909 · 2.09
- 2026-04-14 · Boom · scifi · Cheap symbols get wiped out · 10,000x · 5 modes · 59,167 · 166,820 · 2.74
- 2026-05-06 · Gates of Athena · myth · - · 10,000x · 4 modes · 4,980 · 86,104 · 2.15
- 2026-05-28 · Elemental Ways · fantasy · collect / hold-and-win · 15,000x · 10 modes · 24,696 · 47,582 · 0.68
- 2026-06-05 · Fish · animal · A character collects prizes · 20,000x · 9 modes · 93,826 · 299,393 · 4.54
- 2026-06-25 · Chill Bill · crime_urban_meme · cluster · 10,000x · 5 modes · 55,707 · 81,831 · 1.59
- 2026-07-16 · Pixel Cafe Tokyo · candy_food · - · 10,000x · 6 modes · 6,073 · 51,615 · 1.19 · S:Pixel Cafe
- 2026-07-31 · Mystery Wheel · other · slot - wild features · 10,000x · 6 modes · 123,817 · 145,558 · 3.15
- 2026-08-10 · Samurai Dogs 2 · animal · paylines · 10,000x · 10 modes · 2,378 · 40,215 · 0.96 · S:Samurai Dogs
- 2026-08-26 · Welcome To Miami · crime_urban_meme · paylines · 20,000x · 6 modes · 37,329 · 76,509 · 1.06
- 2026-09-10 · Star Wardens · scifi · - · 15,000x · 7 modes · 7,343 · 41,806 · 1.22
- 2026-09-22 · Tongue Game · crime_urban_meme · A character collects prizes · 20,000x · 10 modes · 126,356 · 181,324 · 4.35
- 2026-09-30 · Spin Reaper WINSAFE · horror · paylines · 10,000x · 5 modes · 44,324 · 47,345 · 1.53 · S:Spin Reaper
- 2026-10-14 · Bank Basher 2 Vegas · crime_urban_meme · A character collects prizes · 20,000x · 6 modes · 20,365 · 62,471 · 1.56 · S:Bank Basher
- 2026-10-28 · Clock · other · - · 20,000x · 4 modes · 29,365 · 40,792 · 0.98
- 2026-11-19 · chop · animal · A character collects prizes · 10,000x · 10 modes · 18,195* · 49,457 · 4.68
- 2026-11-25 · Super Aces · crime_urban_meme · Win after win raises one number · 10,000x · 4 modes · 18,478* · 25,162 · 2.34
- 2026-12-02 · Apocalypse · horror · One big wild grows or walks · 20,000x · 7 modes · n/a · 43,554 · -
- 2026-12-09 · Goat God · myth · Win after win raises one number · 10,000x · 4 modes · n/a · 55,497 · -
- 2026-12-21 · Pixel Cafe Mumbai · candy_food · - · 15,000x · 5 modes · n/a · 1,109 · - · S:Pixel Cafe

### uppercut

- 2025-10-19 · Wings of Death · other · - · 10,000x · 4 modes · 31,170 · 95,760 · 0.76
- 2025-10-27 · Rise of Asgard · myth · - · 10,000x · 5 modes · 60,695 · 82,490 · 1.0
- 2025-11-10 · Gladiator 1000 · myth · - · 10,000x · 4 modes · 18,001 · 84,793 · 1.04
- 2025-11-17 · Snow Temple · fantasy · - · 10,000x · 5 modes · 18,573 · 56,413 · 0.61
- 2025-11-24 · Apex Protocol · scifi · - · 10,000x · 4 modes · 17,975 · 32,893 · 0.31
- 2025-12-01 · Wizard Shop · fantasy · - · 10,000x · 5 modes · 12,286 · 89,058 · 1.1
- 2025-12-08 · Pirate Doubles · pirate_sea · - · 10,000x · 5 modes · 5,498 · 44,641 · 0.53
- 2025-12-15 · Samurai 1000 · scifi · - · 10,000x · 5 modes · 10,840 · 59,572 · 0.73 · S:Gladiator 1000
- 2025-12-21 · Mystery Circus · other · - · 10,000x · 5 modes · 63,461 · 116,051 · 1.0
- 2025-12-31 · Kings Tribute · fantasy · - · 10,000x · 5 modes · 53,374 · 71,718 · 0.84
- 2026-01-05 · Olympus Doubles · myth · - · 10,000x · 5 modes · 15,416 · 91,762 · 1.25 · S:Pirate Doubles
- 2026-01-12 · Vulcans Wrath · myth · - · 10,000x · 5 modes · 14,375 · 63,867 · 0.83
- 2026-01-20 · Mines Rush · crime_urban_meme · burst/physics (not reels) · 10,000x · 5 modes · 70,259 · 123,413 · 1.18
- 2026-01-26 · Lost Forest · fantasy · - · 10,000x · 4 modes · 11,584 · 22,823 · 0.2
- 2026-02-03 · Phoenix 1000 · myth · paylines · 10,000x · 5 modes · 41,205 · 169,695 · 3.1 · S:Gladiator 1000
- 2026-02-10 · Crossfire · western · - · 10,000x · 5 modes · 5,101 · 38,613 · 0.84
- 2026-02-17 · Experiment X · scifi · - · 10,000x · 4 modes · 23,565 · 54,159 · 0.78
- 2026-02-24 · Dungeon Doubles · fantasy · - · 10,000x · 5 modes · 30,302 · 46,136 · 0.79 · S:Pirate Doubles
- 2026-03-03 · Ice Kingdom · myth · - · 10,000x · 5 modes · 4,417 · 66,316 · 1.2
- 2026-03-10 · Zeus 1000 · myth · - · 10,000x · 5 modes · 17,027 · 67,516 · 0.87 · S:Gladiator 1000
- 2026-03-17 · Mystery Carnival · other · - · 10,000x · 5 modes · 2,377 · 25,668 · 0.4
- 2026-03-24 · Rooster Doubles · myth · - · 10,000x · 5 modes · 15,157 · 39,079 · 0.47 · S:Pirate Doubles
- 2026-03-31 · Big Splash · pirate_sea · - · 10,000x · 5 modes · 32,832 · 40,019 · 0.67
- 2026-04-07 · Rise of Valhalla · myth · - · 10,000x · 2 modes · 11,369 · 41,769 · 0.79
- 2026-04-14 · Dragon 1000 · fantasy · - · 10,000x · 5 modes · 7,035 · 54,805 · 1.18 · S:Gladiator 1000
- 2026-04-21 · Big Boom · other · - · 10,000x · 5 modes · 6,187 · 33,059 · 0.59
- 2026-04-28 · Last Legend · fantasy · - · 10,000x · ? modes · 21,127 · 27,503 · 0.56
- 2026-05-05 · Sweet Build · candy_food · - · 10,000x · ? modes · 2,114 · 34,975 · 0.88
- 2026-05-12 · Grand Pharaoh · myth · - · 10,000x · ? modes · 3,858 · 34,649 · 0.81
- 2026-05-19 · Ancient Mystery · other · - · 10,000x · 5 modes · 13,016 · 50,097 · 1.0
- 2026-05-26 · Dragon Doubles · fantasy · - · 10,000x · ? modes · 25,252 · 52,919 · 0.7 · S:Pirate Doubles
- 2026-06-02 · Midas 1000 · myth · - · 10,000x · 6 modes · 2,300 · 43,324 · 1.14 · S:Gladiator 1000
- 2026-06-09 · Sniper · other · - · 10,000x · 6 modes · 3,670 · 35,085 · 0.86
- 2026-06-16 · Relic Doubles · fantasy · - · 10,000x · 6 modes · 3,212 · 23,339 · 0.57 · S:Pirate Doubles
- 2026-06-23 · Death Doubles · horror · - · 10,000x · 6 modes · 13,508 · 31,054 · 0.47 · S:Pirate Doubles
- 2026-06-30 · Rogues Wake · fantasy · - · 10,000x · 6 modes · 44,291 · 52,897 · 1.26
- 2026-07-07 · Forge 1000 · fantasy · - · 10,000x · 6 modes · 1,681 · 31,083 · 0.73 · S:Gladiator 1000
- 2026-07-14 · Mission X · scifi · - · 10,000x · 6 modes · 1,749 · 22,417 · 0.52
- 2026-07-21 · Wand Strikes · fantasy · - · 10,000x · 6 modes · 6,096 · 26,529 · 0.54
- 2026-07-28 · Tavern Doubles · fantasy · - · 10,000x · 6 modes · 17,254 · 24,318 · 0.44 · S:Pirate Doubles
- 2026-08-04 · Pharaoh 1000 · myth · - · 10,000x · 6 modes · 2,197 · 25,550 · 0.56 · S:Gladiator 1000
- 2026-08-11 · Fallen King · myth · - · 10,000x · 6 modes · 1,075 · 20,947 · 0.5
- 2026-08-18 · The Golem · fantasy · - · 10,000x · 6 modes · 3,876 · 22,610 · 0.46
- 2026-08-25 · Wizard Doubles · fantasy · - · 25,000x · 8 modes · 14,389 · 33,217 · 0.47 · S:Pirate Doubles
- 2026-09-01 · Arena Brawl · sport · - · 25,000x · 7 modes · 438 · 13,918 · 0.46
- 2026-09-08 · Cowboy 1000 · western · - · 25,000x · 7 modes · 2,284 · 31,566 · 1.0 · S:Gladiator 1000
- 2026-09-15 · Combo Master · crime_urban_meme · - · 25,000x · 7 modes · 1,922 · 21,838 · 0.69
- 2026-09-22 · Harvest Doubles · horror · scatter pays · 25,000x · 7 modes · 8,722 · 24,644 · 0.59 · S:Pirate Doubles
- 2026-09-29 · Lost At Sea · pirate_sea · paylines · 25,000x · 8 modes · 22,716 · 26,518 · 0.78
- 2026-10-06 · Wings Of Death 2 · animal · paylines · 25,000x · 8 modes · 1,909 · 42,973 · 1.39 · S:Wings of Death
- 2026-10-12 · Dragons Keep · fantasy · cluster · 25,000x · 8 modes · 1,387 · 24,962 · 0.8
- 2026-10-20 · Gaze of Medusa · myth · - · 30,000x · 8 modes · 1,933 · 10,813 · 0.27
- 2026-10-20 · Vampire 1000 · horror · paylines · 25,000x · 8 modes · 8,045 · 39,540 · 1.13 · S:Gladiator 1000
- 2026-10-25 · Divine Wall · fantasy · - · 25,000x · ? modes · 1,184 · 2,537 · 0.04
- 2026-10-25 · Wild Serpent · other · - · 50,000x · ? modes · 1,601 · 3,549 · 0.07
- 2026-10-26 · Gems Rush · other · - · 25,000x · 8 modes · 12,811 · 22,110 · 0.43
- 2026-10-27 · Kung Fu Cluck · animal · - · 25,000x · 8 modes · 4,694 · 11,867 · 0.23
- 2026-10-28 · Cursed Temple · fantasy · - · 25,000x · 8 modes · 11,279 · 17,546 · 0.38
- 2026-11-02 · Mage Mob · fantasy · - · 50,000x · 8 modes · 815* · 7,959 · 0.93
- 2026-11-03 · Anubis Doubles · myth · - · 25,000x · 8 modes · 1,042* · 37,715 · 4.71 · S:Pirate Doubles
- 2026-11-03 · Jungle Jail · fantasy · - · 25,000x · 8 modes · 1,089* · 8,328 · 0.94
- 2026-11-04 · Demon Blade · fantasy · - · 50,000x · 8 modes · 974* · 16,234 · 1.97
- 2026-11-04 · Goblin Gold · fantasy · - · 25,000x · 8 modes · 830* · 6,302 · 0.71
- 2026-11-05 · Ancient Curse · fantasy · - · 25,000x · 8 modes · 969* · 7,533 · 0.85
- 2026-11-09 · Cosmic Death · horror · - · 42,000x · 8 modes · 208* · 802 · 0.08
- 2026-11-09 · Farm Around · animal · - · 25,000x · 8 modes · 1,135* · 7,394 · 0.82
- 2026-11-09 · North Divine · fantasy · - · 25,000x · 8 modes · 104* · 516 · 0.06
- 2026-11-10 · Deep Dark Depths · horror · - · 25,000x · 8 modes · 2,226* · 9,687 · 1.01
- 2026-11-10 · Mystery Dojo · asian · - · 25,000x · 8 modes · 2,088* · 22,542 · 2.69
- 2026-11-10 · Starfall · other · - · 25,000x · 8 modes · 1,872* · 8,414 · 0.88
- 2026-11-11 · Rise of Midgard · myth · - · 50,000x · 8 modes · 2,006* · 26,368 · 3.2
- 2026-11-11 · Savage Sailors · pirate_sea · - · 25,000x · 8 modes · 1,409* · 7,045 · 0.75
- 2026-11-12 · Jade Guard · fantasy · - · 25,000x · 8 modes · 838* · 6,221 · 0.71
- 2026-11-16 · Taco Tornado · candy_food · - · 25,000x · 8 modes · 1,796* · 9,385 · 1.0
- 2026-11-17 · Fangs of Death · horror · - · 25,000x · 9 modes · 1,584* · 12,780 · 1.49
- 2026-11-17 · Ship Shape · pirate_sea · - · 25,000x · 8 modes · 1,332* · 7,511 · 0.81
- 2026-11-17 · Soul Banquet · horror · - · 25,000x · 8 modes · 214* · 834 · 0.08
- 2026-11-17 · Trash Or Treasure · crime_urban_meme · - · 40,000x · 8 modes · 138* · 501 · 0.05
- 2026-11-18 · DJ Wilds · crime_urban_meme · - · 25,000x · 8 modes · 1,648* · 6,582 · 0.66
- 2026-11-19 · King Coin · crime_urban_meme · - · 25,000x · 8 modes · 2,150* · 9,214 · 0.95
- 2026-11-19 · Phoenix 2000 · myth · Full-reel wilds with a number · 200,000x · 8 modes · 34,879* · 76,095 · 6.75 · S:Phoenix 1000
- 2026-11-22 · Bard Luck · other · - · 25,000x · 9 modes · 1,650* · 5,948 · 0.59
- 2026-11-23 · Juicy 1000 · candy_food · - · 25,000x · 8 modes · 11,423* · 22,708 · 1.71 · S:Gladiator 1000
- 2026-11-24 · Card Shark · other · - · 25,000x · 8 modes · 2,233* · 7,166 · 0.68
- 2026-11-25 · Mayan Gate · myth · - · 50,000x · 8 modes · 20,420* · 27,877 · 2.58
- 2026-11-26 · Mole in One · sport · - · 25,000x · 8 modes · 2,213* · 4,369 · 0.32
- 2026-11-27 · Underdog · crime_urban_meme · - · 25,000x · 8 modes · 3,697* · 6,963 · 0.47
- 2026-11-30 · Target Practice · sport · - · 25,000x · 8 modes · 1,591* · 2,114 · 0.2
- 2026-12-02 · Don Cheddar · crime_urban_meme · - · 25,000x · 9 modes · n/a · 2,559 · -
- 2026-12-02 · Sloth Machine · fantasy · - · 25,000x · 8 modes · n/a · 1,842 · -
- 2026-12-03 · Mystery Dragon · fantasy · - · 25,000x · 9 modes · n/a · 25,223 · -
- 2026-12-07 · Escort Mission · other · - · 25,000x · 9 modes · n/a · 884 · -
- 2026-12-07 · Loot Library · fantasy · - · 25,000x · 9 modes · n/a · 1,839 · -
- 2026-12-07 · Sheepish · fantasy · - · 25,000x · ? modes · n/a · 874 · -
- 2026-12-08 · Goblin Goons · fantasy · - · 25,000x · 9 modes · n/a · 1,493 · -
- 2026-12-08 · Rust Knight · fantasy · - · 25,000x · 9 modes · n/a · 6,375 · -
- 2026-12-10 · King's Tribute 2 · fantasy · - · 25,000x · 9 modes · n/a · 26,810 · - · S:Kings Tribute
- 2026-12-13 · Music Mayhem · other · - · 25,000x · 9 modes · n/a · 1,387 · -
- 2026-12-13 · Revenge of the Sword · fantasy · - · 25,000x · ? modes · n/a · 2,114 · -
- 2026-12-15 · Mad Cow · animal · - · 25,000x · 9 modes · n/a · 2,133 · -
- 2026-12-15 · Rudolph's Revenge · holiday · - · 25,000x · 9 modes · n/a · 12,669 · -
- 2026-12-17 · Xmas Doubles · holiday · - · 25,000x · 9 modes · n/a · 20,853 · - · S:Pirate Doubles
- 2026-12-20 · Cooldown · crime_urban_meme · - · 10,000x · ? modes · n/a · 1,063 · -
- 2026-12-20 · Immortal Empire · fantasy · - · 25,000x · 9 modes · n/a · 1,513 · -
- 2026-12-22 · Claws of Death · horror · - · 25,000x · 9 modes · n/a · 3,043 · -
- 2026-12-22 · Power Of Poseidon · myth · - · 25,000x · 9 modes · n/a · 1,275 · -
- 2026-12-23 · Last Straw · crime_urban_meme · - · 25,000x · 9 modes · n/a · 1 · -
- 2026-12-23 · Mistress Fate · other · - · 25,000x · 8 modes · n/a · 1 · -
- 2026-12-23 · Puppet Parade · other · - · 25,000x · ? modes · n/a · 35 · -
- 2026-12-23 · Trapdoor · horror · - · 25,000x · ? modes · n/a · 1 · -
- 2026-12-23 · Wool Street · crime_urban_meme · - · 25,000x · ? modes · n/a · 220 · -

### valkyrie

- 2025-11-27 · Lokis Vault · myth · paylines · 15,000x · 5 modes · 32,716 · 80,947 · 0.57
- 2026-02-26 · Waylanders Forge · myth · ways · 80,085x · 7 modes · 33,321 · 358,705 · 0.87
- 2026-03-14 · Wings Of Valhalla · myth · - · 5,000x · ? modes · 6,147 · 33,071 · 0.37
- 2026-04-12 · Castle of Ymir · myth · - · 10,000x · ? modes · 11,735 · 67,195 · 1.39
- 2026-05-01 · Tome Of Hades · myth · cluster · 33,333x · 2 modes · 11,969 · 112,385 · 2.22
- 2026-05-18 · Angel of Asgard · myth · slot - wild features · 75,000x · 8 modes · 27,833 · 88,074 · 1.24
- 2026-05-30 · Hels Domain · myth · ways · 20,000x · 4 modes · 67,295 · 92,789 · 1.86
- 2026-06-06 · Four Leaf Fortune · fantasy · - · 10,000x · 2 modes · 7,491 · 59,099 · 1.16
- 2026-06-14 · Red Strike · myth · paylines · 50,000x · 6 modes · 33,367 · 90,932 · 0.97
- 2026-06-17 · Waylanders Cup · myth · Numbers grow on the board squares · 100,000x · 7 modes · 35,669 · 83,000 · 1.19 · S:Waylanders Forge
- 2026-07-03 · Midas Multiplier · myth · Win after win raises one number · 25,000x · 8 modes · 10,251 · 121,188 · 2.19
- 2026-07-10 · Captain Death · pirate_sea · Win after win raises one number · 100,000x · 6 modes · 38,319 · 102,732 · 1.63
- 2026-07-19 · Journeys End TitanWays · myth · ways · 25,000x · 5 modes · 12,530 · 61,575 · 0.97
- 2026-07-28 · Tiki Wiki Wild · horror · - · 2,000x · 2 modes · 22,422 · 38,478 · 0.57
- 2026-08-02 · Snake Temple · gems_nature · - · 20,000x · 3 modes · 5,492 · 62,961 · 1.27
- 2026-08-15 · Odins Vault · myth · A character collects prizes · 500,000x · 7 modes · 130,264 · 271,512 · 3.36
- 2026-08-26 · High Elf · fantasy · paylines · 42,000x · ? modes · 39,313 · 67,488 · 1.02
- 2026-08-30 · Retro Gangster · crime_urban_meme · Full-reel wilds with a number · 25,000x · 7 modes · 110,455 · 141,754 · 2.85
- 2026-09-15 · Tome of Hercules · myth · cluster · 4,000x · 2 modes · 15,330 · 69,524 · 1.93 · S:Tome Of Hades
- 2026-09-30 · Ravens Revenge · horror · slot - wild features · 25,000x · 5 modes · 41,953 · 76,181 · 1.44
- 2026-10-12 · The Last Harvest · horror · cluster · 20,000x · 5 modes · 3,784 · 34,157 · 1.06
- 2026-10-19 · Altar of Souls · horror · slot - other · 10,000x · 3 modes · 12,993 · 37,333 · 0.75
- 2026-10-28 · Night of Nyx · horror · - · 24,000x · 3 modes · 21,927 · 33,266 · 0.73
- 2026-11-06 · Book of Death · horror · - · 10,000x · 3 modes · 9,596* · 41,117 · 4.4
- 2026-11-13 · Fenrir Unchained · myth · - · 10,000x · 3 modes · 11,262* · 46,856 · 5.23
- 2026-11-26 · Hooked · gems_nature · - · 60,000x · 6 modes · 25,470* · 41,214 · 3.22
- 2026-12-08 · Snippet · fantasy · - · 25,000x · 10 modes · n/a · 20,425 · -
- 2026-12-15 · Santa Paws · holiday · - · 50,000x · 8 modes · n/a · 26,818 · -