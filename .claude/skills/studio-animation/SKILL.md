---
name: studio-animation
description: Animate any 2D game character the way big studios do (draw for the rig, rig, act it on video, capture, push, polish, review), with open-source replacements - Rigby2D editor/CLI, acting videos (Google Flow or your own phone), MediaPipe tracking, Rigby2D's mocap solver. Use for every mascot idle, win, bonus move, and any character or symbol that moves. Replaces writing motion as maths in code.
---

# Studio animation: the traditional pipeline, step by step, with open tools

All paths are relative to the kit folder. Run every command from the kit folder in PowerShell. Put your own work in `work/<character>/`.

Background reading (in `library/mascot/`):
- `HOW-STUDIOS-ANIMATE.md`: how studios work.
- `PIPELINE-REPLACEMENT.md`: all 22 steps, and what replaces each one.
- `HOW-WE-MADE-HER.md`: the order that finally worked for us.

The notes use **Bun** as the worked example: a fat, lazy, smug rabbit boss holding a paint roller, the first character proven through this pipeline (19 December 2026).

**The one rule that changed everything:** motion comes from a **performance** (an acted video), never from formulas. The animator's job is then to **push** it into cartoon and **polish** it. Formulas are only for small layers on top: breath, springs.

## 0. Tools (installed by `setup.ps1`, paths in `kit.json`)
| Tool | Command | What for |
|---|---|---|
| Rigby2D editor 0.6.2 | `vendor\Rigby2D.exe` | Hand-polish in the GUI, GPU render |
| Rigby2D command line | `node tools/rigby.mjs <command>` | `autorig`, `render`, `validate`, `call <tool>` (70 tools: `node tools/rigby.mjs tools`) |
| MediaPipe Pose + `pose_landmarker_full.task` | `.venv\Scripts\python tools/anim/track.py` | The same tracker the Rigby2D editor uses |
| Kit glue | `tools/anim/` | `make_psd.mjs`, `track.py`, `apply_mocap.mjs`, `push.mjs`, `cartoon.py` |
| Image tool | `.venv\Scripts\python tools/codex_img.py` | Every drawing (see the `image-cli` skill) |
| Google Flow (optional) | flow.google.com in a browser | Acting reference videos |

`tools/rigby.mjs` points the command line at the editor, so renders use the GPU. Use `.venv\Scripts\python` for every Python tool (setup made that environment). If Node is not on PATH, set `node_dir` in `kit.json`.

