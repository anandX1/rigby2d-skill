# 11. How the games are drawn and how their hits feel

> **Correction, 25 December 2026, 04:20.** Hard Hat Havoc is called "clean" below, but it is not a success: 73% of its visits came on 1 and 2 December and about 10 people a day were left two weeks later ([PROVEN-SET.md](PROVEN-SET.md)). Use it for craft only.
>
> **Our symbols, looked at beside three rivals at desktop and phone size** (`cache/art/ours-beside-theirs.jpg`, study only). Do NOT remove the engraved lines from the Butcher symbols: the owner asked for that look, and "calm area" mostly measures it. At phone size they read well, with two real faults: the black soul symbol turns into a red smudge, and the letters are more colourful than the best-paying symbols. Mr. Chuckles reads clearly, but letters and pictures are equally loud and glossy. OPINION, by eye; Ganja Snail also has loud letters and kept its players.

Round 1, 25 December 2026, handed in early (about 04:20) because of the usage limit. Data: `art-effects.csv`. Study pictures: `cache/art/` (not in git).

**Labels.** MEASURED = counted from pictures, rig files or the game's own code in its free demo. SOURCE = linked. OPINION = my reading. n = sample size.
**Demo pages used:** `https://www.circus.fyi/casinos/demo/<studio>/<game>`.

## 1. Read this first

1. **Art style does not explain success.** The two games that clearly kept their audience are opposites: Ganja Snail is flat with thick lines, Odin's Vault is painted with almost no line (MEASURED, n=2).
2. **The two clean reel games, Hard Hat Havoc and Grease Monkey, are both bold cartoons:** thick dark outline, one strong colour per symbol, simple shapes. With Ganja Snail they are the closest to our flat-art rule. I looked at them but have not measured their symbols yet (OPINION, n=2).
3. **Ours are the outliers.** GULLET symbols have 2.4 to 4.7 times less calm area than the busiest of the 11 other sets. Chuckles' high and low symbols are stronger in colour than all 11, with no quiet tier (MEASURED).
4. Most of these games had help reaching players (see `13-ADVANTAGE-AUDIT.md`). Nothing below proves that a look brings players in. It only describes craft.

## 2. Which games, and how far I got

| Group | Game | What I have |
|---|---|---|
| A clean | Hard Hat Havoc | 22 screens saved by the animation agent, animation lengths. Symbols not measured |
| A clean | Grease Monkey | Start screen, animation lengths, win code. **No play screen** |
| B held | Motherclucker | Start screen, animation lengths, win code. **No play screen** |
| B held | Dead Canyon | 34 frames, most of them play, animation lengths, win code. Symbols not measured |
| C craft only | Ganja Snail, Odin's Vault, Tongue Game, Lazy Vampire | Full: rigs drawn frame by frame, symbols measured |
| C craft only | Haunted Duels | Symbol pictures and screens. Its moving rigs could not be opened |
| C craft only | Rack City Baddies | Mascot and wild reel only |
| D left out as winners | Bank Basher 2, Midas Squares | Full, except Bank Basher's mascot, which drew blank. Used here as middle games |
| Weaker siblings | Cattle Clash (Donut), Clock and Samurai Dogs 2 (Twist), Tiki Wiki Wild (Valkyrie) | Full |

## 3. Symbols, measured

Middle value of each tier, written high / low / special. *Calm area* = share of the symbol that is one even colour. *Busy* = share of pixels on an edge. Colour strength runs 0 to 1, brightness 0 to 255.

