# Critic 2: the ten mechanics

25 December 2026. Checks [5-MECHANICS.md](../5-MECHANICS.md) and [sims](../sims). The owner chooses.

**Marks.** RUN: I simulated or counted it. STUDY: from the study's own output. READ: from a stored game description or our own notes. OPINION: my judgement, no player test behind it. "x" means times the bet.

## Short answer
1. **Build on two: Shove, and Topple in a changed form.** Topple as written should not be built.
2. **Kill five:** Ban, Grab, Stagger, Pull a crowd together, Fix it.
3. **The simulations are honest and can be repeated**, but only with the settings file. The text alone is not enough for any of the ten.
4. **The study's table hides the worst fact about its number one.** It says Topple's act shows on every spin. On **80% of spins nobody falls** (RUN).
5. **"Topple, Shove and Between pass every limit" is too kind.** Each has a hole in its wins, from about 1,000x-2,300x straight up to 20,000x (RUN). Our notes on Stake's maths page say: no gaps in win ranges.
6. **The study missed our own idea PACKED** (`games/packed/rough`), where commuters are shoved and squashed. Shove and Topple are both close to it. The owner found its first version boring, and later said it could be good with more fun.

## 1. My ranking (OPINION, 0 to 5 each)

The six columns score each template as written. "Changed" is the total after the one change in part 3: it lifts rules (all but the killed ones), and for Topple and Walls also the act, for Topple the losing spin, for Sit the animation.

| # | Template | Rules safe | Act makes the win | Losing spin | Own idea | Animation we can carry | Maths shown | As written | Changed | Study's rank |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Shove until it pays | 4 | 5 | 1 | 2 | 5 | 4 | **21** | **22** | 2 |
| 2 | Topple, changed only | 2 | 3 | 2 | 3 | 2 | 3 | **15** | **22** | 1 |
| 3 | Sit on it | 3 | 5 | 1 | 2 | 4 | 1 | **16** | **18** | 6 |
| 4 | Between two | 2 | 4 | 1 | 3 | 3 | 3 | **16** | **18** | 4 |
| 5 | Kick out the wall | 2 | 1 | 1 | 2 | 2 | 2 | **10** | **14** | 3 |
| 6 | Pull a crowd together | 3 | 4 | 1 | 0 | 3 | 0 | **11** | kill | 10 |
| 7 | Fix it | 1 | 2 | 3 | 2 | 1 | 0 | **9** | kill | 7 |
| 8 | Ban a kind | 2 | 1 | 2 | 1 | 1 | 2 | **9** | kill | 5 |
| 9 | Grab | 2 | 3 | 2 | 0 | 2 | 0 | **9** | kill | 8 |
| 10 | Stagger | 3 | 3 | 1 | 0 | 1 | 0 | **8** | kill | 9 |

Killed games are placed by their reasons, not only by points. One or two points either way mean nothing. Shove is ahead of Topple because its numbers are already repeated and it is far easier to animate.

## 2. Kill list

| Template | Why |
|---|---|
| **Ban a kind** | In 69% of the spins where he acts, nothing is paid (RUN). He throws everybody out, the number goes up, and it multiplies nothing. 80% of winning spins do not need him. It is our own bank idea NOT ON THE LIST again. Smilelot, Cheat Meal 3 and Bober Kurwa also remove kinds for the rest of the bonus (READ). Nine kinds of guest, each gripped and thrown, is our slowest kind of animation. The top win is too rare. |
| **Stagger** | Bober Kurwa already has the same joke and rule: its beaver "staggers across the reels leaving wilds behind him" (READ). The study names that game, but only for removing kinds. It also looks like Butcher vs Glutton. Walking is on our own avoid list. |
| **Grab** | At least 13 games already do it, and the study itself says our twist is missing. The rule contradicts itself: it ends when his hands are full, but the top win needs an empty board. |
| **Pull a crowd together** | It is Sugar Nana's feature. Engine refuses games that copy one game's maths ([PROVEN-SET](../PROVEN-SET.md)). The top win cannot happen: one kind never fills 49 squares. |
| **Fix it** | "Sometimes it pays" means that sometimes he tries and fails on screen. That is a staged near miss. If he acts only when it pays, it is Shove with a tool in his hand. Merge it into Shove. |

**Only sound good on paper:** Topple as written, Kick out the wall, Ban, Fix it, Stagger.

