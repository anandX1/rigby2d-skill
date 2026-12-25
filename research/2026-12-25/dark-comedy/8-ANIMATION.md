# 8. Mascots, rigs and sprite sheets, taken apart

> **Correction, 25 December 2026, 04:17.** Hard Hat Havoc is called "clean" below, but it is not a success: 73% of its visits came on 1 and 2 December and about 10 people a day were left two weeks later. Use it for craft only. The mascot measurements are not affected.


25 December 2026. First round. Every clip we measured is in [animation.csv](animation.csv) (283 clips, 24 games). Strips and rig facts: `studio/library/research/raw/games/<studio>__<game>/sheets/` and, for our games, `cache/anim/ours/` (study only, never in git).

**Labels.** MEASURED: our count from the game's own rig files or from a public play-money demo. SOURCE: another file, linked. OPINION: our reading. Player numbers and ties come from [PROVEN-SET.md](PROVEN-SET.md) and [13-ADVANTAGE-AUDIT.md](13-ADVANTAGE-AUDIT.md).

## 1. Short answer

1. **No mascot measurement separates the big games from their weaker siblings.** Six studio pairs checked. Bones, pieces, springs, number of clips, size of movement and share of time still all point both ways. Tongue Game and Haunted Duels have no side mascot at all. (MEASURED, n = 6 pairs, so a small effect could be missed.)
2. **An idle that rests is normal.** Our idea that good mascots never stop is wrong. The middle game of 17 is still 63% of the time. Hard Hat Havoc, the clean game closest to our plan, is still 87%. Odin's Vault is still 100%.
3. **What the clean game does instead: many short answers.** Hard Hat Havoc's robot has 24 clips and 23 of them last 2 seconds or less. It fidgets, waits, smashes, points, strikes and turns into a bulldozer. (n = 1, released 24 November, too new to show that it holds players.)
4. **Our clearest gap is Bun.** 13 clips, 74 seconds of animation, and every clip has only **one** key pose. No clip moves the body more than 4.8% of its height from the first frame. He acts for 6 seconds without changing his outline.
5. **Movement size is not a gap for Chuckles, the Butcher or the Glutton.** Their biggest moves reach 25%, 27% and 20%. Their gaps are piece count, faces and drawing.

## 2. How it was measured