| Game | Symbols | Line % of size | Calm area | Busy | Colour strength | Brightness |
|---|---|---|---|---|---|---|
| Ganja Snail | 4/5/12 | 2.0/6.5*/1.5 | .84/.98/.86 | .11/.05/.17 | .71/.74/.72 | 115/117/140 |
| Odin's Vault | 5/4/9 | .5/.8/.2 | .26/.59/.14 | .23/.08/.17 | .60/.47/.70 | 111/77/79 |
| Tongue Game | 4/5/6 | 1.0/1.0/.4 | .88/.95/.70 | .17/.15/.08 | .18/.29/.43 | 86/69/134 |
| Lazy Vampire | 4/5/3 | 1.4/1.5/1.2 | .68/.59/.58 | .15/.21/.23 | .43/.33/.57 | 108/137/110 |
| Haunted Duels | 5/5/8 | .2/1.0/.1 | .25/.49/.14 | .17/.13/.28 | .49/.34/.60 | 135/99/120 |
| Bank Basher 2 (middle) | 4/4/4 | .65/1.15/.5 | .82/.77/.66 | .17/.23/.17 | .30/.27/.22 | 139/150/133 |
| Midas Squares (middle) | 3/4/2 | 1.0/3.6*/.8 | .69/.83/.46 | .14/.05/.35 | .79/.80/.74 | 105/122/136 |
| Cattle Clash (sibling) | 4/5/6 | 1.0/5.8*/0 | .56/.79/.58 | .10/.04/.12 | .69/.77/.78 | 104/95/116 |
| Samurai Dogs 2 (sibling) | 4/5/4 | 0/–/0 | .43/.31/.42 | .10/.04/.15 | .32/.42/.62 | 144/69/116 |
| Clock (sibling) | 4/5/3 | 0/–/0 | .56/.84/.58 | .06/.01/.13 | .49/.25/.65 | 112/44/137 |
| Tiki Wiki Wild (sibling) | 6/4/2 | 0/0/0 | .47/.64/.38 | .06/.01/.14 | .84/.73/.90 | 146/114/132 |
| **Ours: Chuckles** | 5/5/5 | 1.0/1.8/.8 | .41/.71/.35 | .13/.06/.12 | **.88/.83/.82** | 91/**66**/87 |
| **Ours: GULLET** | 4/6/3 | .9/2.9/1.5 | **.07/.13/.03** | **.38/.19/.36** | .45/.63/.43 | 78/**61**/84 |
| **Ours: Missprint** | 2/4/5 | 1.2/4.85*/0 | .92/.80/.88 | .22/.08/.23 | .61/.72/.53 | 98/81/139 |

\* mostly the thick side edge of a letter or gem, not a drawn line.

**Size of highs compared with lows:** Ganja 1.26, Bank Basher 1.24, Odin 1.20, Lazy Vampire 1.19, Tongue 1.18, Midas 1.07. Siblings: Samurai 1.05, Clock .96, Tiki .94, but Cattle Clash 1.42.

**How tiers are told apart (seen, n=11 sets).** Four ways are used, usually two at once: size, a frame for highs only, one colour per high while lows share one material, and a word on specials. Tongue Game is the strictest: all five lows are the same brown and strong colour is kept for the prizes.

**The scatter or bonus symbol carries a word in 7 of 11 sets.** Lazy Vampire, Bank Basher 2, Midas Squares and Clock use a picture only, so a word is common but not needed.

The full symbol list, one row per symbol, is in `art-effects.csv`.

### The four new games, by eye (OPINION until measured)

- **Hard Hat Havoc.** 6 by 5 board of dark slate cells. Red brick, blue nut, pink paint roller, green wrench, purple tape measure, orange cone, white hard hat, yellow jackhammer, pale blue mixer. One colour each, thick black line. All look about the same size, so this clean hit does *not* use a size step. Yellow and black striped frame, bright blurred building site behind.
- **Dead Canyon.** Painted, blue ghost light against orange lantern light. Two highs are faces in gold frames. Lows are four metal card suits. Purple-brown wood board. The scatter carries its word, the wild shows its own multiplier.
- **Grease Monkey.** Flat cartoon, thick black outline with a yellow rim, blue, orange and yellow. Start screen only.
- **Motherclucker.** Painted burning farm on the start screen. Start screen only.

## 4. Faces

| Game | Face at rest | When it changes | How it is made |
|---|---|---|---|
| Ganja Snail | Half-closed lids, flat mouth, blink about every 3.4 s | Eyes fully open only on the bong hit (1.5–1.9 s), red and half shut from 2.3 s, sad look down in one act, laugh in the bait | Lids turn, pupils slide, mouths swapped |
| Lazy Vampire | One deadpan face with a fang | Never, even on big wins. Lids only narrow or shut. The joke is in props and body | Lids |
| Odin's Vault | Eyes hidden under a hat | Never. Arms and props act | Body only |
| Rack City boss | Sunglasses | Never. Arms and props act | Body only |
| Dead Canyon | Hat and scarf, only the eyes show | Never seen to change. The code makes him shoot when a wild appears and on large wins | Body only |
| Hard Hat Havoc | Big machine with a frown | Seen crouching and pounding the ground at 2.8× and 4.6× wins, debris at the feet | 106 bones, 24 moves |
| Haunted Duels | Three ghosts, three different fixed comic faces | Not seen moving | – |
| Bank Basher 2 symbols | Not noted | On a win: shocked, then smug. On a punch: a skull with glasses hanging | Swapped drawings |
| Cattle Clash (sibling) | Always hysterical | No room left to grow | – |
| Tiki Wiki Wild (sibling) | Almost still | No reaction seen | – |

