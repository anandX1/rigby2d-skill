# Critic 1: do the numbers hold?

25 December 2026, 04:22. Independent check. All counts are mine, made from the raw Insights pages on disk (13,785 live games, data to 23-24 December), with my own scripts in `critics/scripts/c*.py`. One row per claim: [claims-checked.csv](claims-checked.csv).

**Words.** "Players" = all-time unique players unless I say otherwise. "Untied" = no CONFIRMED or LIKELY tie in the audit, and not one of the seven studios in the unexplained shared push. "Earlier hit" = the studio already had a released game that today has 10,000+ players.

## Short answer
1. **Hard Hat Havoc is not clean and must not be first in the work order.** It had 31 players on 30 November, 5,875 on 1 December, and 11 a day in the last week. Someone or something sent those players.
2. **The real odds are about ten times worse than the audit's "3%".** For an untied studio with no earlier hit, 22 of 100 recent games pass 1,000 players, about 1 passes 5,000, and 0.3 pass 10,000. If its earlier games never reached 1,000 in a month: 9, 0.2 and 0. Counted by steady players, 1 game in 100 still has 50 a day in weeks three and four.
3. **The "clean 15" are not 15 clean lessons.** They are 15 large positive misses picked from 9,670 games. 756 games beat "normal" by 4x or more.
4. **The non-slot lead is out of date.** It was true until May 2026. Since June, none of 93 such games by studios like ours passed 10,000.
5. **Most rows in 9-failure-rates.csv mark serious studios, not better designs.** "More modes" and "higher prices" vanish inside the same studio. Very low swing and sport themes stay bad.
6. **Numbered wilds hold up** as a link to small hits (x2.3 with my own tags), also when one-day jumps are ignored. **Horror and hell names hold up** for first clicks, not for lasting players. **Flirty does not** for a clothed comedy: the good numbers belong to crude titles.

## 1. The honest odds
Of 100 games by untied studios with no earlier hit, released 1 October to 23 November 2026 (so at least 31 days old). 3,829 games, 1,433 studios. Ranges redraw whole studios.

| Passes | Of 100 games | 95% range | Counted |
|---|---:|---:|---|
| 1,000 players | **22** | 19-25 | 830 |
| 5,000 players | **1.3** | 0.8-1.8 | 48 |
| 10,000 players | **0.3** | 0.1-0.4 | 10 |

**It is getting harder every month.** Like for like: released on days 1-23, counting only the better of the release month and the next.

| Released | Games | Middle game | 1,000+ | 5,000+ | 10,000+ |
|---|---:|---:|---:|---:|---:|
| June | 187 | 2,291 | 87% | 7.0% | 1.1% |
| July | 356 | 1,532 | 75% | 4.2% | 0.6% |
| August | 589 | 1,317 | 71% | 2.0% | 0.3% |
| September | 677 | 1,244 | 67% | 1.3% | 0.4% |
| October | 1,094 | 475 | 34% | 2.1% | 0.3% |
| November | 2,164 | 181 | 14% | 0.6% | 0.1% |

A game released in January should expect the last row, not the average.

**What the studio's own record says** (untied, 1 October to 23 November):

| Studio before this game | Games | 1,000+ | 5,000+ | 10,000+ |
|---|---:|---:|---:|---:|
| First game ever | 1,033 | 16% | 1.3% | 0.4% |
| **Had a game out, none ever over 1,000 in a month** (judged only on what was known then) | 877 | **9%** | **0.2%** | **0** |
| 1-5 earlier games, best one 1,000-9,999 today | 838 | 39% | 3.2% | 0.7% |
| Has an earlier 10,000 game | 241 | 94% | 28% | 12% |

- **The second row is the closest to a studio whose live game has few players.** Its two games over 5,000 are both by Playboy, a famous brand. Going back to 1 August: 1,002 games, 4 passed 5,000, none passed 10,000.
- **Four games instead of one.** 250 untied studios with no earlier hit put out four games in a row, the first between 1 October and 5 November. At least one of the four passed 1,000 players at 42% of them, 5,000 at 5.6% (14 studios), 10,000 at 0.8% (2 studios).
- The tie filter hardly matters. With no tie filter at all the 10,000 rate is still 0.3%. **An earlier hit is what separates studios.**
- **How I decided "untied":** the audit's list. Weak point: ties were searched only for studios that already had a big game. Unknown ties among small studios stay in my group.
- **How I decided "earlier hit":** any earlier release at 10,000+ today. With 5,000 as the line the rates are 19%, 0.7% and 0.2%.
- Removed games are not listed, so the true odds are a little lower still.