## 3. Survivors: the one change each

**Shove.** He starts only when the stored win is above the price. Every other losing board stays a plain loss. Then the promise is simple: if he moves, you won more than you bet. *Not run as a test.* It would remove 17% of his acts, about 2% of spins (RUN, pays in 0.10x steps).
I did test a different change: he always acts when one single shove would pay. He then acts 1 in 6 spins instead of 1 in 9, but acts ending at or below the price double from 17% to 34%. I do not advise it.

**Topple.** The person he pushes **always falls**, and 8 or more down pays. This removes two hidden settings and the failed push. My rough test (60,000 spins, 20,000 bonuses):
- Wobbly share 5% to 50%, drawn for each spin: 84.7% pay nothing, and somebody falls on every spin. On a losing spin only one falls 45% of the time, two to four 41%, five to seven 14%.
- 8-11 down 1 in 14, 12-17 1 in 20, 18-25 1 in 39, 26 or more 1 in 192.
- Bonus: "any fall gives three pushes back" would then never end. So 4 or more down in one push must give them back. With 35% wobbly, 22 people are down on average, 40+ in 1 of 35 bonuses, 45+ in 1 of 303, the whole room about 1 in 5,000 (4 seen, very rough). Those steps can fill the hole below the top win. The hidden "last ones are steadier" rule is not needed.
- Pays, trays and return were not tested for this version.

**Sit on it.** Say when he grows, and never on every spin. As written he "only gets bigger" each spin, and covering the board is the top win. So nearly every bonus would reach it in about five spins. Do not make him visibly grow: growing is on our avoid list, and the owner rejected it on both beasts. Show more of him coming down instead. After that it needs its first simulation.

**Between two.** She is always there, as part of the left edge. Only he lands. That ends the lone half of the couple, which now shows on 44% of spins. If he lands 1 in 9, the act stays as common as now (arithmetic, not run). She must not pull him on a string: that is Mr. Chuckles.

**Kick out the wall.** He kicks on a **losing** spin, and only when the new row makes it pay. Never after a win. Not tested. No demolition theme. Keep it only for the growing-board game.

## 4. Rules: the exact moment that could break one

| Template | The moment | How often |
|---|---|---|
| Topple | He pushes a steady person who stands among wobbly ones, and nothing falls. The crowd shows 47.5% wobbly people, but the one he picks is wobbly only 20% of the time. That is a staged near miss | 80% of spins. On **33% of all spins** at least nine wobbly people were joined to the one he pushed: a fall that would have paid the bet or more (RUN) |
| Topple | Four to nine people fall. It looks like a win and pays 0.1x to 0.8x. Ten must fall to get the bet back | 45% of falls of three or more pay at or below the price (RUN) |
| Shove | He works hard and the win is at or below the price. The act itself is a celebration | 12.5% of acts, 17% in 0.10x steps (RUN) |
| Shove | He stands still although one shove would have paid. This is natural, not staged. He must not look at the reel or lean in | 5.1% of all spins (RUN) |
| Walls | He kicks a wall out for a win smaller than the bet | 28% of kicking spins (RUN) |
| Between | One of the two lands alone and waits or reaches | 44% of spins, about half of all losing spins (from the settings) |
| Ban | The number climbs, usually to x5 or more, and nothing is paid | about 10% of spins (RUN) |
| Sit | He sits and it pays at or below the price. With a small 2×2 seat it often pays nothing | 2×2 pays only 21% of the time (RUN) |
| Fix it | The repair that fails. Also a mess still on the board at the next bet: that looks carried over | not simulated |
| Grab | The hand stops just short of a prize | 81% to 95% of boards with 2 to 4 prizes leave one in sight, if he reaches 2 or 3 reels (exact) |
| Stagger | He falls off after one step, or one step before a win | 35% of random walks end on the first square (RUN) |
| Pull | The full act for a win below the price | not simulated |

**The other limits**

