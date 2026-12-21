# How big slot studios really animate (research, 19 December 2026)

Written after our Bun loop failed review, to get the plain truth: how studios animate, with what tools, and who does the work.
Sources: our own study of top games' files (the hardest evidence), job adverts, and vendor pages (marketing; treat their numbers as rough).

## What the files prove
Every animation file we took apart from top games (Odin's Vault, Fat Streamer, Santa vs Kramp, Golden Scales, Super Team, and the Lazy series) was made in the **Spine editor**. The version stamps are real editor builds: 4.2.43, 4.3.00, 4.3.26.
- **Characters:** 29 to 329 bones. Odin: 329 bones, 176 bending (mesh) pieces, 54 springs, 8 IK. Santa vs Kramp: 80 bones, 14 meshes, 30 fps.
- **Springs** (physics) carry the soft parts: hair, beard, cloth. Up to 75 in a win screen.
- **Frame-by-frame image sequences** are used only for fire, sparks and smoke (Super Team symbols: 22). The bodies are never frame-by-frame.
- **Clipping masks** are used for symbols and logos.
- **Few IK.** Limbs are posed by hand, bone by bone.

## Tools
| Job | Tool |
|---|---|
| Drawing | Photoshop (sometimes Procreate or Clip Studio), layered PSD |
| Layers to rig | Photoshop-to-Spine export script |
| Rig + animation | Spine Pro (bones, meshes, weights, springs, clipping, sequences) |
| Extra effects, promo videos | After Effects (asked for in almost every advert, usually "a plus") |
| In the game | Spine player for PixiJS (`spine-pixi`); Stake Engine supports Spine officially |
| Particles | Spine has none: baked into Spine keys, or the studio's own particle player in code |

## People
- **Art director:** owns the look; approves every stage.
- **Concept artist:** rough sketches until the character and pose are approved.
- **Illustrator:** draws the final character already planned as a puppet: neutral joints, overlap at every joint, covered parts drawn.
- **Cut-out artist:** a separate job title ("2D Cutout Artist (Slots)"). Splits the art into layers and paints every hidden part.
- **Spine animator / rigger:** builds the rig and animates by hand. This is the core hire; adverts ask for 2-5 years, animation principles, and a slot portfolio.
- **VFX animator:** fire, coins, glows, win screens.
- **Front-end developer:** plays the files in the game; the animator supplies reference videos.
- **Team size:** 3-4 artists for a small slot, 6-10 for a big one (vendor figures). Animation is about 30-40% of the art hours.
- Pragmatic Play's animators sit in its services group in Noida/Kolkata (Arrise Solutions). Hacksaw and Nolimit City hire in Stockholm and India.

## The workflow, in order
1. Brief → concept sketches → **one approved pose** (silhouette and attitude).
2. Final art drawn **for the rig**: layered PSD, parts named, covered parts painted, overlap at joints.
3. Export to Spine → rig: bones, mesh weights at bending parts, springs on soft parts.
4. **Blocking:** the animator poses the key moments by hand, watching it play (pose to pose).
5. **Splining:** the in-betweens are smoothed in the graph editor with ease curves; moving holds keep stills alive.
6. **Polish:** overlap, follow-through, springs, small face moves. Only what moves is keyed.
7. Review in the game at real size → fix → export JSON or binary + atlas → the developer plays it.

## AI
Used for concepts and seasonal art. Endorphina shipped a slot whose graphics were made mainly with AI. No evidence that any top studio animates with AI: animation is keyed by people in Spine.

## Cost of buying it in
Freelance Spine animators: about $15-40 an hour (forum and marketplace rates). One quoted job: 8 hours to cut and rig, 20 hours to animate.

## Where we differ (the honest part)
| Studios | Us |
|---|---|
| Art is drawn for the rig from the start, with covered parts and overlap | The image tool draws a finished picture; we cut it after and fill the gaps |
| An animator poses by hand and watches it move | Motion is written as maths in Python and judged on contact sheets |
| Problems are seen live in the editor and fixed in seconds | The same problems (a stick not in the hand, an unnatural reach) reach the art director |
