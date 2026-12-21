# Rig-ready art: how it is made (research, 19 December 2026)

The question: Rigby2D is strong enough. We fail **before** the rig, in three places:
1. making the pictures,
2. keeping them consistent,
3. cutting the master into parts and joining the parts back.

This page sets out how studios do it, every tool that exists in December 2026, and the fastest method for us.
It builds on our earlier cut-out research (11 Dec).

---

## 1. Traditional method (how studios do it)

**Studios do not cut a finished picture.** The illustrator paints the character **already in layers**, knowing the rig. The rigger only imports the file.

Esoteric Software, the makers of Spine, give these rules in [How to cut your assets for animation](https://en.esotericsoftware.com/blog/How-to-cut-your-assets-for-animation) and [Spine Tips #9](https://hr.esotericsoftware.com/blog/Cutting-your-assets-Spine-Tips-9):
- **Every part that moves gets its own layer.**
- **Draw the parts that other parts cover**: the shoulder under the arm, the neck under the head, the body behind the arm.
- **Make the overlap at a joint close to a circle.** Upper arm and forearm meet in a round cap, so the joint can turn without opening a gap.
- **With outlined art, draw the outline on both ends of the overlap.** Each piece carries its own outline, and the piece in front hides the other one.
- **Name the layers with tags** so the PSD import builds the slots by itself.

Live2D's [illustration processing guide](https://docs.live2d.com/en/cubism-editor-tutorials/psd/) says the same thing:
- **Split only the parts you need to move.** More parts cost time and gain nothing.
- **Cutting a flat JPG is the slow, bad path**, because every hidden area has to be painted by hand.

Unity's [artwork preparation page](https://docs.unity3d.com/Packages/com.unity.2d.animation@3.1/manual/PreparingArtwork.html) also says one layer per part. So does Adobe's [Character Animator page](https://helpx.adobe.com/ph_fil/adobe-character-animator/desktop/creating-and-controlling-puppets/prepare-artwork.html).

**How the work is split in industry:**
- Freelance listings sell **art prep** (cutting a flat picture into layers and painting the hidden parts) as a **separate job** from animation ([Fiverr example](https://fiverr.com/gary_mandich/prepare-your-artwork-for-spine-2d-animation), [Upwork example](https://www.upwork.com/services/product/video-audio-a-cool-spine-animation-unity-animation-for-your-game-1318063348154425344)).
- Slot art studios quote a full slot art package (symbols, background, bonus screen, UI) at about **€15,000–35,000** ([Game-Ace](https://game-ace.com/slot-game-art/)).

**Evidence from our own study of top games' files** (study only):
- Lazy Santa shows about 40 pieces.
- Top characters use 28–190 parts in total.
- Covered parts are always drawn.
- A strong pose with few parts beats many parts with a weak pose.

---

## 2. Every tool, December 2026

### Open source, free

| Tool | What it does | Licence | Good for us? |
|---|---|---|---|
| [Qwen-Image-Layered](https://github.com/QwenLM/Qwen-Image-Layered) (Alibaba, [paper](https://arxiv.org/abs/2512.15603)) | One picture in, 3–8+ RGBA layers out, with hidden areas filled. Gradio app exports PSD. Also runs in [ComfyUI](https://docs.comfy.org/tutorials/image/qwen/qwen-image-layered) and diffusers. | Apache-2.0 | **Best first test.** One test saw artifacts with strong shadows ([DataCamp](https://www.datacamp.com/tutorial/qwen-image-layered)); our art is flat, which is its best case. Works around 640 px, so upscale after. Needs a big GPU (helper PC) or the [HF demo](https://huggingface.co/Qwen/Qwen-Image-Layered). |
| [See-through](https://github.com/shitagaki-lab/see-through) ([SIGGRAPH 2026 paper](https://arxiv.org/abs/2602.03749)) | Anime character into up to 23 named body layers (hair, eyes, arms…), hidden parts filled, PSD out. | Apache-2.0 | Second test. Trained on anime girls, so a fat rabbit may confuse it. A [hands-on test](https://lilting.ch/en/articles/see-through-anime-layer-decomposition) calls it a draft for layers, not a finished rig. |
| [StretchyStudio](https://github.com/MangoLion/stretchystudio) | Imports a See-through PSD, builds meshes, auto-rigs with pose detection. | MIT (reported) | Shows the full open path. We keep Rigby2D. |
| Rigby2D AutoRig (installed) | Layered PSD into an editable rig in one step. | Apache-2.0 | Already ours. Its input must be good layers. |
| [anime-part-split](https://huggingface.co/tsunehimatoi/anime-part-split) | Research model trained on flat Live2D art. | open | Misses small face parts (brows, nose, inside of the mouth). |
| [SpriteToMesh paper](https://arxiv.org/html/2602.21153) | Automatic meshes for 2D skeletal animation. | paper | Mesh step only. Rigby2D already does this. |
| [Textoon paper](https://huggingface.co/papers/2501.10020) | Text into a Live2D character. | paper | Anime style, not usable for us. |
| PeelRig (listed by one search) | Claims Qwen-Image-Layered split, Z-Image fill, Claude naming, Spine JSON out. | — | **Unverified**: a second search found nothing. Don't rely on it. |

### Paid or closed

| Tool | What it does | Note |
|---|---|---|
| [Image to Layers](https://www.imagetolayers.com/solutions/rig-ready-character-layers) | Character-to-layers PSD with hidden areas filled, launched Nov 2026 ([press](https://www.prlog.org/13184381-image-to-layers-launches-ai-character-to-layers-engine-for-fast-2d-rigging-prep.html)) | Claims under 90 s. Not tested. |
| [image-layered.app](https://image-layered.app/en/live2d-parts-separation) | Live2D parts separation with hidden fill | Marketing claims only. |
| [anysplit](https://anysplit.net/) | Layer separation for Live2D and Spine | Its [FAQ](http://anysplit.net/faq.html) says areas behind a part are left **empty**. No fill, so no. |
| [segly.io](https://segly.io/) | Image into layers | General use, not built for rigs. |
| [Layer.ai: Create Spine Components](https://www.layer.ai/tools/layer--create-spine-components) | Character into a parts sheet for Spine | Its own pages disagree on whether you still cut it yourself. |
| [Scenario: 2D Animation Rigging Sheet](https://scenario.com/apps/2d-animation-rigging-sheet) | Concept into a sheet of separate limbs, torso and head | Separately drawn parts drift from the master. |
| Live2D Material Separation (Cubism PRO) | Semi-automatic split inside Photoshop | Needs Cubism PRO + Photoshop. Still hand painting. |
| [spine-animation-ai skill](https://github.com/GenielabsOpenSource/spine-animation-ai) | Claude skill that places Spine bones from reference images | **PolyForm Noncommercial**: not allowed in a commercial game. Rated medium risk by a Snyk audit. |
| Human art prep (Fiverr/Upwork) | A person cuts and paints hidden parts | The traditional fallback. Paid per character. |

### Image consistency

- **Character sheet attached to every generation.** Build named sheets once and attach them to each new picture, in a fresh chat each time ([guide](https://aimeetsgirlboss.substack.com/cp/197554874)).
- **Multi-view sheets.** Front, side and back views show what one angle hides ([CapCut guide](https://dreamina.capcut.com/ai-image/best-ai-character-sheet-generators-for-consistent-multi-view-designs)).
- **Build in stages**, not one big prompt ([Kapwing](https://www.kapwing.com/resources/how-to-create-a-character-reference-sheet-with-ai/)).
- **Consistency is still only partial in every tool** ([SSW rule](https://www.ssw.com.au/rules/consistent-ai-generated-characters)). This is why parts drawn separately never line up exactly.
- **Our rule from 11 Dec stays the strongest fix.** Every visible pixel comes from the master, byte for byte. AI paints only what the master hides. Code pastes the master back on top.

---

## 3. Traditional vs AI vs hybrid

| | Traditional | Pure AI | **Hybrid (recommended)** |
|---|---|---|---|
| Who makes the parts | Illustrator paints layers | Model splits or draws parts | Model drafts the layers; master pixels pasted back; hidden areas repaired; code checks |
| Consistency | Perfect | Drifts | Perfect where visible; drift only in hidden areas |
| Speed | Days | Minutes | About an hour per character |
| Cost | Artist fee | Free to small | Free (helper PC) or small API cost |
| Our past failures | n/a | Drift, notches, lines across joints | Avoided by the paste-back rule and gates |

---

## 4. Fastest method for us (proposal)

1. **Design the master for the rig.**
   - Flat colours (already our hard rule, and the best case for AI splitters).
   - Limbs clear of the body.
   - Joints in a neutral pose.
2. **Draft the layers with AI** (free).
   - Run Qwen-Image-Layered (4–8 layers) and See-through on the locked master.
   - Run on the helper PC, or one test on the HF demo.
   - Keep the best layer for each part.
3. **Paste back.**
   - For every part, visible pixels come from the master.
   - The AI layer supplies only pixels the master hides.
4. **Repair only the hidden areas.**
   - Use the image tool with a peel brief, for the parts that still miss, such as the shoulder cap under the arm.
   - Make the joint overlap round (Spine rule).
   - Each piece carries its own outline at the joint.
5. **Code checks before anyone looks.**
   - Rest stack versus master: difference under 2.
   - No holes.
   - No line across a joint.
   - Every joint turned ±30° with no gap.
6. **Rigby2D AutoRig** on the PSD, then hand fixes.

**Fallback if steps 2–4 fail on Bun:**
- Draw parts directly with a marked guide sheet (our peel briefs), or
- pay a human for art prep on one character, to compare.

**First action:** test Qwen-Image-Layered and See-through on Bun's master. Score each on four checks: layer count, filled hidden areas, colour drift, and outline at joints.

---

## 5. Test on Bun's locked master (19 December 2026)


| Tool | Result | Verdict |
|---|---|---|
| **anysplit Auto Body Split** (runs See-through inside; 55 credits) | 18 layers. Parts are jumbled: the "eyes" layer holds the face outline plus the near glove; the "back hair" layer holds both ears, the roller and arm pieces; "topwear" holds the body, legs and tail. Almost nothing hidden is filled. Re-stacked vs master: mean diff 34 (`anysplit_sheet.jpg`). | **Fail.** Anime-trained, doesn't know a fat rabbit. Not rig parts. |
| **anysplit Restore Background** (Gemini/Replicate inpaint; 30 credits for a glove-sized mask) | Erased the near glove, the stick and the upper arm, and painted the body behind them: the strap continues over the shoulder, the chest and belly outline are clean, flat colour, no shading. Outside the mask the picture is unchanged (mean drift 0.1). One small stray line. About 20 s. (`anysplit_fill_crop.png`) | **Pass.** Exactly the hidden-area painting we lacked. Cost ≈ $0.15 per fill on the $4.99 / 1,000-credit pack. |
| **anysplit Smart Cutout** (click/box) | On thick-outline art it picked only small line-bounded bits. | Weak; our code masks from the rig joints are better. |
| **Qwen-Image-Layered** (official HF demo) | Not run: the demo asks for 6 GPU-minutes per run, over the anonymous and free-account limit. | Needs HF PRO ($9/month), fal.ai (about $0.05 a run, account + key) or the helper PC. |

**What this means:**
- **Cut by code.** We know Bun's parts and joints, so our own masks are better than any auto splitter.
- **Fill by anysplit Restore Background**, one part at a time:
  - under the near arm;
  - under the far arm;
  - under the head and neck;
  - behind the ears, the roller, the apron edge, the legs and the tail.
- **Paste the master back** on every visible pixel, then run the code gates.
- **Budget:** about 10 fills per character, roughly 300–500 credits, so $1.50–2.50 per character on the $4.99 pack.