| Limit | Result |
|---|---|
| Independent bets | Fine on paper for all ten. Crowd, number and room must visibly reset before the next bet |
| Return 96.0 to 96.7% | Reachable by scaling the pays. **Not shown yet:** no model includes the way the bonus starts |
| Under 90% nothing | The five simulated ones pass (77.7% to 85.4%). The other five are unknown |
| Top win more often than 1 in 10 million | Topple, Shove, Between pass. Walls and Ban fail. The other five are unknown |
| No gap in wins | Topple: nothing between 1,777x and 20,000x. Shove: 2,288x. Between: 977x. (RUN, 12,000 to 20,000 bonuses each) |
| Spread of 60 or less | The five simulated ones pass, 18 to 32 (STUDY) |
| Bonus buys | Nothing in the ten texts breaks the rule: no buying on after a round. The prices, about 76x to 86x, are allowed and need a confirm step |

## 5. Could the simulations be repeated? Yes, with the settings file

I wrote my own versions in different code. **I had read the study's code first, so this is a second build, not a blind one.** 200,000 spins each, 20,000 bonuses for Topple, 12,000 for Shove, 16 and 15 seconds.

| | Topple, mine | Topple, study | Shove, mine | Shove, study |
|---|---:|---:|---:|---:|
| Return | 99.8% ±1.7 | 98.8 / 99.8% | 100.3% ±2.2 | 98.6 / 98.5% |
| Pays nothing | 85.2% | 85.2% | 80.8% | 81.0% |
| Above the price | 9.2% | 9.2% | 12.1% | 12.1% |
| 10x+, 1 in | 52 | 51 | 63 | 62 |
| 100x+, 1 in | 1,099 | 1,114 | 843 | 856 |
| Bonus average | 84.3x ±3.4 | 81.8x | 83.6x ±4.5 | 79.1x |
| Bonus median | 35.7x | 35.7x | 42.2x | 41.2x |
| Top win, 1 in (bonuses) | 1,818 (11 seen) | 2,326 | 1,714 (7 seen) | 2,632 |

All differences fit the smaller size of my runs. "About 56% of losing boards can be made to pay" is right: exactly 56.2%.
I also ran the study's own code small for Walls, Between and Ban: returns 95.1%, 97.1% and 96.1%, in line with the published figures.

**From the text alone: no, for all ten.** With only the text, Topple's average fall is anywhere from 1.4 to 18.7 people, depending on a wobbly share that is never given.

| Missing or different from the text | Where |
|---|---|
| How the bonus starts, symbol weights, pay tables | all ten |
| The person he pushes often does not fall (20% "aim") | Topple |
| Wobbly share, tray odds and values, pay by number, six people already down at the bonus start | Topple |
| Reel strips, seven quiet spins, 125 shoves for the top win. The same symbols shuffled differently move the return of the spins from 56% to 64% (error about 1.5 points) | Shove |
| **The same symbols pay less in the bonus than in the main game:** Shove 14% less, Between 45% less, Walls 69% less. Nobody says so. Players would see it in the pay table | Shove, Between, Walls |
| Dead tiles (5% and more), three walls already gone at the bonus start | Walls |
| Text: +x1 for each guest. The bonus model: +x1 for every **seven** guests | Ban |
| Extra spins given back, 85 squares for the top win, she only on reel 1, he only on reels 3 to 5 | Between |

## 6. Does the act make the win?

That is the studio's main wish. The study did not test it.

| Template | Result (RUN) |
|---|---|
| Topple | Every win comes from the push, but four of five pushes move nobody |
| Shove | **Every act pays.** 60% of winning spins are his |
| Between | Every meeting pays. 77% of winning spins have one. But two symbols do it, not a mascot's act |
| Walls | **The win makes the act, not the other way round.** In 81% of kicking spins he kicks once, the bigger room pays nothing, and the room is small again. 69% of bonuses already reach full size, yet half of all bonuses pay under 14x |
| Ban | 31% of acts pay |
| Sit | A 3×3 seat always pays. But 92% of the time it becomes one of the three best kinds, so results feel alike |

## 7. What a player sees when losing

| Template | One losing spin | 100 losing spins in a row |
|---|---|---|
| Topple | He pushes. Nobody falls | The same failed push about 94 times. The best "losing spin" score in the study rests on this |
| Topple, changed | At least one person falls, often a few | 45 single falls, 55 small group falls. The fall must look different each time |
| Shove | A plain 5×3 slot without wilds. He does nothing | He never moves. This is Shove's biggest weakness: he acts on only 11 of 100 spins, and the usual longest dry run in 100 spins is 16 |
| Walls | Nine symbols in a small room, no act | The same tiny board 100 times |
| Between | Often one of the two, alone | About 50 lonely landings that lead nowhere |
| Ban | Usually nothing | About 12 times he throws a kind out and nothing is paid |
| Sit, Pull | Nothing, if he acts only when it pays | A still mascot |
| Fix it | He tries and fails | 100 failures: funny twice |
| Grab | Prizes he did not reach | A steady row of misses |
| Stagger | A step or two, then off the edge | The same fall again and again |

