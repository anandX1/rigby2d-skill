# Face rigging and face animation: how studios do it (research, 19 December 2026)

Our earlier face rules (18–19 Dec) are **on hold** while this research is tried:
- blank eyes plus pupils;
- border lines;
- eyelids that flip;
- separate mouths.

This page is the research. The art director decides what to keep.

---

## 1. What top slot characters really do (our teardowns, study only)

Face picture names read from each game's character atlas (our study of top games):

| Game | Face pieces | Method |
|---|---|---|
| **Lazy Vampire** | `character_face` (plate), back/front `eyes`, back/front `iris`, back/front `eyebrow`, `character_mouth`, `character_mouth_drink` | Blank plate + eye whites + irises + brows + mouth swaps. A special mouth for the drinking story. About 8 pieces. |
| **Lazy Santa** | `sleep_lazy_eyes`/`nose`/`mouth`, `smile_lazy_eyes`/`eyebrow`/`nose`, `lazy_mouth`, `character_eye_line`, `eye_big` | **A whole set of face parts for each state** (sleep set, smile set) swapped at once. A thin eye line for the lazy look. |
| **Hot Tub** (hostess) | `face`, left/right `eye_base`, `eye_iris`, `eye_lash`, `eye_closed`, left/right `eyebrow`, `mouth_closed`/`open`/`tongue`, `nose` | The classic kit: base + iris + lash, **a drawn closed eye swapped in to blink**, brows, 3 mouths. |
| **Santa Paws** | `ch_head`, left/right `eyebrow`, left/right `pupil`, `ch_mouth`, `ch_nose`, cheeks, 9 fur-cheek pieces, `eye_fire` 15-frame sequence | Pupils behind eye holes in the head. Fur pieces for jiggle. Fire eyes as a frame sequence (effect, not face). |
| **Fat Streamer** (earlier study) | blank face plate, features on top | Same as Lazy Vampire. |

**Main finding:** our on-hold idea is close to what top games do. Blank plate, separate eye whites and pupils, brows, and a mouth set are standard. Four differences:
1. **Blinks are a drawn closed eye swapped in** (Hot Tub `eye_closed`), not a lid drawn by code.
2. **Big state changes swap a whole matching set** (Lazy Santa sleep/smile), not each feature on its own.
3. **Few pieces, and the face barely moves in the idle.** Expression changes land on story beats.
4. **Story props get their own mouth** (`mouth_drink`).

---

## 2. The three studio methods

### A. Drawing swaps
- Toon Boom Harmony calls these drawing substitutions ([lip-sync docs](https://docs.toonboom.com/help/harmony-24/premium/cut-out-animation/animate-lip-sync.html), [swapping drawings](https://docs.toonboom.com/help/harmony-21/premium/cut-out-animation/about-swap-drawing.html)).
- Each feature has a set of drawings and the animator picks one per frame.
- Mouths follow the industry mouth chart (Preston Blair letters). Harmony can match them to audio by itself.
- **Pros:** crisp, cartoony, cheap, and every frame reads.
- **Cons:** steps, no smooth in-between unless you draw one.
- Spine and Rigby2D do this with **attachment swaps**.

### B. Mesh deform
- Live2D: the eye open/close parameter gets two keyforms. At 0 the lashes are reshaped into a closed eye, and the eye white is set to hide behind them ([official tutorial](https://docs.live2d.com/en/cubism-editor-tutorials/expression/)). Auto blink then multiplies that key ([eye blink settings](https://docs.live2d.com/en/cubism-editor-manual/eye-blink-settings/)).
- Spine: FFD and weighted meshes; mesh-based 3D head turns ([forum](https://esotericsoftware.com/forum/d/13961), [owl example](https://tr.esotericsoftware.com/spine-examples-owl.md)).
- **Pros:** smooth, rich, fake 3D turns.
- **Cons:** slow to build, and can look soft or "Live2D-like" instead of cartoon.

### C. Hybrid (what studios mostly ship)
- **Swaps for shape changes**: closed eye, mouth shapes, a squinting eye.
- **Bones or mesh for motion**: brow lift, pupil travel, squash of the whole head, a small head turn.
- **Pupils behind carved eye windows, not clipping masks.**
  - Cut the eye holes into the face plate and put the pupils behind it.
  - Clipping "is performance heavy, avoid it if you can" ([Armanimation eye-rig tutorial](https://tubescript.cc/transcript/pyjYqNMiDWo)).
  - Santa Paws does exactly this.
- Esoteric's own [Advanced Mouth and Eye Rig stream](https://fr.esotericsoftware.com/spine-twitch) uses:
  - separate closed eyelids and lashes;
  - an eyelid patch mesh;
  - mouth paths with path constraints.
- Toon Boom riggers often **leave the mouth out of the head-turn controller** because it is "such an organic thing" ([Smilez rig](https://www.toonboom.com/?p=14311), [Goyle Girl rig](https://www.toonboom.com/?p=16468)).
- Every rig has one master peg that everything hangs from ([Harmony docs](https://docs.toonboom.com/help/harmony-20/premium/getting-started/character-building.html)).

---

## 3. Face acting rules (from the classic books)

- **The face follows the thought.**
  - Order: brows first, eyes a frame or two later, mouth last.
  - Ed Hooks: thinking leads to action ([AWN blog](https://Awn.com/blogs/ed-hooks-acting-animators)).
- **Blink on head turns and on changes of thought**, not on a timer (Williams, *The Animator's Survival Kit*).
- **Takes:**
  - squash the face before it stretches into surprise;
  - hold the stretch;
  - settle (Preston Blair, "The Take").
- **One clear expression per beat.**
  - Mixed expressions read as mush at slot size.
  - Use the silhouette test on the head too.
- **Eyes sell the attitude.**
  - Half-closed lids = lazy or smug.
  - Pupils off to the side = scheming.
  - A thin eye line (Lazy Santa) reads "bored".
- **Idle face is nearly still.** Top lazy mascots change the face only on story beats.

---

## 4. Proposed face kit for Bun (worked example, tweak per character)

| Part | Method | Count |
|---|---|---|
| Face plate, features removed, eye holes cut | 1 drawing on the head bone | 1 |
| Eye whites behind the holes | drawings | 2 |
| Pupils behind the whites, moved by bones | drawings + bones | 2 |
| Upper lid set: open / smug half / closed / squint | drawn swaps (Hot Tub style) | 4 per eye |
| Brows: 2 bones each for lift and tilt | drawing + bones | 2 |
| Mouth set: rest smirk, grin, open, wide, O, sneer, chomp, prop mouth | drawn swaps | 8 |
| Nose and whiskers | drawing + small spring | 1–3 |
| State sets: sleep, smug, win | whole-set swaps (Lazy Santa style) | 3 |

**What changes from the on-hold rules:**
- Lids become **drawn swaps**, not code lids.
- Pupils sit **behind cut eye holes**, so no border line is needed.
- **Whole state sets** are added.

**What stays:**
- blank plate;
- separate eyes and pupils;
- separate mouths.

Pieces are drawn the way [RIG-ART-RESEARCH.md](RIG-ART-RESEARCH.md) says: visible pixels from the master, AI paints only the hidden parts.
