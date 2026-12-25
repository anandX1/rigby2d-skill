# Craft: how good studios make slots move and sound

25 December 2026. Numbers in brackets like (C29) point to `claims.csv`, which points to `sources.csv`. Pass marks are in [CHECKLISTS.md](CHECKLISTS.md).

This file adds to our own guides and does not repeat them: [how studios animate](../../../mascot/HOW-STUDIOS-ANIMATE.md), [Rigby2D playbook](../../../mascot/RIGBY2D-PLAYBOOK.md), [Spine study](../../../mascot/SPINE-STUDY.md), [cartoon rules](../../../mascot/CARTOON-ANIMATION-RULES.md), [slot sound research](../../../sound/SLOT-SOUND-RESEARCH.md).

**How sure are we?** MEASURED means we counted it in files that free demos load. SOURCE means professionals say or teach it. OPINION is ours. Most professional voices here are single interviews. We found no public slot test task, no hours per symbol, and no reviewer explaining a mark.

## The short answer

1. Good studios do not add more. They put movement in the right places: much in the top symbols, little in the low ones, one strong hit at a time.
2. In the field, a cheap symbol and a rich symbol win for the same time, about 1 second. The rich one moves 2 to 3 times as many parts (C33).
3. A hit feels heavy because of the order: warning, short pause, contact, freeze, sound at the same instant, fast peak, calm settle (C43, C44, C61).
4. Our keys and curves are now like theirs (C21). The gap left is posing, weight, contact and sound arriving on time. Those are choices, not tools (C14).
5. More effects will not save a weak pose. In a test with 3,018 players, no effects and extreme effects both made the game less enjoyable (C45, read second hand).

---

## 1. The production chain

| Step | Who does it in a studio | Time found | What good teams do |
|---|---|---|---|
| Brief and state list | producer, art director | a clear brief of 2-3 hours is said to save 1-2 weeks | Every state is listed before drawing. 12 symbols with 4 states is 48 items (C10) |
| Whole-screen rough | one artist | not published | Colour, light and dark, and importance are fixed on the full screen first (C08) |
| Key art and symbols | 2D artists | about 10 still symbols: 2-3 weeks | Top symbols first, checked at phone size (C42) |
| Cutting | artist with animator | cut and rig one character: about 8 h | Covered parts are drawn. The animator says early what will not bend (C09, C25) |
| Symbol animation | Spine animator | symbols with idle and win: 4-6 weeks | One symbol is finished in every state before the rest start (C10) |
| Character animation | Spine animator | 3-8 h per simple move; one set of five directions: 20 h | Poses approved before motion (C16) |
| Effects | effects artist | not published for slots | Made after the motion, sized by importance (C54) |
| Assembly | technical artist, developer | not published | Triggers, names, start/loop/end clips agreed first |
| Music and sound | audio studio | 3-4 weeks; extremes 1 and 9+ | Music first, then loose sounds, then sounds tied to animation, judged in the running game (C67) |
| Last pass | senior animator, art director | "last 10%" | Overlap on hair and fingers, depth, clean curves, one person makes it all match (C11) |

Whole game: 8-12 weeks for a focused slot, 14-20 for a rich one, and one case of a month with one developer, two artists and one animator (C02, C04). These come from vendors who sell the work, so treat them as rough. Animation takes 30-40% of art hours (C03).

**Where quality is won**
- At the rough screen. Three art leads make their big decisions there (C08).
- In the poses. An animation is only as good as its poses (C16).
- In the last pass, when the main move already works (C11).

**Where it is lost**
- Vague brief, changed concept, no style guide, late speed work (C12).
- Every symbol treated the same, so lows feel as rich as highs (C39).
- Judging in the editor, never on a phone (C42).
- The still picture and the rig's rest pose do not match, so the symbol jumps when it starts (C41).

**What adverts ask for:** timing, visual feedback, phone performance, exact state names, a portfolio (C13). Usual states: idle, landing, win, anticipation, exit.

### A version two people can run

1. **One page first.** List every symbol and mascot state, its length, its trigger and its importance from 1 to 5.
2. **Rough the whole screen** in grey. Shrink it to phone width, blur it, and check that the eye goes to the board, then the mascot.
3. **Make one benchmark set complete:** one low, one top symbol, the scatter, one mascot move, one win, with sound. Do not start the others until this passes beside a real top game.
4. **Key poses as stills.** Show three to five poses in a row. Fix here, where a change is cheap.
5. **Block in steps** (no easing) until the timing is right, then ease.
6. **Add sound at the contact frame** before adding effects.
7. **Effects, then the last pass** on small parts.
8. **Phone test** on a cheap phone, sound on, 15 minutes.