## 8. Too close to other games?

Searched: 854 stored descriptions, 13,785 names, the study's list and our idea bank. **Not finding a twin proves nothing.** Players are totals since release.

| Template | What the study missed or played down |
|---|---|
| Topple | Domino City (299 players, listed in the study as Tower Crane) is closer than stated: one tower knocks over the next, each fall climbs a ladder, all seven down opens the big prize. Domino Slam: fallen tiles stay in the bonus. Our own PACKED: a crowd pushed around. I did not open Crowd Rush (23,613) |
| Shove | **Scumbag Vending** (214): the machine "TILTS, jolting a losing spin into a winner". Our bank already dropped "kicking a vending machine" because of it. Fender Bender has the same +x1 per step and a number that never drops. Our PACKED has shovers. Avoid a tilting machine as the ending |
| Walls | **Strikers Fortune** (1,591) grows 3×3, 4×3, 4×4, 5×4, 5×5, 6×5, 6×6: the same steps as our model. **Hard Hat Havoc** (12,730) has a character who knocks down a 12-floor building, and the last floor doubles the bonus. That is the part the study calls ours |
| Between | No Engine game with two characters found. I did not open Clothesline Kings (1,357) |
| Sit | **Candy Squish** (240): a bear bumps the board with his belly and melts symbols into one kind that always wins. That is the part the study calls ours. I did not open Belly Flop (130). The Glutton also stomps |
| Ban | Smilelot (3,611), Cheat Meal 3 (1,374), Bober Kurwa (361), and our own NOT ON THE LIST |
| Fix it | Also Granarchy (291), Gigolo (219), Capybara Springs (260) |
| Stagger | Bober Kurwa, almost word for word. Granarchy has a trail of wilds too |
| Pull | Also Rage Kitchen and Candy Squish's magnets |

**Parents lost since the study was written.** The later audit ([PROVEN-SET](../PROVEN-SET.md)) drops Bank Basher 2 and Midas Squares as proof: they did only what their studio always does. Those were the main parent of Topple and one of two for Sit. So neither has a proven parent now.

## 9. Animation load for two people

Moves are my count. Speed comes from [4-ACTS](../4-ACTS.md): about 2 to 3 versions a move for heavy bodies, about 8 for arms that hold things.

| Template | Different moves | Places he touches | Held things | Load |
|---|---|---|---|---|
| Sit | 4, plus nine giant symbols | 12 for a 3×3 seat | none | **lightest** |
| Shove | 5, one of them a short loop | 3 | none | **light** |
| Pull | 4, plus up to 16 sliding symbols | none | none, or a rope | light |
| Walls | 5, plus seven breaking walls and eight board sizes | 7 | none | middle. He stands on one leg |
| Between | 8 for two characters, 27 path shapes | 2 | none | middle |
| Topple | 4, plus about 20 for the crowd | any of 49 | none | heavy. 49 people move at once on a phone |
| Fix it | about 8 | 25 | one to three tools | heavy. Same type as Bun, our slowest |
| Grab | 5 | up to 20 | every prize | heavy |
| Stagger | about 10 | 25 | none | heavy. Walking and turning, both on our avoid list |
| Ban | 4, plus about 36 for guests | up to 30 | a guest each time | **heaviest** |

For Topple, let him push only from the edge. Then he touches 7 places, not 49. That changes the odds, so test it.

## 10. What I could not check
- The other 12,900 or so games. I know only their names.
- Whether any of this is funny or fun. Nobody has played it.
- Maths for Sit, Fix it, Grab, Stagger and Pull. I did only small checks.
- My changes for Shove, Between, Walls and Sit. They are not simulated. Topple's is only a rough test.
- Stake's wording on gaps in wins. I used our own note of 21 December, not the live page.
- Patents on moving a reel after a losing spin. Our PACKED notes found one on rotating a block of symbols after a loss. Ask a lawyer before building Shove.

Scripts and output: [critics/scripts](scripts), files starting with `mech_`.