- H = the character's own height in the idle. Speed is the average movement of all visible pieces in % of H per second, 30 samples a second. Effects such as smoke and glow are left out where their names show them.
- **Still** = share of time under 3% H per second. **Key poses** = poses that differ by more than 6% H from every earlier one. **Reach** = furthest average distance from the first frame.
- **Limits.** Rig files only. Motion added by code (our Gullet slides, camera, Bun's lighting) is not counted. Key poses count big shapes, not small face acting. Our follow-through test gave 0 for almost everyone, so it proves nothing. In Hard Hat Havoc the names are scrambled, so its effects and face swaps could not be split off. Bun's face is moved by code, so it is not counted either.

## 3. The mascots, measured

Speed in % of H per second. "Best act" leaves out entering and leaving.

| Game | Group | Bones / pieces seen / springs | Clips, total seconds | Idle: length, still | Best act: length, key poses, reach |
|---|---|---|---|---|---|
| **Hard Hat Havoc** | clean | 106 / 22-43 / 0 | 24, 32 s | 2 s, 87% | 3.5 s, 9 poses, 43% (turns into a machine) |
| **Grease Monkey** | clean | 44 / 24 / 12 | 4, 7 s | 2 s, 63% | 2 s, 6 poses, 14% (throws a tool) |
| **Drop the Boss** | clean | no rig: 12 flat pictures and falling physics | none | none | a lost round is over in 1 to 3.5 s |
| Motherclucker | held players, cause unknown | 77 / 43 / 0 | 1, 8 s | 8.1 s, 28% | none, idle only |
| Ganja Snail | tied | 58 / 24-32 / 7 | 7, 32 s | 8 s, 5% | 7.6 s, 6 poses, 14% |
| Odin's Vault | tied | 329 / 60 / 54 | 4, 11 s | 4 s, 100% | 2.4 s, 1 pose, 3% |
| Lazy Vampire | tied | 157 / 41 / 44 | 2, 17 s | 13.1 s, 0% | the idle itself: 14 poses, 26% |
| Rack City Baddies | tied | 73 / 18-25 / 22 | 2, 3 s | 1.7 s, 84% | 1 s, 1 pose, 5% (throws money) |
| Midas Squares | normal for its studio | 217 / 58 / 37 | 3, 25 s | 13.7 s, 51% | 8.1 s, 3 poses, 7%, 22 face changes |
| Tongue Game, Haunted Duels | tied | no side mascot; the characters are symbols | | | symbol wins 1 to 1.2 s |
| Cattle Clash | weaker sibling | 59 / 24 / 23 | 6, 10 s | 2 s, 0% | 1.3 s, 14 poses, 31% (kick) |
| Toon Biker | weaker sibling | 161 / 50 / 11 | 2, 18 s | 11 s, 43% | 7.4 s, 29 poses (leaves the stage) |
| Samurai Dogs 2 | weaker sibling | 57 / 29-37 / 5 | 9, 44 s | 10 s, 100% | 4.9 s, 1 pose, 2% |
| Tiki Wiki Wild | weaker sibling | 89 and 115 / 44 and 73 / 0 | 3, 7 s | 4 s, 92% | none, idle only |
| PumpOween | weaker sibling | 51 / 35-42 / 0 | 5, 7 s | 3.3 s, 10% | 1 s, 6 poses, 16% (loses) |
| *Mr. Chuckles* | ours | 33 / 25 / 7 | 11, 31 s | 8 s, 49% | 2.8 s, 8 poses, 21% |
| *Bun (Missprint)* | ours | 50 / 12-21 / 8 | 13, 74 s | 4 s, 85% | 6.1 s, **1 pose**, 5% |
| *Butcher* | ours | 27 / **5** / 0 | 7, 15 s | 5 s, 71% | 3.5 s, 10 poses, 24% |
| *Glutton* | ours | 41 / 12 / 0 | 11, 20 s | 5 s, 48% | 2.6 s, 4 poses, 20% |

Also measured from the older list: Hot Tub, Retail Rampage, Fat Streamer's side man and Kaiju Crashout. The first two are still 100% of the idle.

## 4. What separates strong from weak

| Measure | Winner has more of it than its sibling | Verdict |
|---|---|---|
| Time moving in the idle | 1 of 3 pairs (Lazy Vampire). Cattle Clash moves more than Ganja Snail | Does not separate. It is studio style |
| Bones and pieces | 1 of 3 (Odin's Vault) | Does not separate |
| Springs | 2 of 3, which chance can give. Cattle Clash has 23, Ganja Snail 7. Hard Hat Havoc has none | Does not separate |
| Key poses and reach of the best act | 0 of 3 clear | Does not separate |
| Having a side mascot at all | 0 of 6. Two winners have none while one of their siblings has one | Does not separate |
| Number of different answers to game events | 2 more, 2 equal, 2 fewer, of 6 | Does not separate. But see below |

Pairs: Ganja Snail and Cattle Clash, Lazy Vampire and Toon Biker, Odin's Vault and Tiki Wiki Wild (both sides have a mascot), plus Tongue Game and Clock, Bank Basher 2 and Samurai Dogs 2, Haunted Duels and PumpOween.

**Two weaker games teach more than the winners (numbers MEASURED, reasons OPINION):**
- **Samurai Dogs 2:** nine clips, six of them for win levels and up to 7.2 s long, but the body never moves more than 2.4% of H on average. Answers nobody can see.
- **Cattle Clash:** a strong kick, copied into three rooms. One joke, no second idea. Ganja Snail has bait, smoking and two different main acts.

**What winner and sibling share, so it is house style (MEASURED, 8 mascots):** Donut gives each mascot an "activate" clip for the board event (3 of 3). Paperclip gives each an idle of 11 to 14 seconds (3 of 3). Valkyrie keeps them almost still (2 of 2).

## 5. Notes game by game

**Hard Hat Havoc (clean).** Robot at the left of the board, on screen in all 21 of our play pictures. MEASURED from the strips:
- One 2 s breathing loop with a puff of steam. Six fidgets of 1.3 to 2 s.
- Two waits built in three parts: start 0.5-0.6 s, loop 0.8-1.2 s, end 0.5-0.6 s. So a wait can last as long as the reels need.
- Crushes rubble in his hands, 1.5 s. We saw it in three spins, each time on a winning group, once on a first group of $0.80 in a $1.00 spin that ended above the bet. **For us:** wait until the total is above the price.
- Double arm pump 2 s, sideways strike 1.2 s with the hit at 0.3 s, point 1.3 s, falls apart and stands up again 2 s, becomes a bulldozer and returns 3.5 s.
- 19 of 24 clips end with their own "finished" signal; three of the other five are loops.
- Only 3 meshes and no springs: the strength is posing, not technique.

**Grease Monkey (clean).** Four clips. The mechanic throws his wrench at the board in two versions so the same event does not repeat, and catches it again. The throwing arm turns 162 degrees. The studio's Kaiju Crashout also has a reacting mascot (11 clips, up to 18% reach) and drew 11,173 players in 30 days, so no failed sibling was tested.

**Drop the Boss (clean).** One small flat figure, no skeleton. The joke is where he ends up. Timed in our demo: a giant eagle takes him 0.7 s after the bet; or he is sucked into the engine and comes out as confetti by 2 s. Losing is short and funny. It uses a real politician, we never do.

**Motherclucker.** A painted rooster with one 8 s loop that only sways (3.7% of H per second). No reaction to anything. It still held its players.

**Ganja Snail.** The body never leaves its place. Eyes, brows, mouth and hands do the work: 15 face changes in one act that goes roll, taste, grin, drop, sad, get it back. Sibling: no face picture changes.

**Odin's Vault.** A near statue. Feature clips move him 3% and swirl effects do the rest. Sibling: the same, without feature clips.

**Lazy Vampire.** Idle is a 13 s story: sword up, gone in a puff, sips wine, sword falls back. Sibling has an idle of similar length (11 s) with fewer poses (2 against 14).

## 6. Symbols (lengths, bones, pieces only)

| Game | Land | Win, low | Win, high | Specials | Build |
|---|---|---|---|---|---|
| Hard Hat Havoc | 0.5-0.6 s | 0.8 s | 1.0 s | 1.3 s | one rig each, 16-22 bones, 11-19 slots |
| Grease Monkey | 0.5 s, all | 1.5 s | 1.8 s, idle 1.3 s | 1.3 s | one shared rig, 88 bones, 164 slots |
| Ganja Snail | 0.7 s | 0.7 s | 0.7 s | 1.7 s | one simple rig, 19 bones |
| Tongue Game | 0.5 s, highs only | 1.2 s | 1.2 s | 1.5-1.9 s | shared rig, 358 bones |
| Lazy Vampire | 0.5 s, highs only | 0.8 s | 0.8 s | 1.3-2 s | shared rig, 474 bones |
| Odin's Vault | 0.5 s | 1 s | 0.8 s | 1-1.3 s | 12-27 bones each |
| Haunted Duels | 0.5 s | not checked | 1 s | 1 s, wait 1.3 s | highs 20-103 bones, grow to a full reel in 0.5-1 s |
| Siblings | 0.1-0.5 s | 0.7-1 s | 0.7-2 s | 1-2 s | same range |

Landing at 0.5 s and winning at 0.7 to 1.8 s is the market norm. Siblings do it too, so it is a basic, not an edge. Hard Hat Havoc names are scrambled: its columns are read from clip length.

## 7. Files: rig, frames or video

| Game | Pictures and rigs on disk | Character picture sheet | Frame-by-frame sets |
|---|---:|---|---|
| Hard Hat Havoc | 21.6 MB, 27 atlases | 9 pages near 1100 px, 5.0 MB | dust 20 frames at 30 per second |
| Grease Monkey | 12.3 MB, 7 atlases | 1 page, 3054x948, 0.2 MB | transition 45 frames, debris 20, explosion 17 at 30 |
| Motherclucker | 13.3 MB, 1 atlas | inside the shared 4096 px pages | background 95, sparks 62 |
| Ganja Snail | 12.1 MB, 23 atlases | 3844x1312, 1.0 MB | glow 31, speed lines 30 |
| Odin's Vault | 27.7 MB, 35 atlases | 1905x1540, 0.5 MB | fire 30, gems 21 at 19-30 |
| Lazy Vampire | 16.3 MB, 1 atlas | shared 4096 px pages | smoke 96, fire 40, water 40 |
| Haunted Duels | 25.3 MB, 33 atlases | per symbol | fog, fire, glow 30 frames at 30 |
| PumpOween (sibling) | 29.5 MB, 21 atlases | 4052x3540, 2.1 MB | fire 45, lava 45 |
| *Chuckles* | 5.1 MB, 12 atlases | **512x1024**, 0.6 MB | none |
| *Bun* | 14.1 MB with spare copies | 2048x4096, 1.3 MB as webp | none |
| *Butcher, Glutton* | 19.5 MB for the game | 2048x1024 each, 0.4-0.5 MB | scatter 8, soul fire 8 |

- **Almost everyone mixes two methods (MEASURED, 20 of 21 games with rigs):** the body is a bone rig; smoke, fire, dust, sparks and splashes are drawn frames **inside** the same rigs. Usual speed 19 to 30 a second (read in 7 games). Siblings too.
- **None of the 17 mascots is made of swapped whole drawings.**
- **Video** was found only for studio intros and loaders: Hard Hat Havoc 0.95 MB, Grease Monkey 0.3 MB, Candy Swipe 0.3 MB, Rack City 0.05 MB. Never for the mascot.

## 8. Our three games, bluntly

| | Movement size | Pose variety | Timing | Loose parts | Answers to results | Drawing |
|---|---|---|---|---|---|---|
| **Bun** | **Weak.** 5% at best | **Worst of all 21 mascots for its length** | Slow: acts of 6 to 8.6 s with one pose. The clean games use 1 to 3.5 s | Fine, 8 springs | Enough clips, all look alike | Clean and readable. Flat blocks of colour, little detail |
| **Chuckles** | Good, 21-25% | Good, 8 poses in the big win | The big win is over by 1.3 s of 2.8 s, then he only swings | Fine, 7 springs | Good, 11 clips | Face reads. Picture sheet is only 512x1024, with a head of 258x289 px: probably soft on a large screen |
| **Butcher** | Strong, 24-27% | Good, 10 poses in the kill | Good | None | Good, 7 clips | **5 pieces, no separate face.** Red on brown on red: the face is lost at game size |
| **Glutton** | Good, 20% | Fair, 4 | Good | None | Good, 11 clips | Only the jaw acts. Outline hardly changes in the feast |

MEASURED for the numbers, OPINION for the drawing column. No rigged mascot of ours has passed an Engine review yet ([4-ACTS.md](4-ACTS.md)), so "good" here means inside the range of published games, not approved.

**True gaps, in order:** 1. Bun's outline never changes. 2. The beasts have too few pieces to show a face or a hand. 3. Faces: 0 to 6 picture changes in a Chuckles or beast clip, 12 to 22 in the face-led ones (Ganja Snail, Midas Squares, Lazy Vampire). 4. Chuckles' picture sheet is small. **Not gaps:** idle rest, springs, number of clips.

## 9. Buildable specification for the next mascot

OPINION, built from the measured ranges. It gives us sound craft. It does not promise players.

**Body.** 30 to 45 visible pieces, 60 to 110 bones, 15 to 30 bent meshes (belly, sleeves, neck, hair), 7 to 12 springs (hair, cloth, chains), 4 IK chains (two feet, two hands). Separate brows, 2 to 3 lids, 6 mouths, 4 hand shapes. Limbs drawn on the body, one key prop drawn whole.

| Clip | Length | Key poses | Reach, % of H | Notes |
|---|---:|---:|---:|---|
| Breathe loop | 2 s | 1 | 1-3 | may rest |
| Fidgets, five | 1.3-2 s | 1-2 | 2-6 | random, never the same twice running |
| Idle story, one | 8-10 s | 5+ | 12+ | every 30-40 s, stops at once on a spin |
| Wait: start, loop, end | 0.5 + 1.0 + 0.5 s | 2 | 6-12 | only on a real waiting state from the book |
| Small win | 1.0-1.3 s | 3 | 8+ | only above the price paid |
| Good win | 1.5 s | 4 | 10+ | hit at 0.3-0.5 s |
| Big win | 2-2.8 s | 6+ | 15+ | new pose still arriving in the last third |
| Board strike, two versions | 1.2-2 s | 5+ | 14+ | prop leaves the hand, hit signal at 0.3-0.7 s |
| Bonus main act | 3.5 s | 9+ | 25-40 | the whole outline changes |
| Point at the board | 1.2 s | 2 | 6+ | |
| Enter, leave | 0.8 s, 1.2 s | | off stage | |

About 19 clips and 36 seconds. Hands travel 20-40% of H and turn 90-150 degrees. Peak speed 80-200% of H per second on wins. First clear change within 0.15 s of the event (Hard Hat Havoc and Grease Monkey both do this). Every clip ends in the rest pose and sends a "finished" signal.

**Atlas budget.** 3 to 5 million pixels, up to 1 MB as webp, characters drawn at twice the size they are shown. Motion file under 500 KB. One spare quality level for phones.

**Not in the rig.** Smoke, dust, fire, sparks, splashes: drawn frame sets, 16-30 frames at 30 a second, placed inside the rig. Studio intro and long scene changes: video under 1 MB. Mascot: never video, never whole-picture swaps.

**Gates before we say ready.** Black outlines of any reaction must be told apart by someone who has not seen the game. No reaction under 6% reach. No clip over 3 s with one key pose. Face readable at 160 px height. Side by side with Hard Hat Havoc, same size, moving.

## 10. Missing, not opened, could be luck

- **Haunted Duels and PumpOween pictures:** movement measured, but the pictures use a newer packing our tool cannot unpack, so their strips are blank. Fix: a newer Basis Universal reader.
- **Toon Biker:** movement measured, picture pages not captured. **Samurai Dogs 2:** strips drawn faulty, numbers fine.
- **Not reached:** Angry Balls, The Deep, Immortal, Dead Canyon, Five Horsemen, Gates of Destiny, Bouncy Skelly, Zephyrs Blessing. Hard Hat Havoc's sibling games were not measured either, so we cannot say its robot is the reason it did well.
- **No public demo:** Drop the Boss 2, Drop The Neta, Gym Rat. **Motherclucker's** demo did not start for us; its files came from another agent's capture. **Candy Swipe** seals its art in packed files we did not open.
- **Fat Streamer:** 45 of its clips measured, the rest stopped to save the laptop.
- **What sets off each clip** is seen in the demo for Hard Hat Havoc's crush and Drop the Boss only. For others it is read from names.
- **Could be luck:** every group is small (3 clean, 1 unexplained, 5 tied, 5 siblings with rigs). The clean games are winners picked afterwards.