---

## 2. Characters

### Posing
- Act the move yourself, then choose the key poses, then test each as a black shape (C16). One lead at Pragmatic puts it this way: ["tools don't create personality, choices do"](https://igamity.com/talks/tamal-chakroborty).
- Break the mirror. Hips and shoulders tilt opposite ways, arms do different things, weight sits on one foot (C17).
- One viewing angle is enough. A very small team warped one drawing to match a rough sketch of each pose, and pushed the poses until they read on a phone (C26).

### Timing and weight
- A bigger move needs a longer wind-up (C15).
- Fast means few frames. Use one smear frame, then hold the end pose (C55).
- Weight shifts first: hips, then limbs, then head, then face (C18). When everything starts on one frame it looks like a paper doll.
- Small parts follow 2-4 frames later (our own cartoon rules, 24 frames a second).
- The strong pose is held while the audience reads it. No reliable public number exists for how long a comic hold should be. Our own rule stands: 1-2 seconds before the punch line, tested by eye.

### Faces
- Brows start the change, eyes go with them, the mouth follows (C24).
- Blink: lids down in 3-5 frames, a short hold, up in 2-4. The upper lid does about 80% of the travel (C23). Our template (3, 4, 4) fits.
- Hide a blink inside a fast head turn.
- Deadpan needs one still thing. If brows, mouth, head and hands all move, there is no straight face left (OPINION).

### Loops that do not tire
- Drive the idle from the hips on a small sideways figure of eight, not up and down (C18).
- Vary it: something different every 3-6 loops, and never the same fidget twice in a row (C19).
- Too much moving wears the player out. Three slot professionals say so and a study points the same way (C63).

### What makes a cut-out look cheap, and the cure

| Sign | Cure |
|---|---|
| Outline breaks at elbow and knee | Round, overlapping ends. Outline both sides where limbs cross. Fix the worst poses by hand (C25) |
| Holes behind a moving arm | Draw the covered part from the start (C25) |
| Parts turn like clock hands | Curves on the path, a bend in the mesh, a small delay down the chain |
| Feet slide or float | Feet pinned; the hip moves over the planted foot |
| Same hand in every pose | Draw 4-6 hands. Pros draw a new part when a pose needs it (C27) |
| Same speed all through | Slow start, fast middle, soft end |
| Face pasted on | Teeth and tongue sit under the face; lids, cheeks and brows move together |
| It stops dead | Main body stops, then ears, belly and cloth settle |

### Our own rigs beside theirs (MEASURED)

| | Eased share of moving keys | Usual gap between keys |
|---|---|---|
| 14 hand-keyed demo games | 86% | 0.23 s |
| Bun | 71% | 0.13 s |
| Mr. Chuckles | 90% | 0.14 s |
| Butcher vs Glutton | 97% | 0.17 s |

Our earlier file says our moves are exported frame by frame. That is no longer true for these files (C21). Six of the 20 demo games are mostly dense straight keys, so key style alone decides nothing (C22).

---

## 3. Symbols

### Real lengths (1,332 clips, 46 games)

| Clip | Middle value | Middle half | 90% are under |
|---|---|---|---|
| Landing | 0.60 s | 0.50-0.67 | 0.83 |
| Win | 1.00 s | 0.83-1.33 | 1.50 |
| Idle | 2.0 s | 1.0-3.0 | 4.2 |
| Removal | 0.50 s | 0.40-0.60 | |

(C29-C32)

### How tiers are told apart

| | Low | High | Special |
|---|---|---|---|
| Win length | 1.02 s | 1.00 s | 1.06 s |
| Parts moving in the win | 7.5 | 16 | 19.5 |
| Games with a landing clip | 6 of 13 | 5 of 13 | 14 of 18 |
| Games with an idle clip | 4 of 13 | 4 of 13 | 14 of 18 |

(C33, C34. Only games whose file names give the tier. Code may add small moves we cannot see.)

So the landing belongs to the scatter, wild and bonus. A senior animator says the same: only special symbols should have one, and a low that feels richer than a high is a common failure (C35, C39).

### How far they stretch
- Landing: the most-scaled part reaches about 1.10 up and 0.89 down, and gets there 0.16 s in (C36).
- Win: about 1.21 up and 0.84 down, at 0.40 s (C37).
- This is one part, often the main object, not always the whole symbol.

### What stays still
- The low symbols, at rest and on landing.
- The symbol's outline and its place in the cell, so the board stays readable.
- Everything not in the win. Dim it a little rather than move it.
- The multiplier number, while it is being read.

### Building one, in order
1. Still picture. The rest pose of the rig must be the same picture, to the pixel (C41).
2. Pick the one feature that moves: jaw, eye, lid, flame.
3. Win at 1.0 s: warning 0.15 s, main move peaks near 0.4 s, settle by 1.0 s.
4. Effect on its own layer or its own rig, so the symbol stays light (C52).
5. Clips named the same for every symbol: `land`, `idle`, `win`, `out`.
6. Show the still picture at rest. Run the rig only while it moves (C40).

**Our gap:** every Butcher vs Glutton symbol win file is 1.6-1.73 s. Nine of ten field clips are under 1.50 (C38). Mr. Chuckles is closer: lows 0.9 s with 5-7 moving parts, highs 1.4 s with 13-22.

---

## 4. Effects

### The shape of a hit

| Beat | Length | What happens | Basis |
|---|---|---|---|
| Warning | 0.13-0.27 s | Pull back; a small dark or quiet moment | our playbook, C43 |
| Pause | 0.05-0.15 s | Everything holds. Music dips | C61, C70; length is OPINION |
| Strike | 1-2 frames | One smear | C55 |
| Contact | 1 frame | Biggest pose, brightest value, sound fires | C44 |
| Freeze | 0 for small wins, longer with force, then a cap | Both sides hold; the struck thing may shiver | C46 |
| Peak | inside the first quarter of the effect | Largest shape | C43 |
| Settle | 0.2-0.6 s | Debris falls, smoke thins, parts wobble once | C43 |

A study of 16 action games found the weak ones lacked a freeze, had sound that did not match, or had no planned camera (C44). Nobody has tested this on slots.

Freeze numbers: a fighting game holds about 8-15 frames at 60 a second for a solid hit and never lets it grow without limit (C46). Our starting table (OPINION): none under 10x, 3 frames from 10x, 6 from 50x, 10 from 100x, never above 12.

### Shape and colour
- One clear main shape, two or three middle ones, a few small bits (C43).
- Main shape is bright and solid. The rest is darker and softer.
- Pure white only on the contact frame.
- Hold the room muted so the hit is the most colourful thing on screen.
- Hand-painted shapes beat many see-through layers.

### Which method
- **Painted sheet:** smoke, fire, splashes. Usually up to 16 frames. 512 px for small effects, 1024 for large (C47).
- **A few painted sprites thrown by code:** chips, coins, drops. One studio cut an impact from 30 particles to 2 by painting them into a sheet (C48).
- **Bones:** rings, chains, anything with a clear shape.
- **Shader:** one simple job, such as a dissolve on exit. Never a stack of filters.
- **Image sequence of a whole symbol:** avoid (C56).

### Old phones
- Twice the size is four times the pixels (C49). Fill the sheet's square; do not leave empty space round the picture.
- Batches take up to 16 textures. Each change of blend mode breaks the batch, so put all glow parts together (C50).
- Rectangular masks are cheap. Picture masks and filters are dear (C50).
- In Spine rigs, clipping and path constraints cost most. Hide a part instead of making it see-through (C51).
- 16 frames of 512 px is a 2048 x 2048 sheet: about 16 MB in graphics memory. At 256 px it is 4 MB (arithmetic).
- No more than three full flashes in any second (C53).

---

## 5. Win moments

### What the field does (15 games)
- Win screen: 1.0 s in, 2.0 s loop, 0.5 s out (C58).
- 8 of 14 games use the same entry length at every level (C59).
- Levels grow by adding pieces. Fenrir goes 29, 33, 54, 71 moving parts. Waylanders goes 49, 80, 115, 158 (C60).
- Some files hold a change clip between levels, about 1 s each, so the sign upgrades instead of being replaced.
- A total-win card runs 1.2-2.7 s in, then waits, then 0.8-1.1 s out.

### How to build it
1. Hold everything for a moment. Two directors, one of animation and one of sound, both ask for the gap before the blow (C61).
2. One hit: sign and first number land together with the sound.
3. Start the count a moment later, not on the same frame (C62).
4. The count is short for small amounts and longer for big ones. It must be skippable.
5. When it crosses a level, change the sign and add pieces.
6. End pose, mascot reacts, everything calms.

Clips to make: `in`, `loop`, `up`, `out`, and a `fast` version of in and out for people who tap.

### Restraint
- At or below the price: no sound, no show. It is our rule, and a UK rule for all casino games since January 2025 (C64).
- Losses dressed as wins make players overrate how often they won, 24% against 15% (C65). We record this as a limit, never as a tool.
- As one art director says, ["If everything shines, nothing shines"](https://igamity.com/talks/maria-desislava-kasabova).

---

## 6. Sound

### What a game needs
- About 50-60 effects, says a sound lead with 250+ slots (C66). The live games we measured ship 9 to 92 files, so quality matters more than count.
- A small bought pack holds a 60 s base loop, a 30 s bonus loop, 10 effects and 30 s of win tunes, at a list price of $2,997 (C07).

### How it is made
1. Music first. It sets the key and the colour.
2. Loose sounds: buttons, reels, ambience.
3. Sounds tied to animation, last, placed on the contact frame in the running game (C67).
4. Tune the effects to the key of the song (C81).

### Building one big hit
Four layers (C69):
- **Weight:** a real thud or door slam.
- **Whoosh:** the air before it.
- **Chime or crack:** the part a phone speaker can play.
- **Theme:** the thing only our game has, such as a cleaver or a puppet string.

Some studios stack 10-20 small pieces for one effect (C68).

### Comic sound is the opposite
- One clean real sound. Do not stack it.
- Pitch and rhythm make the joke. Change pitch a little; too much kills it.
- Leave a gap before the punch line. The loudest accent comes last.
- Do not put a cartoon sound on every move. A serious sound on a silly act is funnier (C68).
- Burps and similar are tucked under the main sound (C82).

So: **wins are stacked, jokes are single.**

### Levels
- Phone target: -18 LUFS over a long session. One big publisher uses -16 (C72). Peaks at or under -1 dBTP.
- Everyday to biggest sound: 13-25 dB apart in live games (C73).
- Test on a phone speaker, earbuds, headphones and a laptop. Small speakers push the highs, and highs tire the ear.
- Three takes for any sound heard often. Never the same take twice in a row.

### Arriving on time
- People notice sound 45 ms early or 125 ms late (C74). Broadcast figures, not games, but a good outer limit.
- Android phones add 12-150 ms on their own (C76). So fire at contact or up to 40 ms before it, never after.
- On 24 December our live sounds came 7-15 seconds late (C75). Nothing else in this file matters until that is proven fixed on the live build.

### Loading
- First load: button, spin, reel stops, small wins, scatter landing. Then base music. Then bonus sets, before the bonus can start.
- Short sounds sit unpacked in memory. Long music streams, or only one song stays unpacked (C78).
- One minute of stereo music takes 21 MB unpacked. One second of mono takes 0.18 MB, so 50 one-second effects take about 9 MB (C77).
- Unlock sound on the first tap.
- Avoid live reverb on phones; bake the tail into the file (S49).

---

## 7. What looks made by AI, or cheap

No slot reviewer has said in public what looks AI-made to them (C88, English searches only). The signs below come from artists and art directors.

| Sign | Cure |
|---|---|
| Outlines bend, break or change thickness | Redraw the line by hand at final size. Check at 200% |
| Nonsense letters | Never let the image tool write. Set type ourselves |
| Same swirl or rivet repeated | Paint out two of every three |
| Objects that make no sense: straps to nowhere, six fingers | Name every part aloud; delete what has no name |
| Parts of one scene do not match | One locked master image as reference for every asset (C84) |
| Face, colour or gear drift between pictures | Compare side by side; fix colours to a named palette |
| Glossy, all lit, all detailed | One focal point. Order: shape, light and dark, colour, detail (C85) |
| Same "AI hero" face and pose | Start from our own sketch and a real person's acting (C85) |
| Two rendering styles in one game | One person does a last pass on all assets (C87) |
| Pretty still, dead in motion | Draw for the rig: separate parts, covered areas, clean edges |

Studios that use AI keep it at the start (angles, hand poses, mouth shapes) and repaint the result (C86).

---

## 8. What is missing

- **Why reviewers marked us down.** Tags only. Every link to our score is a guess (C89 is OPINION).
- **Hours per symbol** and real test tasks. Not public.
- **How long a comic hold lasts.** No good source with numbers.
- **On-screen timing.** We measured files, not play. Code may slow or cut them.
- **Tier counts** rest on 13-18 games with clear file names.
- **Slot tests** of freeze, camera or effect amount. None found; the evidence is from action games.
- **Pages that refused us** (403, removed, robot check): Audiokinetic, Animation Mentor, some adverts. We read only the search extract and say so in `sources.csv`.
- **The Riot effects guide** now opens the home page. We used a school's write-up.
- **Cost of our springs** on a cheap phone. Not tested.