### The same odds with a measure that ignores one-off jumps
"Steady" = players on the **middle day** of days 15-30 after release. One or two big days cannot move it. All games over 1,000 players are known; smaller ones are a random sample, weighted up.

| Studio, games of 1 Oct-23 Nov | 10+ a day | 50+ a day | 100+ a day | 300+ a day |
|---|---:|---:|---:|---:|
| **Untied, no earlier hit** | **6.7%** (5.3-8.4) | **1.0%** (0.6-1.5) | **0.4%** (0.2-0.6) | **0.1%** (0-0.2) |
| of these: had games, none over 1,000 in a month | 4.1% | 0.7% | 0.3% | 0 |
| Untied, with an earlier hit | 65% | 16% | 11% | 3.5% |
| Tied | 83% | 73% | 55% | 31% |
| Shared push | 100% | 83% | 45% | 13% |

- **"Passed 1,000 players" is mostly a two-day event.** Of the 830 small-studio games that did it, 611 had half or more of all visits on their two best days. Only 224 still had 10 players a day in weeks three and four.
- **"Passed 10,000" shrinks from 10 games to 7.** DOM, King Cranium and Last Laugh had a jump of 10 to 235 times. That is 0.2 of 100.
- A jump that falls inside days 15-30 still fools this measure (DOM, King Cranium, Tongue Lash). Without them 12 games had 100+ a day, 0.3 of 100.
- **What changes:** the 1,000-player line should no longer be used as success; Hard Hat Havoc falls to 13 players a day. **What does not change:** an earlier hit and a tie still separate studios by a factor of 10 or more.
- **Better games to study than Hard Hat Havoc:** Fat Stacks (JUNKIE STUDIOS, first game, 564 steady), Riding Hog (Memory Lane, first game, 277), The Foundry (Voidstudios, 207). No jump, still 230-390 a day last week. No tie was found, but nobody has searched deeply. Careful: average bets of $3.50-6.00 point to heavy bettors, and these too are winners picked afterwards.

### Which verdicts change when jumps are ignored
Untied studios, 1,361 games of 1 October-23 November with 30 full days. "10+" = 10 or more steady players a day; 10.0% of all these games reach it.

| Verdict | By 1,000 players | By steady players | Change |
|---|---|---|---|
| The studio's earlier hit decides | 94% against 22% | 65% against 6.7% reach 10+ | None |
| Hard Hat Havoc is a small-studio win | 12,730 players | 13 a day | Falls further |
| **Horror helps** | +7 to +10 points | 8.6% reach 10+, normal 10.0% | **Gain gone** |
| **Meme is a lead** | +8 points | 7.7%, normal 10.0% | **Lead gone** |
| **Numbered wilds help** | 54% against 27% of random games | 15 of 18 against 29 of 86 | **Stronger** |
| Swing under 8 hurts | -17 points | -3 points at 10+ (-10 to +4), -1.4 at 50+ (-2.7 to -0.1) | Weaker, same direction |
| **Top win under 5,000x hurts** | -16 points | -4 points (-12 to +4), 29 games | **No longer shown** |
| Sport hurts | -16 points | 1 of 13 games reached 10+ | None, but few games |
| Top win 50,000x+ helps | +7 points | +4 points (0 to +7) | None: still only a lead |
| Return of 96.7% helps | +9 points, not shown | +12 points between studios, **-2 (-9 to +5) inside one studio** | Marks the studio, not the game |

## 2. The two newest claims: ENGINE-TRENDS.md against FLIRTY.md

### Numbered wilds (112 of 206 small hits, 36 of 131 random games)
**HOLDS as a link to small hits.** It is the best-supported design claim in the whole set. It is not shown inside one studio and not shown for big hits.

