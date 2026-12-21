# The studio animation pipeline, step by step, and what replaces each step for us (19 December 2026)

Companion to [HOW-STUDIOS-ANIMATE.md](HOW-STUDIOS-ANIMATE.md). Research only; nothing installed or built yet.

## 1. Everything Spine does (what studio artists actually use)
**Rig (setup mode)**
- Bones in a tree. Each bone can turn off inheriting rotation, scale or reflection from its parent.
- Slots: draw order layers that hold pictures.
- Attachments:
  - region: a plain picture;
  - mesh: a picture that bends;
  - linked mesh: shares one mesh's shape;
  - bounding box: a tap area;
  - clipping: a mask;
  - path: a curve;
  - point: a marker, for example for a spark.
- Weights: how much each bone pulls each mesh point. There is an auto-weight tool, then hand painting.
- Constraints:
  - IK: a hand or foot follows a target;
  - transform: one bone copies another;
  - path: bones ride a curve;
  - physics: springs for hair, cloth, ears and belly;
  - slider (new in 4.3, May 2026): one value drives a whole animation.
- Skins: whole outfit or character swaps on one rig.
- Events, including sound events, fired at set times.
- Colour and tint keys, two-colour tint, and blend modes.
- Sequences: frame-by-frame pictures inside one slot. Used for fire and smoke.
- PSD import: the layered drawing comes in with every part in place. 4.3 keeps it in sync on re-import.

**Animate (animate mode)**
- Dopesheet: timing of every key.
- Graph editor: bezier ease curves per key. This is where motion stops looking robotic.
- Auto key.
- Pose tool: drag a hand and the whole arm follows.
- Ghosting (onion skin): past and future frames shown as tinted ghosts, to check arcs and spacing.
- Deform keys, to reshape a mesh by hand.
- Draw-order keys: an arm passes in front of the body.
- Attachment keys: swap a mouth or a hand.
- Audio on the timeline.

**In the game**
- Mixing between animations (cross-fades).
- Tracks layered on top of each other, for example a blink on top of the idle.
- Additive layers.
- Physics runs live.

## 2. Rigby2D already does almost all of this
Rigby2D is the free player we already use, and it also has an editor. Its repository was updated on 18 December 2026; licence Apache-2.0.

**Editor features that match Spine**
- Bones, slots, meshes and weights, with auto-weight and smooth-weight.
- IK, transform, path, physics and slider constraints.
- Skins, events, draw order.
- Graph editor, onion skin, a pose library and face controls.
- State machines.
- Opens and writes Spine 3.8, 4.2 and 4.3 files.

**Extras Spine does not have**
- **AutoRig:** a layered PSD in, a rigged character out. It finds parts by layer name, puts joints where the parts meet, makes the body a bending mesh, and adds IK to arms and legs.
- **Motion from video:** film a person and it tracks the body, pins the feet, keeps the character's own proportions, cuts the keys down to a few curved ones, and keys the draw order when an arm passes in front. It runs offline.
  - Limits: hands, fingers and face are not tracked, and one person at a time.
- **Retargeting:** reuse one character's animation on another.
- **Lip-sync from audio.**
- **AI connection (MCP), with 70 tools.** These include `autorig`, `set_bone_key` with bezier curves, `set_ik_target_key`, `auto_weight`, `bake_physics`, `save_pose`/`apply_pose`, `lip_sync`, `retarget_animation`, `run_script`, and `lint_animations`, which flags frame jumps, loop seams and keys that IK overrides.
- **Gap:** the editor renders the animation to video; the AI tools can only make sprite-sheet frames.

**What we have used so far:** only the player. We have been writing the files by hand from Python. The editor is not installed.

## 3. The traditional pipeline and our replacement, step by step
Status: **have** = we do it now; **swap** = a better tool exists; **gap** = nobody covers it yet.