**On a losing spin** none of the 15 games here whose move names I could read has a losing or sad move, so the mascot most likely stays in its idle. Across the 57 games in our rig lists only 6 mascots have one (MEASURED from the names, not watched).

**Reading (OPINION, small n):** a calm or hidden face at rest is the common choice in groups B and C. It makes the rare strong change count.

## 5. Effects, with times (MEASURED from the files)

| Event | Lengths seen | What happens |
|---|---|---|
| Symbol lands | .47–.67 s (9 games) | Small squash. In Dead Canyon and Motherclucker the lows have no landing move at all |
| Symbol wins | .67–.83 s in Ganja, Lazy Vampire, Odin and Motherclucker. 1.0 Dead Canyon, .8–1.3 Hard Hat, 1.17 Tongue, 1.5–1.8 Grease Monkey | Usual pattern: dip to .8–.85× by .12–.17 s, grow to 1.3–1.7× by .35 s, back by .7 s (Lazy Vampire and Midas in full, Ganja without the dip, Tongue grows only 1.1×) |
| Losing symbols | Same moment | Darken to roughly a third. Seen in Hard Hat, Dead Canyon and Lazy Vampire |
| Symbol removed | .43–.67 s, Dead Canyon 1.37 | Ganja: 6–8 white puffs and 3 leaves, gone by .6 s. Hard Hat: chips in the symbol's own colour |
| Multiplier grows | .5–.67 s Grease Monkey | Ganja changes tile colour at each step and only adds movement from 128 up |
| Board or screen shake | .13 s Grease Monkey, .23–1.07 s Motherclucker in 3 strengths, .33 s Lazy Vampire, .5 s Tongue | Only on heavy events. None found in Donut's code |
| Scatter wins | .9–1.67 s (6 games) | Tongue: the word rises out of cracked red ground |
| Bonus card | .5–1 s in, 2–4 s loop | – |
| Scene change | 1.0–3.0 s | Odin: a raven fills the screen from .71 to .85 s. The others I timed but did not note |

**One template does most of the work.** Ganja uses one win move for all nine paying symbols. Motherclucker has one .7 s win for every normal symbol and only the chicken and MAX get their own. The effort goes into the act and the tiers.

## 6. Big wins

### Where banners start (MEASURED in the code of 6 games from 5 studios)