| Worry | What I found |
|---|---|
| One person's tags | My own tag, made by code from the texts, gives 109 of 206 against 42 of 131. Odds x2.3 (1.4-3.7); theirs x3.1 (1.9-5.1). The two tags agree on 86% of games |
| Results half known while tagging | Games were tagged in shuffled order without numbers. My code knows no results and still finds it |
| Better studios write longer texts | No. Middle length 1,228 characters for hits, 1,251 for the rest |
| Better studios in general | Text length, earlier games, studio rank, return, top prize and swing held equal: x2.8 (1.7-4.6), by code x2.2 (1.3-3.6) |
| Texts of hits mention more of everything | No. "Free spins or bonus" 89% against 85%, "scatter" 32% against 26% |
| **Same studio** | 53 studios have both a described hit and a described non-hit. Hits have numbered wilds 11 points more often (-5 to +27). Right direction, **not shown** |
| One-day jumps | The link gets stronger. 15 of 18 games with 10+ steady players a day have them, against 29 of 86 others (p 0.0001) |
| **Big hits** | **Not shown.** Among games with 5,000+ players 46% have them, among the others 39% |

- A "hit" there is the top tenth among its peers, about 1,000 players since November. With numbered wilds the chance is roughly 17%, without them 7%.
- About three in ten random games have them too. **Treat it as the entry ticket, not as the idea.**

### Horror, death and hell names
**HOLDS for small hits. It does not bring lasting players or big hits.**
- Hits 15.8% (13.3-18.3) against 9.9% normal, after the author's own correction. By period 15%, 15%, 16%. The first period is 7 hits in 46 games, so "in every period" leans on the last two.
- **Same studio: holds.** Hit share +4.4 points (1.9 to 7.2) over the studio's other games.
- Only part of the word list works: hell and demon 21.5%, death 16%. Undead names were below average until September (2 hits in 31), and witch and curse names do nothing inside a studio (+0.5).
- 1,000+ players: 316 games against 250 expected. 10,000+: 7 against 6.6. Steady 10+ a day: 9.5% against 8.1%. Steady 50+ a day: 1.1% against 1.2%.

### Flirty: both counts are right, but they count different games
ENGINE-TRENDS counts **naughty words** in names (goon, horny, naughty, booty, milf). FLIRTY.md counts **clothed dating and vanity jokes**. Only **5** games are in both lists.

| Untied small studios | Games | Top-tenth hits (normal 10%) | 1,000+, seen / normal | 5,000+, seen / normal |
|---|---:|---:|---:|---:|
| ENGINE-TRENDS word list | 124 | 24% (16-31) | 54 / 40 | 8 / 4.8 |
| Crude titles, without Playboy | 58 | 34% (21-47) | 23 / 16 | 8 / 1.5 |
| Sexy character, without Full GOON Games | 100 | 18% (10-25) | 33 / 31 | 3 / 3.0 |
| **Clothed flirty comedy (FLIRTY.md)** | 80 | 15% (7-24) | 25 / 23 | 2 / 2.1 |

- **For the game we would make, FLIRTY.md is right: no advantage shown.** The strong numbers belong to crude titles. Those clash with the review rule FLIRTY.md quotes, although such titles are live.
- ENGINE-TRENDS' second pick, "flirty comedy + numbered wilds" (20 hits against 2), has the same problem. Its 20 hits include StepMommy, Casey The Stripper, Goon Time and Naughty Wish. Three are dating comedies (Obsessed, Vampire Spa, Obsession), and none of those three has numbered wilds. The biggest of the 20 has 2,059 players.
- The yardsticks differ too: "top tenth among peers" can be a few hundred players; FLIRTY.md counts games over 1,000.

## 3. Hard Hat Havoc: the first game to study is the wrong one
The claim: "small studio, middle game of its other six has 1,252 players, closest to our plan, clean". **WRONG.**

