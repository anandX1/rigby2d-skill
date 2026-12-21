# Rigby2D playbook: what each tool is for, when, why and how

Studio rule: know every Rigby2D feature and use it smartly. Do not hand-make what Rigby2D already does.
Source: Rigby2D 0.6.2 manual (`vendor/rigby2d/docs` after setup) and its 70 command-line tools. Use it for every slot character.

**Run it:**
- Run everything from the kit folder in PowerShell.
- Command line: `node tools/rigby.mjs call <tool> --args-file x.json` (`node tools/rigby.mjs tools` lists them all).
- Render: `node tools/rigby.mjs render <file> --animation <a> --out x.webm`. The wrapper points it at the editor (`vendor/Rigby2D.exe`), which renders on the GPU.
- JSON files must be saved without a BOM.

## 1. The order we build in

| Step | Tool | Why |
|---|---|---|
| 1 Draw | one whole drawing per part (`tools/codex_img.py` + `library/mascot/template/parts-brief.txt`) | Every cut follows a drawn line; hidden ends are painted; no pink rims. |
| 2 Pack | `tools/anim/make_psd.mjs` | Named layers (`arm_l`, `hand_r`, `ear_l`, `tail`…) back to front. |
| 3 Rig | `autorig` (`detect_parts` first, dry run) | Gives bones, 2-bone limbs, weighted meshes and IK targets in one step. |
| 4 Fix joints | `set_bone_setup` | Moves a pivot onto the drawn joint without moving the art (the editor's "Bone only"). |
| 5 Better meshes | `make_mesh` (outline, `points` 40–60, `interior` high), `auto_weight`, `smooth_weights` 2–3 passes, `set_weights` | AutoRig's limb meshes stop at 12 slices, so the outline goes faceted. This replaces our own `dense_arms.py`. |
| 6 Constraints | `add_constraint` (ik, transform, path, physics, slider) | All motion that can be automatic is automatic (table 2). |
| 7 Poses | `save_pose`, `apply_pose`, `add_face_control` | Home pose, key poses and faces are stored once and reused in every move. |
| 8 Moves | `batch_edit` (many keys in one save) or `run_script` (Python, `import rigby`) | Pose-to-pose keys on the poses from step 7. |
| 9 Check | `lint_animations` (loop seams, jumps, IK fights), `validate_project`, render plus a close-up sheet | Measured before we look, then looked at closely. |
| 10 Ship | the game's rigby2d-pixi runtime reads `.rigby`/`.skel`; `bake_physics` only if a runtime lacks physics | Every constraint type plays in our runtime. |

## 2. Every feature: when to use it and how

| Feature | Use it for (Bun) | How | Watch out |
|---|---|---|---|
| **IK, 2 bones** | Arms reaching, feet planted, both hands locked on the roller handle | Key the `ik_hand_*` / `ik_foot_*` targets, never the arm bones. Parent both hand targets to a `roller` bone, so moving the roller moves both arms. | Set **softness** (10–20) so a straightening arm does not snap. Flip **bendPositive** if an elbow bends the wrong way. |
| **IK stretch / compress** | Cartoon reach: the arm stretches past its length to hit the board, then squashes back | `settings: {stretch: true, compress: true}`. Key **mix** or stretch on and off per move. | It is cartoon, not realism: stretch is allowed, but keep the drawn outline thickness. Check at full stretch. |
| **IK ↔ FK switch** | Throws and twirls: the arm swings freely (FK), then plants again (IK) | Key IK **mix** 1 → 0 → 1 (`set_constraint_key`). | `lint_animations` warns if keys fight a full-mix IK. |
| **Transform constraint** | Belly follows the hip with extra squash. The apron follows the belly. The cheeks follow the jaw. Mirrored ears. | `add_constraint type: transform`, **additive** for "extra on top", `localSource`/`localTarget`. | Offsets keep the current pose, so nothing jumps when it is added. |
| **Path constraint** | The Roller tool: the drum runs exactly along a row or column. An ink arc for the bomb throw. | Draw a path attachment, key **position** 0 → 1. The hand IK targets follow the drum. | Use only for travel; the posing still comes from keys. |
| **Physics** | Ears (2–3 bone chains), belly jiggle, cheeks, tail pom, apron strings, the roller drum wobbling on its axle | `type: physics`, **rotate** for ears, tail and strings; **y + scaleX** for the belly. Strength ~100–150, damping 0.9–0.98, mass 1–2. Key **strength/mix** per move. | Physics alone looks small at game size. Key the big squash on the bone and let physics add the follow-through (as with Gym Girl's bust). |
| **Slider** | Face controls in the game (smug ↔ cackle), a "breath" slider | `type: slider`, `animation` plus a driving bone. Use **additive** to layer on top. | Editor poses do not export; slider and keys do. |
| **Squash and stretch** | Every landing, slam and hop | Key **scale** on `hip` (1.08 × 0.92 squash, 0.94 × 1.08 stretch). Set the head bone `inherit: noScale` so the face never squashes. | Keep volume: x × y ≈ 1. |
| **Mesh deform keys** | Belly wobble on impact, cheek puff, ear tip curl | Key vertices on an unweighted mesh (`mesh.key` in a script). | Weighted meshes cannot take deform keys: move their bones instead. |
| **Warp deformer** | Whole-body smear on the fastest frame of a slam | Editor only: drag the lattice, which bakes into deform keys. | Use one or two frames only. Never hold a warp. |
| **2.5D turn** | A small head turn towards the board or the player (≤ 8°) | `add_turn bone: head`, `set_turn_key`. | Test first. A flat cartoon face can smear. Use it only if a close-up passes. |
| **Image swaps** | Gloves (grip, open, point, fist, thumbs-up), mouths, blinks | Slot attachments; `set_attachment_key` (stepped). Gloves swap at the cuff, hidden by the cuff. | Never swap a whole body drawing (studio rule). |
| **Pose library** | `home` (roller on the shoulder), `antic`, `hit`, `smug`, `twirl_catch` | `save_pose` once; `apply_pose` at a frame inside every move. | Every move starts and ends on `home`, so moves chain seamlessly. |
| **Events** | Sound and game sync: `slam`, `throw_release`, `roller_contact` | `set_event_key`; the game listens through the runtime. | The game's event timing wins: fit the move to the event, never the reverse. |
| **State machine** | Idle ↔ story ↔ win ↔ tool moves in the game | Inputs `win_tier`, `tool`; `lint_state_machines`. | Optional: our `operator-director.mjs` can drive the same moves. |
| **Motion from video / mocap** | Acting reference for big moves (Flow video → `core/mocap.js`) | Studio-animation skill. | Push the result into cartoon poses; never ship raw capture. |
| **Retarget** | Reuse **our own** moves on the next character | `map_bones`, `retarget_animation`. | Rigby2D's demo characters (NILA, Rigbytron, Mammoth) are study-only under their licence: never retarget their moves into our games. |
| **Breakdown / motion paths / onion skin** | Arc and spacing checks | Editor only. For us, render plus `sample_pose` numbers. | |

## 3. Our move templates (timing, not formulas)

Templates are Python tools (`tools/rigby-templates/templates.py`, run with `node tools/rigby.mjs run`). Each one keys the **structure** of a
move onto poses we choose, so every move has real animation timing:

| Template | Beats (frames at 30 fps) |
|---|---|
| `antic_hit_settle` | antic 6–8 → snap 2–3 → overshoot 3 → settle 6 → hold |
| `hop` | crouch (squash) 5 → launch (stretch) 3 → air 6–10 → land (squash) 2 → wobble 6 |
| `take` | look 4 → hold 6 → snap back 3 with ears flying up → hold |
| `slam` | lift (stretch) 8 → hang 3 → down 2 → impact squash 2 + event → recoil 6 |
| `throw` | wind-up 8 → release 2 (IK mix to 0) + event → follow-through 6 → recover to home 8 |
| `blink_slow` | lids half → closed 3 → hold 4 → open 4 (Bun is heavy-lidded and lazy) |
| `breath_idle` | belly scale 1.0 → 1.03 over 1.8 s, ease in-out, loop-safe |

Curves: ease in-out for holds and drifts, ease-out into landings, stepped for blocking. Fix timing first in stepped mode.
Studied (not copied) from the Rigby2D demos: a calm idle is ±1–3° on the head and neck over 3–4 s with a 1.01–1.02
neck scale; the eyes blink in about 0.1 s; a wave is 0.25 s per swing.

## 4. Cartoon rules we hold to

1. **Two joints per limb, no more:** shoulder and elbow, hip and knee. The hand is a glove picture swapped at the cuff. No wrist bend over 15°, no forearm twist.
2. **Cartoon, not human.** Limbs are rubber tubes: they stretch and bend in an arc. No realistic shoulder roll.
3. **Rig from a pose with clean joints.** The pieces come from a drawing with the arms clear of the body (T- or A-pose), so the armpit, elbow and hip are drawn whole. The game pose (roller on the shoulder) is a saved pose, not the drawing we cut.
4. **Only show what will look good.** Big moves go to the body, belly, ears, roller and face. Avoid poses that open the armpit wide, bend a knee hard, show the back of the head, or need a glove we have not drawn. If a pose looks bad in the close-up check, cut it from the move; don't patch it.
5. **Small cheap details that lift everything:** ear follow-through, belly jiggle on every hit, a two-frame squash on contact, the drum wobbling on its axle, a lazy blink, one brow raise, apron strings swinging.