| Studio (game) | Steps, × bet | Counting | After the count |
|---|---|---|---|
| Donut (Ganja's studio; read in Rack City and Cattle Clash) | Number only from 10. Named at 30 / 100 / 300 / 1000 | 1.5 s to 95%, then 1.0 s slow | Hold 1.0, out .5, skip .2 s |
| Daedalus (Dead Canyon) | Nothing shown at 10. Named at 20 / 50 / 100 / 250 / 50,000 | Even speed: .67 / 2.0 / 3.4 / 4.8 / 6.1 s | Hold 1.3, out .67 |
| Evoslot (read in PumpOween) | Number from 10. Named at 20 / 50 / 100 / 250 / cap | not read | not read |
| Terminal Games (Motherclucker) | 15 / 30 / 60 / 200 / 500 | 2.6 / 6.1 / 10.4 / 15.7 / 21.8 s, a tap jumps ahead | Number pops 1.18× in .12 s, hold 1.0, out .83 |
| Black Coffee (Grease Monkey) | 15 / 30 / 60 / 200 / 20,000 | Same formula as Motherclucker | Same |
| **Ours** | Missprint **5** / 10 / 25 / 50 / 100 / 500. Chuckles 10 / 25 / 100. GULLET 15 / 30 / 50 / 100 | Missprint 1.4–10 s, GULLET 0–1.2 s | GULLET hold .4–1.6 s |

- Every tier is played in order. A 100× win passes BIG and SUPER on the way up, so a bigger win is a longer climb (3 of 3 codes read in full).
- The game darkens behind the number by 55 to 68% in .3 s (Donut, Daedalus).
- Motherclucker's number is set at 280 px on a 1920 by 1080 stage, about a quarter of the height. I did not see it on screen.
- **Do not copy:** Grease Monkey measures wins on its buys against the price and starts naming them at .25× or .5× of the price on two modes. Dead Canyon and Lazy Vampire light up wins of .15–.20×. Our rule forbids both.

### What each tier shows

| Game | How tiers differ |
|---|---|
| Ganja Snail | A story that escalates, with its own words: van, pink lowrider with a friend, police chase, max. 2.8–4 s each |
| Cattle Clash (same studio, weaker) | One gold badge. Only the word and colour change, always 1.33 s |
| Tongue Game | The tongue itself is the banner, pulsing harder each tier |
| Lazy Vampire | Title slams in wider than the screen, then a new prize object drops: glass, potion, chest, coffin, gate. 2 to 10.6 s |
| Bank Basher 2 | Boxer with own words, explosion only at max, 1 s each |
| Odin's Vault, Tiki Wiki Wild | Same plaque with a new word and colour (house style, both games) |
| Motherclucker | Five separate pictures with 19, 42, 64, 110 and 78 moving bones |
| Hard Hat Havoc | Titles .9 s in, 2.4 s loop, .4 s out. Wins up to 4.6× showed no banner |

## 7. What separates a winner from its weaker sibling

The test: does the winner have it and the sibling from the same studio not?

| Feature | Donut | Twist | Valkyrie | Paperclip | Verdict |
|---|---|---|---|---|---|
| Highs 1.18× or more bigger than lows | No, sibling is 1.42 | Yes, 1.18 against .96 and 1.05 | Yes, 1.20 against .94 | Slightly, 1.19 against 1.07 | 2–3 of 4, but the clean Hard Hat Havoc does not seem to do it |
| Win tiers change the scene, not only the word | Yes | Yes against Clock. Samurai Dogs 2 not seen (only its max win drew) | No | Both do it | 2 of 4, weak |
| Calm face that changes rarely | Yes | Not comparable | Both still | Yes, weak | 1–2 of 4 |
| Drawn outline on highs | Both, 2.0 and 1.0 | Yes, 1.0 against 0 | Yes, .5 against 0 | Both | 2 of 4 |
| Banner start and count speed | Same code | – | – | – | House style, explains nothing |
| Highs weaker in colour | Same, .71 and .69 | Yes, .18 against .32 and .49 | Yes, .60 against .84 | Yes, .43 against .79 | 3 of 4, but the clean Hard Hat Havoc looks very strong in colour |
| Highs calmer (more even colour) | Yes, .84 against .56 | Yes, .88 against .43 and .56 | No, .26 against .47 | Same | 2 of 4 |

Only 4 pairs, one or two siblings each, and the "winners" here are group C games that also had outside help. Any of these could be luck.

## 8. Ours against them

Scores out of 10 are OPINION, resting on the tables above. "–" means I did not check it this round.

| Item | Top games | Chuckles | GULLET | Missprint |
|---|---|---|---|---|
| Symbol readable when small | 8 | 5 | 3 | 7 |
| Tiers told apart | 8 | 4 | 5 | 4 |
| Colour and brightness control | 8 | 4 | 5 | 6 |
| Symbol win move | 8 | 4 | – | – |
| Big-win tiers | 8 | 5 | 6 | 5 |
| Faces, layers together, reel feel | 7 | – | – | – |

### Our 10 largest gaps, with a fix

| # | Gap | Fix | Basis |
|---|---|---|---|
| 1 | GULLET symbols: calm area .07 / .13 / .03, busy .38. Top sets: .14–.98 and .05–.28 | Remove inner engraving lines. Aim for calm area .45+ on highs, .8+ on lows, busy under .20 | MEASURED |
| 2 | Chuckles: every tier is equally loud, .82–.88 | Keep strong colour for one tier. Lows to .35 or less, or one shared material | MEASURED |
| 3 | Dark lows: 66 Chuckles, 61 GULLET | Lift to 100–140, or make the board clearly darker or lighter than the lows | MEASURED. Tongue (69) and Odin (77) also have dark lows, so contrast with the board decides |
| 4 | Chuckles highs and lows drawn at .94 and .84 of the cell, a step of 1.12 | Lows to .78, scatter 1.15–1.3× a high, allowed over the cell edge | MEASURED in our code |
| 5 | Missprint starts naming wins at 5×, Chuckles at 10×. Others start at 15–30× | Amount only below 15×, first name at 20× | MEASURED, 5 studios |
| 6 | Tiers change word, size and coins. I found no new object or scene per tier in our win code | One short story per game, one new object per tier, own words | Code read, not watched |
| 7 | Chuckles' winning symbol grows only 1.11×, and 12 lines take 4.5 s | One .7–.8 s move: dip .85×, grow 1.35×. Show all lines together, then the total | MEASURED |
| 8 | Missprint has 2 picture symbols, and its patterned letters are stronger in colour than they are (.72 against .61) | 4 or 5 picture highs, plain letters | MEASURED. Most sets have 4 or 5 highs |
| 9 | Chuckles rests on "a grin far too wide" (his character card) | A calmer rest face. Save the full grin for a win above the price | Card read, OPINION |
| 10 | GULLET and Chuckles use a different finish for letters, highs and specials | One line weight and one shading rule for all layers | OPINION, the weakest of the ten. Odin's own set varies just as much. Check on screen |

## 9. Recipe for the next game

Targets are mine (OPINION), set from the numbers above. They follow our flat-art rule, so no light or shade.

**Art**
- Outline 2–3% of symbol size on highs and specials, 1.5–2% on lows. One dark colour, not pure black.
- At most 3 solid colours plus the line per object. Calm area .8 or more, busy .15 or less.
- Background two steps quieter than the board: less contrast, no hard line, nothing brighter than the symbols.

**Symbols**
- 5 highs, 4 or 5 lows, 3 specials.
- Highs fill 85–90% of the cell, one colour each. Lows 70–75%, one shared material, colour strength .35 or less, brightness 100–140.
- Scatter 1.15–1.3× a high. Specials carry their word, and only they use the strongest colour.
- Test: at 48 px every symbol is named correctly in one second.

**Faces**
- Rest: lids 40–60% closed, small mouth, blink every 3–4 s.
- Four faces only: rest, notice, act, big win. The strongest is used for the act and for named wins.
- Losing spin: back to rest, never sad or mocking.

**Effects**
- Land .5 s, squash 10% at most.
- Win .7–.8 s for all symbols: dip .85× at .12 s, 1.35× at .35 s, back at .7 s. Others darken to about 35%.
- Remove .5 s: 6–8 puffs in the symbol's own colour.
- Own animation only for the special that carries the act.
- Shake .15–.3 s, only on the act's hit and from the second named tier up.

**Big wins**
- At or below the price: balance changes quietly. Below 15×: amount only.
- Names at 20 / 50 / 100 / 250 / max. Each tier 1.4–2.5 s, played in order, one new object each, own words.
- Darken 60% in .3 s. Number about a quarter of screen height, pop 1.2× at the end, hold 1.0–1.3 s, out .5–.7 s. A tap jumps ahead.

## 10. Where the pictures are

- All measured symbols of the 11 other games side by side: `cache/art/all_sym_check.jpg`.
- Per game, in `studio/library/research/raw/games/<studio>__<game>/`: `symbols/` (sheet by tier, single symbols, faces) and `effects/` (time-ordered strips per effect and win tier). 12 games, each listed in its `manifest.json`. Hard Hat Havoc, Grease Monkey, Motherclucker and Dead Canyon have no symbol, face or effect sheets from me yet.
- Study only, never in our games or in git.

## 11. Not done, for round 2

1. **Hard Hat Havoc, Grease Monkey, Motherclucker, Dead Canyon:** files are saved, but symbols and win tiers are not drawn or measured. The job list is ready: `cache/art/jobs6.txt`, run through `draw6.sh`.
2. Play screens of Grease Monkey and Motherclucker. Both demos stayed on the start screen.
3. **Angry Balls, Plinko 100000, The Deep and the original Drop the Boss** (clean, not reels) are not covered. Drop the Boss exists only as another agent's 14 screenshots.
4. **Haunted Duels** symbols, duel and tiers in motion. Its pictures use a newer packing format that our tool cannot open.
5. **Rack City Baddies** symbols, win tiers and scene change. They failed to draw twice. Toon Biker failed the same way. Bank Basher 2's mascot drew blank.
6. **Candy Swipe:** still pictures only, not analysed here. **Drop the Boss 2:** demo failed.
7. Contrast between symbol, board and background, the time until the next spin, and how our own mascots, reels and layers look in motion.
8. Blank rows in stored strips, either empty moves or failed drawings, not checked: tongue-game win tiers (f_bigwins_loop, f_bigwins_outro); tongue-game act (slice_active_long, slice_disolve); bank-basher-2 win tiers (f_bigwins_outro); bank-basher-2 reelhouse (rh_shake); samurai-dogs-2 win tiers (win_intro, win_idle, win_outro).
9. Hard Hat Havoc's animation names are scrambled, so what triggers each of its 24 mascot moves is unknown.