- VANDAL has **23** live games, not 7. The other 22 have a middle of **340** players and a best of 2,044. The 1,252 came from the master file, which leaves out nearly all games under 1,000.
- Daily players: release day 24 Nov 1,239, then 57, 32, 21, 38, 49, **31**. Then **1 Dec 5,875, 2 Dec 4,626**, 579, 419, 305, 279, 254, 244, then 48, 37, 35, 22... Last seven days: 11 a day.
- 73% of all its daily visits came on two days, 88% inside eight days. The eighth day ends with a cliff.
- **Three other unrelated small studios show the same shape in the same fortnight:**

| Game | Released | Before | Day 1 | Day 2 | Day 8 | Day 9 |
|---|---|---:|---:|---:|---:|---:|
| Outlaw Coast (Laser PVP) | 23 Nov | 31 | 4,869 | 4,098 | 278 | 58 |
| Hard Hat Havoc (VANDAL) | 24 Nov | 31 | 5,875 | 4,626 | 244 | 48 |
| Mummy Mayhem (MadLab) | 23 Nov | about 190 | 5,307 | 4,144 | 397 | 141 |
| Golem Mine (Wild Goose) | 24 Nov | about 18 | 5,315 | 4,186 | 278 | 80 |

- Same size, same two days, same week-long tail, same cliff. This looks like a scheduled feature or challenge on Stake (my reading; I found no public notice, and stake.com does not open from here). The audit removed Clash of Freedom for the same kind of jump. It wrote "none crossed a cut-off" for this one because its jump test starts 14 days after release, and this jump came on day 7. It also noted "not searched deeply". PROVEN-SET.md still put it first.
- I found 32 games with a 5x or bigger one-day jump in 30 days. 18 are from untied studios.
- **Use:** the act may still be worth a look as craft. Its 12,730 players say nothing about the idea.

## 4. Check of 9-failure-rates.csv
I read the copy saved at 04:02; its author is still working on it. I rebuilt the group myself: 8,320 games, 2,468 studios, 41% passed 1,000 in a month, 315 passed 5,000, 94 passed 10,000. Theirs has 8,393 games. **The group is right. Several readings are not.**

### What is wrong with the yardstick
- **It fails its own zero test.** Put the whole group against itself and the ratio should be 1.00. Theirs gives 0.89 at 1,000 players and 1.21 at 5,000. In their file, "no type word in the name" (8,174 games, nearly everything) shows 1.25 and 1.96 although seen and expected are equal (304 against 304). So the 5,000 and 10,000 ratios are too high. "RTP 96.0" falls from 1.54 to 1.21.
- **Empty rows count as findings.** 76 of its 331 "significant" results have an expected count of exactly zero. A calculation slip gives them p 0.002.
- **The price and mode rows were picked by success.** Modes are known for 11% of September-November games with 100-999 players and 98% of those with 5,000+. Never read those shares (57-71% reach 1,000) as odds.
- **The two versions are one test, not two.** 133 of 156 rows hold the same games.

### How many would look good by luck
1,548 p values. 77 would fall under 0.05 by luck; 331 do. Take out the 76 empty ones and the doubled version, and about 130 of 774 remain, against 39 by luck. So something real is in there, but **about one in three of its "significant" rows is noise.** When I fed the method random whole studios, it called an effect 26% of the time at 1,000 players instead of 5%.

### Does it survive inside the same studio?
Change in the chance of passing 1,000 players in a month, in points. "Record" holds the number of earlier games and the best earlier game equal. "Same studio" compares a studio only with itself.

