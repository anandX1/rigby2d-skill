# 2D cartoon animation: the rules (19 December 2026)

The art director's verdict on the first capture test: video motion is good **reference**, but it is not cartoon animation. This page holds the rules a cartoon animator follows, and how they differ from realistic animation and from anime. Every number is for 24 fps; our Spine and Rigby files play at 30, so multiply by 1.25.

Sources:
- Thomas & Johnston, *The Illusion of Life*: the 12 principles.
- Lasseter, "Principles of Traditional Animation Applied to 3D Computer Animation", SIGGRAPH 1987.
- Richard Williams, *The Animator's Survival Kit*.
- Chuck Jones and Tex Avery on timing.
- Wang et al., "The Cartoon Animation Filter", SIGGRAPH 2006.
- Kerlow/Tateno timing-control papers.

## 1. Three styles, side by side
| | Realistic (mocap, feature-film realism) | Anime (Japanese TV) | 2D cartoon (Looney Tunes, Ren & Stimpy, modern slot mascots) |
|---|---|---|---|
| Source of motion | Physics of a real body | Key poses + holds; limited animation | **Poses invented for the joke**, physics bent to serve them |
| Frame rate | On ones, smooth, constant | On 2s and 3s, holds of 1-3 s, only the mouth, hair or one arm moves | On ones for fast action, twos for most; **long holds, then very fast moves** |
| Spacing | Even, natural ease | Little slow-in/out, pose to pose with jumps | **Extreme easing:** slow out of a pose, snap into the next, overshoot, settle |
| Exaggeration | None: anything over real looks wrong | In faces and effects (sweat drops, impact frames, speed lines), bodies stay on model | **Everywhere:** squash and stretch of whole body and head, takes, smears, 2-3x real range of motion |
| Fast moves | Motion blur | Impact frame (1-3 frames of inverted or flat colour), speed lines, multiples | **Smear drawing** (one stretched frame), dry-brush lines, multiples |
| Weight | Real mass, slow settling | Implied by holds and camera shake | Caricatured: heavy things land with a squash and a shudder, light things float and flutter |
| Timing for comedy | Not a goal | Pause then cut | **Musical timing:** antic, action, hold for the laugh, then a topper |
| Feel | Believable | Dramatic, graphic | Snappy, punchy, readable in silhouette, funny |

**What this means for us:** a slot mascot is a 2D cartoon. A capture gives believable human timing, but it is too even, too small and too slow-in-slow-out. It is the first sketch, not the animation.

## 2. The cartoon rules, with numbers we can key
1. **Pose to pose, with extremes first.** The animator picks 3-6 extremes per action. These are the drawings that tell the story; a silhouette must read from them alone. Breakdowns come second, in-betweens last. Every bone keys on the same pose times; we never key bones separately.
2. **Anticipation:** a move the opposite way before every action.
   - Size: 1/4 to 1/2 of the action's size.
   - Length: 4-8 frames for normal actions, 12-20 for big ones (a wind-up). Fast actions need bigger anticipation so the eye is ready.
3. **The action itself is fast:** 2-6 frames from the end of the anticipation to the extreme. This is the cartoon "snap". Realistic motion takes 8-15 frames for the same move.
4. **Overshoot and settle:** go 10-25% past the extreme, then settle back over 4-10 frames, with one smaller bounce for heavy or springy parts.
5. **Holds sell the pose:**
   - Hold every extreme 6-24 frames.
   - The **moving hold** drifts 1-3% so the character never dies.
   - Comedy beats hold longer, 24-48 frames, while the audience laughs.
6. **Slow in, slow out, pushed hard:** leave a pose slowly, arrive fast, then overshoot. In curves: out of a hold use a long ease-out; into an extreme an almost linear arrival, then the overshoot.
7. **Squash and stretch, volume kept:** scaleX x scaleY ≈ 1.
   - Stretch 10-30% along the motion on the fastest frame.
   - Squash 10-25% on impact or anticipation.
   - Heads and bellies squash too.
8. **Arcs:** heads, hands and props travel on curves, never straight lines. Check them with the onion skin.
9. **Overlap and follow-through:**
   - Parts trail the part that drives them: ears, tail, belly, apron ties, cheeks. Each step out from the root lags 2-4 frames.
   - Springs give this for free; keyed offset is stronger.
10. **Secondary action:** one small extra (a blink, a brow twitch, an ear flick) supports the main action. It never competes with it.
11. **Smears for fast moves:** with a rig, one of these on the single fastest frame:
    - a drawn smear attachment (a stretched roller, a blurred glove), swapped in for 1-2 frames;
    - a stretch of the bone of 1.5-2.5x;
    - a multiple (2-3 copies).
    Never a blur filter.
12. **Takes**, the classic cartoon reaction:
    - notice, a still frame;
    - anticipation squash down, 4-6 frames;
    - stretch to the extreme take, 2-3 frames, eyes and brows up, ears out;
    - hold, 12-24 frames;
    - settle, 6-10 frames.
    A double take is a glance, back to neutral, then the take.
13. **Staggers and vibrates:** a 2-frame back-and-forth for strain, anger or an impact shudder, 6-12 frames long.
14. **Stepped timing:**
    - Snappy characters hold keys "on twos" (12 changes a second) during fast action.
    - Pose-to-pose comedy can step between poses with no in-betweens at all, for 1-2 frame snaps.
    - A rig can still tween; stepped is a choice per beat.
15. **Appeal and silhouette:** line of action as a C or S curve through the whole body. No twins (both arms doing the same thing). Weight on one leg.
16. **Staging:** one idea at a time, read in 1 second at thumbnail size (a slot mascot is about 200-350 px tall on a phone).

## 3. Slot-mascot rules (from our Spine teardowns of top games)
- **Idle:**
  - a quiet base loop of 3-8 s: breath, moving holds, ears on springs;
  - one **gag** every 8-15 s that lasts 1.5-4 s and peaks within its first second. Example: Lazy Vampire throws his sword up, sips, burps, catches it.
  - The gag must survive being seen 200 times: short, clean, no long wind-up.
- **Win:** must start inside 0.2 s of the win and peak within 0.6 s. Big win can be 2-3 s with a take or a showing-off pose. Never celebrate a win at or below the price.
- **Bonus start:** the biggest move, 2-4 s, may cover the board.
- Body nearly still less than 5% of the time; the face barely changes in the idle; **the body and the prop tell the joke**.
- Everything returns to the exact rest pose (loop seam check).

## 4. How video reference turns into cartoon (our pipeline)
1. **Act it on video** (Flow, yourself, stock), then capture. This gives real timing, weight and arcs.
2. **Find the extremes:** the frames where the whole body is slowest. These become the key poses, and all bones share their times.
3. **Push the poses:** 1.5-2.5x the range of the capture from rest, more on the head, torso lean and the prop. Hand-contact chains stay as captured.
4. **Retime like a cartoon:**
   - hold each extreme, with a moving hold;
   - compress each move into a snap of 3-6 frames;
   - add an anticipation before it and an overshoot and settle after it.
   - The overall length stays the same, or is shortened.
5. **Cartoon filter:** subtract a smoothed second derivative, the inverted Laplacian of a Gaussian (Wang et al. 2006). This adds anticipation and follow-through automatically.
6. **Squash/stretch** on the fastest frames, **smear** swap if drawn, **springs** on soft parts.
7. **Stepped on twos** during snaps if the beat is snappy.
8. Gates: onion skin arcs, lint (loop seam, pops), side by side with a top game.

Tools: `tools/anim/cartoon.py` (pose-to-pose keys) and `tools/anim/push.mjs` (push captured motion).
