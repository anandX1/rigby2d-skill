# Mascot template: start every new mascot here

**Read first: [how we made our first good mascot](../HOW-WE-MADE-HER.md)**, the order that finally looked like a big studio's: study, one-line character, stance guides, our own blueprint, make it move, then let the image tool trace.

**Blueprint second:** draw the exact lines ourselves, make the puppet move, only then let the image tool trace it.

**Pose first:** [how top mascots stand and stay consistent](../POSE-STUDY.md). Right side, turned to the board, both feet planted, prop in a fixed hand, same pose for every reaction.

Made from 15 top mascots taken apart and 13 measured part by part (17 December 2026).
Look first: play 10-15 top slot demos and screen-record their mascots. Never copy their character, art or files.

## The idea in one line
**One body, one attitude, one prop, one loop that never stops.** A little story lives inside the loop. No swapped drawings.

## 1. Choose the character (10 minutes)
Fill in this card. If a line is hard to fill, the idea is weak.

| Line | Rule | Examples |
|---|---|---|
| Who, in five words | Anyone gets it at once | mad rat doctor, lazy vampire cat, angry cashier |
| Attitude | One, seen in a second | lazy, smug, mad, greedy, tired, proud |
| Prop | One big one that tells the job | sword, sack, scanner, burger, cane |
| Black shape | Nameable with no colours | round sack, long tail, tall hair, huge fist |
| Loose bits | 2-4 soft things that swing | hat, beard, tail, scarf, earrings, paper strip |
| Loop story | Tease, small fail, recover | tosses the sword, sips, burps, catches it |
| Link to the maths | What they do when it pays | gets fatter each win, squirts the syringe, pulls out a cookie |

Nearest model to learn from: woman, Sugar Nana. Animal, Lazy Vampire or Dr Cheddar. Loud man, XXXL or Fat Streamer. Hero, Super Team. Cute, Santa Paws. Very simple, Ganja Snail.

## 2. Draw the master
Use [master-brief.txt](master-brief.txt). Four rolls, three different ideas. Throw out any that fails one line:
- [ ] Full body, feet or base planted, weight on one side, leaning
- [ ] Big head: about a third of the height for a cartoon, a quarter for a hero
- [ ] Thick clean outline, one flat colour per area, large plain areas, **no shading, shine or glow** ([rule](../../style-rule.txt))
- [ ] No hatching, no loose hair strands, no tiny texture, no text
- [ ] Arms clear of the body, hands simple, prop clear of the face
- [ ] Reads as a black shape at 120 px high
- [ ] Does not look like a known character or another game's mascot
- [ ] No AI tells: extra fingers, melted jewellery, unmatched eyes, lines that go nowhere

The art director picks one. Then it is locked.

## 3. Cut it into 25-35 pieces
Use [parts-brief.txt](parts-brief.txt). Standard list:

| Group | Pieces |
|---|---|
| Body | lower body with legs and feet, chest, neck |
| Head | **blank face plate**, hair in front, hair behind, ears, hat |
| Face on top | 2 eye whites, 2 pupils, 2 upper lids, 2 brows, 3-4 mouths, nose or glasses |
| Each arm | upper arm, forearm, hand (2 hand shapes at most) |
| Loose bits | each on its own: scarf, earrings, tail, apron hem, strap |
| Prop | 1-2 pieces |
| Ground | nothing: the game draws the shadow |

Covered parts are painted too: shoulder under the sleeve, the inside of the sleeve, the neck under the chin, the hair behind the head.

### Four piece rules (19 December 2026, learned on Bun the rabbit)
1. **Proportion.** The image tool drifts in size and place. Every piece brief gives canvas coordinates for the joints (shoulder, elbow, wrist, neck) and the locked master as image 1, so the piece lines up when stacked.
2. **Missing parts.** It leaves out what it is not told about. Name every part a piece must have, including the hidden stretch (the upper arm behind the belly, the ear base under the head).
3. **Outline only on the outside of the joined limb.** The tool closes an outline round every shape. A limb made of parts that join (upper arm + elbow + forearm, neck into chest, ear into head) must be drawn as ONE shape: no line across the elbow, no line where the forearm meets the upper arm, so it reads as one arm, not two pieces stuck together. Write it in the brief: "one continuous arm, a single outline round the outside only, NO line across or inside the elbow". Lines are wanted only where two separate objects meet (glove cuff on the arm, apron over the belly, fist over the handle).
4. **Face in layers, never one drawing.** Image tool draws: a flat face plate (head, nose, cheeks; eye sockets as plain white shapes; no pupils, no lids, no brows, no mouth), the two brows as their own pieces, and a set of mouths each drawn alone on the same canvas. Code draws: the pupils (moving inside the white sockets) and the lids (fur-coloured, clipped to the socket, a lid line at the edge), so blinks, looks and half-lids are free and exact. Mouths need thought for smooth talk: enough shapes for in-betweens (closed, small open, open, wide, O, chomp, sneer), changed on the beat with the muzzle and jaw squashing a little, never a hard jump between two far-apart shapes.

## 4. Move it: the measured numbers
Short calm loops in the top games. Turn is the full swing from one side to the other.

| Part | Turn | Slide, % of height | When |
|---|---|---|---|
| Feet | 0 | 0 | never |
| Hips, belly | 1-3° | 0.5-1.5 | leads |
| Chest | 1-4° | 0.5-1.5 | a touch later |
| Head | 3-8° (loud character 12-25°) | 1.5-3 | later |
| Upper arms | 2-9° | 1-2 | with the chest, then late |
| Hands and prop | 4-19° | 2-4 | later still |
| Hair, ears, tail, earrings | 8-17° | 1.5-4.5 | last |

**The rule: each step outward swings more and arrives later.** Body small, hands medium, loose bits big.
- Beat: one sway every 3-4 s. Lazy characters 4-5 s, hyper ones 1.6-2.7 s.
- Whole loop: 3-4 s plain, or 8-15 s with one small story in it.
- Blink every 2-4 s, 0.12 s long. The eyes lead a look, the head follows 0.1 s later.
- In the story the arm may swing 100-200° and the body still only leans.

Key the idle pose to pose from an acted video (see `.claude/skills/studio-animation`), using these numbers as targets.

## 5. Only three states
| State | Length | What |
|---|---|---|
| Idle | 8-15 s loop | the sway plus one story |
| Win | 1.5-2.5 s | same body, bigger: crouch 0.15 s, pop up 0.2 s, settle |
| Big win | 3-5 s | prop does its party trick, then back to idle |

All start and end on the idle's first frame. Nothing sad on a loss: she just carries on.

## 6. Gates before anyone says "ready"
- [ ] Body nearly still less than 5% of the time
- [ ] Loop has no jump at the join
- [ ] No holes at shoulders, elbows, neck (check on bright green)
- [ ] Beside two top mascots, same size, moving: ours does not look like the cheap one
- [ ] Runs at 60 fps on a mid phone, under 1.5 MB
- [ ] Symbols and mascot share one style

## 7. Commands
```
python tools/codex_img.py --brief library/mascot/template/master-brief.txt --out work/hero/master --ref <your refs>
```
Rig and animate: `.claude/skills/studio-animation/SKILL.md`. Study 2-3 new games each time.

## Filled example: a printer woman (proposal)
Cheeky 1950s printer woman · smug · giant ink roller over her shoulder · black shape: tall hair bun and roller ·
loose bits: bun, scarf knot, earrings, apron · story: tosses the roller, blows a gum bubble, it pops, catches the roller ·
link: ink splats on her apron when it pays.