| Row | Games | Same week | + studio record | Same studio | Verdict |
|---|---:|---:|---:|---:|---|
| Up to 4 modes | 102 | -30 | -21 | -9 (p 0.08) | **Falls.** Marks less serious studios |
| 5 modes | 224 | -13 | -6 | +5 (p 0.38) | **Falls** |
| 8+ modes | 272 | +11 | +6 | -5 (p 0.23) | **Falls** |
| Dearest price up to 150x | 53 | -28 | -14 | -6 (p 0.47) | **Falls** |
| Return 96.7-96.8% | 199 | +9 | +8 | +9 (p 0.17) | Not shown; steady players inside one studio x1.07 (0.90-1.26) |
| Empty spins 88%+ | 52 | +13 | +3 | -5 (p 0.44) | **Falls** |
| Tiny wins 20-30% | 454 | -3 | -1 | -2 (p 0.52) | No effect |
| Cluster in the name | 21 | +17 | +19 | +18 (p 0.03) | Too few games |
| All non-reel games | 176 | -14 | -12 | -8 (p 0.06) | Weak minus |
| Top win under 5,000x | 277 | -18 | -16 | **-16 (p 0.002)** | **Holds** |
| Top win 50,000x+ | 221 | +9 | +8 | +7 (p 0.17) | Lead: 1.3x players (1.07-1.58) |
| Swing (SD) under 8 | 426 | -21 | -19 | **-17 (p 0.000)** | **Holds** |
| Swing (SD) 30-45 | 297 | +11 | +10 | +8 (p 0.03) | Weak plus |
| Sport theme | 106 | -24 | -23 | **-16 (p 0.000)** | **Holds** |
| Horror theme | 526 | +10 | +9 | **+7 (p 0.002)** | **Holds, small** |
| Flirty theme | 59 | +13 | +13 | +8 (p 0.14) | Not shown |
| Meme theme | 183 | +4 | +5 | +8 (p 0.05) | Lead only |
| Myth theme | 650 | +3 | +2 | 0 (p 0.80) | **Falls** |
| Job theme | 99 | +2 | +2 | +4 (p 0.41) | Average |

- "Top win under 5,000x" and "swing under 8" are largely the same calm games. Count them as one finding.
- Of my 39 rows, 2 would pass p 0.05 by luck inside the same studio; 8 do.
- **All of this is about reaching 1,000 players. That is not success.** At 5,000 and 10,000 there are too few games for any design row to be trusted.

## 5. The claims most likely to decide the four games
| # | Claim | Theirs | Mine | Verdict |
|---:|---|---|---|---|
| 1 | Hard Hat Havoc: small studio, clean, closest to our plan | other six, middle 1,252 | 22 others, middle 340; 73% of visits on two days | **WRONG** |
| 2 | Untied studios pass 10,000 about 3% of the time | 17 of 573 | 371 of 12,996 (2.9%). With no earlier hit: 0.3% | Sum HOLDS, as odds **WRONG** |
| 3 | 98 of the top 150 come from tied studios, 75% of players | 98, 75% | 98, 75%. Confirmed ties only: 75 and 65% | **HOLDS** |
| 4 | "Normal" explains 67%; a miss is 2.5x; 20x is hard to call luck | 9,670 games | Same fit: 67%, 2.5x. But 756 games beat 4x and 36 beat 20x | Fit HOLDS, reading **WEAK** |
| 5 | The clean list: reach looks earned | 9 + 6 games | See part 6 | **WEAK** |
| 6 | Six of nine clean games are not reel slots | 6 of 9 | All six came out by May 2026. Since June: 0 of 93 passed 10,000 | Count HOLDS, lead **WRONG today** |
| 7 | Angry Balls: players return 1.96x as often | 1.96 | 1.96 (3.1 days per player; first of 206 old games) | **HOLDS** as a number |
| 8 | Only Ganja Snail and Odin's Vault kept their players | 91%, 56% | 91%, 56%. Of 148 big games the middle one kept 8% | **HOLDS** |
| 9 | The multiple over the studio's middle game is "what the game added" | x7.0, x6.4, x3.1 | The best game of a studio is normally 2.9x its middle game | x3 is nothing special: **WEAK** |
| 10 | The studio decides, not the joke | 54% against 2% | 94 of 175 and 37 of 1,849. With earlier hits only: 39% against 1.4% | **HOLDS** |
| 11 | Death and gross-out beat their studio's other games | +13, +17 | +11 (4 to 19), +13 (3 to 22), p 0.01 | **WEAK** |
| 12 | A character that changes the board is no better than decoration | no difference | +8 against +2, ranges overlap | **HOLDS** |
| 13 | Higher top win goes with better rank | 38 to 60 | 38 to 61. Inside one studio only the low end clearly hurts | **HOLDS in part** |
| 14 | Release one game a week, because games 2-4 of a week miss New Releases | official rule | 572 small studio-weeks: the first game beat the later ones 51% of the time, by 1.01x | Rule HOLDS, gain for a small studio **NOT SEEN** |