| # | Studio step (who) | Our replacement | Status |
|---|---|---|---|
| 1 | Brief, mood board from top games (art director) | Study 5-8 top games: screen-record and measure their mascots | have |
| 2 | Thumbnail sketches of the character (concept artist) | Image tool rolls with references attached | have |
| 3 | Pick one pose and attitude (art director) | Art director locks a master | have |
| 4 | Final art drawn for the rig: neutral joints, overlap, covered parts (illustrator) | Image tool draws each part as its own whole drawing (peel briefs) | have, but slow and inexact |
| 5 | Split into layers, paint hidden parts (cut-out artist) | **See-through** (SIGGRAPH 2026, Apache-2.0): one picture becomes up to 23 named layers with hidden parts painted, saved as a PSD. Made for anime-style art; untested on a cartoon rabbit | swap (needs a GPU with 8 GB or more: helper PC, or its free web demo, 1-2 runs a day) |
| 6 | Name layers, export PSD to the animation tool | Layer names that Rigby2D AutoRig understands (`arm_l`, `forearm_r` ...) | swap |
| 7 | Place bones and joints (rigger) | Rigby2D `autorig`, then joints checked by rotating each bone | swap |
| 8 | Bending parts as meshes, weight painting (rigger) | `make_mesh` + `auto_weight` + `smooth_weights` | swap (we hand-code weights now) |
| 9 | IK on arms, legs, prop hands (rigger) | `add_constraint ik` + `set_ik_target_key`. A hand pinned to the roller or mug, so it can never slip off | swap (fixes "stick not in his hand" by design) |
| 10 | Springs on ears, belly, tail (rigger) | Physics constraints, `bake_physics` | have |
| 11 | Face kit: brows, lids, mouths (rigger) | Our face-from-master method + `add_face_control` | have |
| 12 | **Act it out on video as reference (animator)** | **Film the move yourself, or use free reference clips (CC-BY), then Motion from video. Or text-to-motion: NVIDIA Kimodo (Apache-2.0 code, exports motion files, accepts keyframe goals) or Tencent HY-Motion, then retarget** | **gap, this is the missing step** |
| 13 | Blocking: key poses by hand (animator) | Captured motion gives real timing and weight; I push the poses bigger and cartoonier through the AI tools | swap |
| 14 | Splining: ease curves, moving holds (animator) | Key reduction from Motion from video + bezier curves per key | swap |
| 15 | Polish: overlap, follow-through, settle (animator) | Physics springs + delayed keys on children | have |
| 16 | Check arcs and spacing with onion skin (animator) | Onion-skin frames rendered to an image | gap (I can build it) |
| 17 | Check for pops and loop seams (lead animator) | `lint_animations` | swap |
| 18 | Review beside the reference (art director) | Side-by-side film with the top game at the same size (`film_bun.py`) | have |
| 19 | Sound sync (sound designer) | Events in the file + ElevenLabs sounds | have |
| 20 | Pack images into an atlas, export (animator) | Rigby2D export (JSON/.skel + atlas) | swap |
| 21 | Play in the game, mix animations, layer the blink (developer) | Rigby2D player (no-batch fix) | have |
| 22 | QA at real size on a phone (QA) | Browser preview + low-end mode | have |

## 4. The honest gaps
1. **The acting.** A studio animator gets natural motion by filming themselves. We guessed motion with maths, which is exactly what looked fake to the art director. Filmed or generated human motion, retargeted, is the open-source replacement. It still needs pushing for a cartoon look, because raw human motion looks floaty and realistic on a fat cartoon rabbit.
2. **Hands and props.** No open tracker gives finger detail to Rigby2D. Props have to be held with IK pinned to the prop, not tracked.
3. **Taste.** Nobody replaces the art director's eye. That stays with the art director, at fewer and earlier checkpoints: the pose, then the blocking, then the final.
4. **Hardware.** This PC has a GTX 1650 with 4 GB. See-through, Kimodo and HY-Motion need the helper PC or free web demos. Motion from video runs on the processor here.

## 5. Things found and rejected
- `spine-animation-ai` (a Claude skill, 913 stars): the same code-keyed approach we already use, with ease presets. Not the fix.
- Paid "prompt to Spine" sites (Animate4Me, Spine2D.com, Skeletal Cloud): closed, unproven, and their output would not be ours to tune.
- The Bandai Namco motion set: non-commercial licence. CMU motion data: the licence is unclear in third-party copies. The Rokoko free pack is cleared for commercial use.
- OpenPose and Ultralytics pose: licence problems. RTMPose/DWPose (Apache-2.0) are fine.