## 1. Pre-production (art director): before any drawing
1. **Read the baselines first:**
   - `library/mascot/ANIMATION-PLANNING-BASELINE.md`: how moves are decided (12-step plan, Laban profile, do/don't, 9 gates, move card);
   - `RIG-ART-RESEARCH.md`: how rig-ready art is made, every tool;
   - `FACE-RIG-RESEARCH.md`: studio face kits.
   Fill a move card for every move before keying.
2. **Study 5-8 top games.** Play their free demos, screen-record the mascot, and measure:
   - how long the loop is;
   - which parts move;
   - how often the body is nearly still (top mascots: under 5% of the time).
   Learn from them; never copy their characters, art or files.
3. **Ideate gags, not chores** (`MOVE-IDEATION.md`; the baseline wins where they disagree):
   - start from the character's attitude, prop and the game board;
   - pick a gag shape (show-off, reversal, escalation, topper, take, prop transformation, cartoon physics, slow burn);
   - pass its 9 gates.
   "Scratching the belly" was rejected as a chore: no body-part chores.
4. Write the **acting brief**: attitude in one word, the prop, the beats with seconds. Example for a gunslinger twirl: 0-0.3 s antic, 0.3-0.6 s flick up, 0.6-1.4 s spins, 1.4-1.8 s catch, then hold and settle.
5. Read `CARTOON-ANIMATION-RULES.md`: cartoon vs anime vs realistic, plus the numbered rules. Video is **reference only**. The final motion must be cartoon-timed.
6. One loop first. Then win, then big win. Nothing else until the loop holds up beside a top game.

## 2. Character art (concept artist, then illustrator)
- Start from `library/mascot/template/MASCOT-TEMPLATE.md` (character card, briefs, piece list, measured motion numbers, gates).
- A master drawing locked by the art director. Full body, puppet-friendly pose: limbs clear of the body, joints neutral.
- **Draw for the rig, do not cut after.** Every moving part is its own whole drawing, made with the image tool and `template/parts-brief.txt`:
  - round ends at elbows and shoulders, and extra overlap where parts meet;
  - covered parts painted in.
  - On Bun, a code-split test arm opened a white notch at the shoulder the moment the arm moved. Only drawn pieces pass.
- Face: see `FACE-RIG-RESEARCH.md` (plate with cut eye holes, pupils behind, drawn lid and mouth swap sets, whole state sets).
- **What to use when:**

| Situation | Use |
|---|---|
| New character | Image tool, one brief per part, with a marked guide sheet |
| First test on a locked master | Qwen-Image-Layered (Apache-2.0) + See-through drafts, then paste master pixels back, repair only hidden areas (`RIG-ART-RESEARCH.md` section 4) |
| Finished single picture to split | See-through (free, Apache-2.0, anime-trained): 8 GB+ GPU or its web demo, then repaint what it misses |
| Paid options | Live2D Material Separation plugin: needs Cubism PRO + Photoshop, semi-automatic. anysplit: no hidden fill. Not worth buying yet |

## 3. Rig (rigger)
1. Pack the full-canvas part PNGs into a PSD, bottom layer first, with layer names AutoRig understands: `body`, `head`, `arm_r` (a whole arm), `upperarm_l`, `forearm_l`, `hand_r`, `ear_l`, `tail`, `brow_l`, `pupil_l`, `mouth`.
   `node tools/anim/make_psd.mjs work/hero/layers.json work/hero/hero.psd` (copy `tools/anim/examples/layers.json` and list your parts).
2. `node tools/rigby.mjs autorig work/hero/hero.psd --dry-run`: every layer must be found by name. Rename the leftovers.
3. `node tools/rigby.mjs autorig work/hero/hero.psd --out work/hero/hero.rigby --force`
   - Bun: 21 bones, IK on both hands.
   - Props and other unknown layers ride the nearest bone. Re-parent them to the hand that holds them.
4. Sides follow the actor. The arm nearest the camera on the side the character faces is the actor's same arm.
5. Springs on soft parts: put the JSON in a file and use `node tools/rigby.mjs call add_constraint --args-file physics.json` (example: `tools/anim/examples/physics.json`). PowerShell mangles inline JSON. JSON files must be saved without a BOM.
   Bun's ears and tail: `rotate 1, inertia 0.6, strength 110, damping 0.9, mass 1.6`.
6. Check the joints by rotating each bone in the editor. Fix weights with `auto_weight` / `smooth_weights`.
7. More on every Rigby2D feature: `library/mascot/RIGBY2D-PLAYBOOK.md`.

## 4. Acting reference (the animator films themselves; we use video)
- **Google Flow:** new project, **Video**, **9:16**, 8 s.
- Prompt recipe:
  - "Animation acting reference, locked-off static camera, no cuts, full body head to feet, plain light grey backdrop";
  - an actor with the character's build and the **same prop in the same hand**;
  - a three-quarter view **turned the same way as the character**;
  - the beats with seconds;
  - "settles back into exactly the starting pose" so it loops;
  - "feet stay planted".
- A **stylised 3D cartoon actor acts better** than a realistic one: bigger slump, clearer beats.
- Download the clip from Flow into `work/<character>/ref/`.
- Other sources:
  - your own phone video (side the character faces, head to feet, still camera);
  - Rokoko free moves (commercial OK);
  - Kimodo text-to-motion (needs a strong GPU).
  - Never the Bandai Namco motion set: non-commercial licence.

## 5. Capture (blocking + splining in one step)
```
.venv\Scripts\python tools/anim/track.py ref.mp4 ref.track.json 24
node tools/anim/apply_mocap.mjs hero.rigby ref.track.json hero_idle.rigby idle map.json opt.json
```
- `map.json` turns off parts that must not follow the actor, for example the arm holding a prop on the shoulder: `{"upperarm_r": null, "forearm_r": null, "hand_r": null}` (`tools/anim/examples/map.json`).
- `opt.json` for a standing idle with legless art: `{"rootMotion": false, "lockFeet": false, "scale": 1.2}`. Scale = character torso length over the actor's torso length in pixels.
- The result is curved keys that stay editable (Bun: 44 kept of 768). The solver keeps the rig's proportions, fills gaps and fixes left/right swaps.
- Limits:
  - hands, fingers and face are not tracked;
  - depth is a guess;
  - a far arm reaching across the body needs its draw order checked.

## 6a. Cartoon keying (default for gags, props and anything fast): `tools/anim/cartoon.py`
- Video and capture give **reference**: poses, arcs and beat times. A cartoon is keyed **pose to pose**.
- Each channel is a `Track([(t, extreme, opts), ...])`. It adds the rules by itself:
  - anticipation;
  - an accelerating snap;
  - an overshoot with one bounce, and holds;
  - `lag=` for overlap.
- Options:
  - `ease='smooth'` for drifts and moving holds;
  - `ease='linear'` for spins and flights;
  - `antic=0` when the previous key is already the wind-up.
- Sample the tracks at 30 fps and write them as keys with `node tools/rigby.mjs call set_bone_key` / `batch_edit`, or as a script for `node tools/rigby.mjs run` (timing templates: `tools/rigby-templates/templates.py`).
- Prop-in-hand rules learned on Bun's boomerang gag:
  - key the **prop's angle on screen** and subtract the arm's turn, or the shoulder and elbow swing the prop wildly;
  - spin a thrown prop round its middle;
  - stop the spin before it reaches the head;
  - glide it in behind the head on the back slot;
  - never move the fist across the face.
- Render a move whose prop flies far at 3072x4608, then crop. Rigby frames the whole flight, so the character renders tiny.

## 6. Push + polish (the animator's pass): this is where it becomes a cartoon
`node tools/anim/push.mjs in.rigby out.rigby <anim> push.json` (Bun's working file: `tools/anim/examples/push.json`)
- **Push:** captured human motion is too small for a cartoon. Multiply rotations around the first pose, for example head x1.8. Leave hand-contact chains (a hand resting on the belly) at x1 or the hand leaves the body.
- **Layer** what the capture can't give, keyed on the beats of the video:
  - breath as hip scale (+3%);
  - lean and slump on the chest (Bun: +4° into the scratch, -1.8° on the exhale);
  - springs on the ears and tail.
- Face: blinks, brow lift on the satisfied beat, mouth from the face kit, on the beats of the video.
- Props: an IK target pinned to the prop, so the hand never slips off it.
- **Close the loop:** `"closeLoop": 0.8` in `push.json`. The actor never ends exactly where they began, so every timeline eases back to its first key over the last 0.8 s. Without it, `lint_animations` flags a loop seam.

## 6b. The 12 Disney principles, applied in Rigby2D: check every move against all 12
Sources:
- Thomas & Johnston, *The Illusion of Life*;
- Lasseter, SIGGRAPH 1987;
- the full planning method: `library/mascot/ANIMATION-PLANNING-BASELINE.md`.

Timing numbers are in `CARTOON-ANIMATION-RULES.md`.

| # | Principle | How we do it in Rigby2D / the kit | Check before review |
|---|---|---|---|
| 1 | **Squash and stretch** | Bone scale keys (`a.scale`); deform keys on belly/cheek meshes; keep volume, so scaleX × scaleY ≈ 1 | Area of the squashed part stays within ±5% |
| 2 | **Anticipation** | `Track(... antic=0.25..0.5)`: a move the opposite way first, 1/4–1/2 of the action, 4–8 frames; eyes/brows lead by 2–4 frames | Every big action has a wind-up you can see |
| 3 | **Staging** | One action at a time; pose faces the board; nothing covers the board during play; key poses read at phone size | Silhouette test: fill the key frames black, still readable |
| 4 | **Straight ahead vs pose to pose** | Body, head, arms: pose to pose (`cartoon.py` keys). Ears, tail, belly, prop tips: straight ahead via physics constraints (springs) | No body part animated with a sine wave |
| 5 | **Follow through and overlap** | `lag=` on child tracks; physics constraints on ears/tail/belly; parts stop on different frames | After a stop, at least 2 parts settle 2–6 frames later |
| 6 | **Slow in, slow out** | Bezier curve keys; holds are moving holds (`ease='smooth'`, 1–3% drift); snaps use fast-in, ease-out | No linear keys except spins and flights |
| 7 | **Arcs** | Hands and props move by turning joints or IK on curved paths, never in a straight line; check with Rigby2D onion skin | Plot the hand/prop path: it curves |
| 8 | **Secondary action** | Blink, ear flick, belly jiggle, whisker twitch that support the main action, smaller and later than it | It never competes with the main action |
| 9 | **Timing** | 30 fps; antic 4–8 f, snap 2–6 f, hold 6–24 f; slow-slow-FAST-hold contrast | No two beats with the same length in a row |
| 10 | **Exaggeration** | `push.mjs` multipliers (head ×1.5–2) on capture; keys pushed past the video; takes (squash, stretch, hold, settle) | Key poses are bigger than the reference video |
| 11 | **Solid drawing** (in cut-out) | No part turned past what its drawing allows (about ±30°, more needs a swap drawing); joints stay closed; 3/4 view kept | Close-ups at the most bent frame: no notch, gap or line across a joint |
| 12 | **Appeal** | A clear attitude (Bun: lazy heavy/sustained at rest, sudden/direct when he acts); asymmetric poses; clear silhouette | Side by side with a top game: the attitude reads with the sound off |

Run this table as a checklist on every move. Write pass or fail for each line in the move card, and fix any fail before anyone else sees it.

## 7. Review gates (lead animator + art director): nothing is shown before all pass
1. Render: `node tools/rigby.mjs render out.rigby --animation <a> --out r.webm --width 720 --height 1280 --fps 24 --background "#d8d8d8"`. Convert with ffmpeg if you need MP4: `ffmpeg -i r.webm r.mp4`.
2. Side by side with the actor: `ffmpeg -i ref.mp4 -i r.mp4 -filter_complex "[0:v]scale=-2:1280[a];[1:v]scale=-2:1280[b];[a][b]hstack" side_by_side.mp4`, plus a contact sheet. Same beats, same arcs.
3. Close-ups of every joint at the most bent frame: no notches, no seams, no lines across joints, props in the hand.
4. Loop seam, and pops between frames: `node tools/rigby.mjs call lint_animations --args-file lint.json` (`tools/anim/examples/lint.json`).
5. Beside a top game at the same size, moving: body nearly still under 5% of the time, a clear attitude, a readable silhouette.
6. Only then show it: the side-by-side video and a short plain list of the flaws left.

## 8. Ship
- Export the skeleton JSON and atlas from `.rigby`: `node tools/rigby.mjs export ...` or the editor's export.
- In a web game use the Rigby2D runtime for PixiJS or Phaser (from the Rigby2D releases page). If rig meshes tear when slots appear, hide or reorder, turn off batching in the Pixi runtime.
- Then check it in the game at real size on a phone.

## Never
- Swap whole drawings.
- Write the motion of a body as formulas.
- Accept a code-split piece.
- Show anyone before the gates pass.
- Use other studios' art, rigs or animation files.
- Light or shade the art, unless you changed the style rule (`library/style-rule.txt`).