On 7: days per player counts active days inside one month. It does not show that people came back after leaving.
On 11: about 60 comparisons were made, so p 0.01 is not enough. None of the 40 death or gross-out games by untied studios with no earlier hit passed 5,000 players.
On 14: release dates carry no clock time, so a few games may sit in the wrong week.
On 12: the hint that "all three small hits change the board" is also gone, because one of the three is Hard Hat Havoc.

## 6. The clean 15, one by one
| Game | What else could explain it |
|---|---|
| Hard Hat Havoc | Two-day outside push. Remove |
| Angry Balls | The studio already had games with 42,716 and 51,411 players. The best lasting game of the untied studios |
| Drop the Boss | First game, released when only 6 games came out that month. No player counts before October 2025, so its launch cannot be seen. Real politician |
| Plinko 100000 | One of **73** games by LK7. Middle one 2,475. On 26 November nearly all of LK7's games jumped together (this one 433 to 861) |
| Blackjack 100 | Same studio, same 26 November jump (183 to 479) |
| Plinko Xtreme | First game, November 2025, 79 releases that month against 3,319 a year later |
| Scratch Mania | Released January 2026. **Its own sequel in October got 1,086 players**, the studio's next two games 222 and 327 |
| The Deep | Fell to 5,289 a month, then 17,505 in July. That second jump is unexplained |
| Grease Monkey | 15,179 players. Its studio's middle game has 21,209. It did not beat its own studio |
| Sugar Factory 2 | A sequel, and only second best in its studio (Roid Rage 20,623, twelve days earlier) |
| Motherclucker, Five Horsemen, Immortal | Shared-push studio. 21 of its 22 games passed 8,000 players, so the reach belongs to the studio |
| Dead Canyon, Lilith's Curse, Skull Gates | Shared-push studios. Skull Gates kept 7% after one month, Lilith's Curse 16% |

Nothing found is not clean: 50 of the 52 untied games in the top 150 had one or two searches or fewer. Of the 98 tied games, 51 had several.

## 7. Method faults that touch every conclusion
- **Half the market is missing from games-master.csv.** 7,031 of 13,785 games are absent, and every one has under 1,000 players. Any success rate by theme or mechanic taken from it is wrong by design. (A newer internal copy has all 13,785.)
- **Winners first, reasons later.** Ties were searched after a game was big. Flops by studios with an unknown tie stay in the "untied" group.
- **Old wins, new market.** Seven of the nine Group A games came out by May 2026, when a typical game got 3,000+ players. A November game gets 236.
- **Tags from names.** 83% of the census is tagged from the name alone, and its two tagging passes agreed on only 68-70%. Wrong tags hide real effects, so "no difference" is not proof of none.

## 8. What a small untied studio may conclude
**Yes:**
- One game will most likely stay under 1,000 players. Plan the money and the time for that.
- Avoid very calm maths and avoid sport.
- Put wilds with a number on the board. It is a link, not proof, and rivals do it too.
- The studio's own record matters more than any theme.

**No:**
- No theme, act, look, return or number of modes has been shown to bring a small studio 10,000 players or a lasting audience.
- Horror brings first clicks. It has not been shown to keep anybody.
- Flirty numbers do not apply to a clothed comedy.
- No game on the clean list proves that our plan works.

## 9. The three most valuable missing checks, cheapest first
1. **Mark every one-day jump** (minutes, data is on disk). Remove jump games from every "clean" and "winner" list, whatever the day after release.
2. **Ask one of the four studios what happened on 30 November to 8 December.** If it can be bought or applied for, it is worth more than any theme choice.
3. **Follow 100 new games by untied studios from release day for 30 days,** chosen before anyone knows the result. It is the only fair test of an idea.

## Not checked
- Ties of small studios, and games that were removed from the site.
- What the 1-8 December jump was. stake.com does not open from this network.
- My "same studio" tests need studios with both kinds of games, so they rest on fewer games and can miss small effects.
- Descriptions exist for only 17% of small hits. The numbered-wild result speaks for those.
- Steady players cover one market period only: games released 1 October to 23 November.
