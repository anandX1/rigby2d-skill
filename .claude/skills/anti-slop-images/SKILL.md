---
name: anti-slop-images
description: Research, brief, generate and critique images so they look art-directed instead of generic AI output. Use whenever generating, editing, choosing or reviewing any image - characters, symbols, icons, props, backgrounds, UI art, logos, covers, thumbnails, posters - or when someone says a picture looks AI-made, generic, plastic, cluttered or over-lit. Covers reference study, a style lock, the prompt brief, an independent critic agent and pass/fail rules.
---

# Anti-slop images

Generic AI pictures come from generic input: no references, no fixed style, a vague prompt, and the maker judging its own work. This skill fixes each of those in order.

**Study -> Style lock -> Brief -> Generate -> Critic -> Fix -> Show**

Do not skip to Generate. A style set by a loose first image is inherited by everything made after it.

## Files
| File | Read it when |
|---|---|
| `references/research.md` | Starting a project, or a new kind of asset |
| `references/brief.md` | Writing any image prompt |
| `references/ai-tells.md` | Reviewing any image; the critic reads it too |
| `references/critic.md` | Setting up the critic agent |
| `scripts/image_check.py` | Measuring images and building comparison sheets (needs Python, numpy, Pillow) |

## 1. Study
Follow `references/research.md`. Pick 5-8 of the best current pieces of the same kind, look at them layer by layer, and measure them. Write down what they share.

Output: a `refs/` folder and a one-page study. Every line in it is something seen or measured, not a guess.

## 2. Style lock
Write `STYLE.md` once per project. Every brief and every critic uses it. Decide:
- **Finish.** One rendering style for the whole set, in one sentence.
- **Light policy.** Pick one: *flat* (no light at all), *cel* (one hard shadow step), or *painted* (one soft key light, direction named). If the app or game adds its own light, choose flat. Say whether a weak second light, such as a window, is allowed; if nothing is said, it is not.
- **Palette.** 6-10 named colours with hex values. Name the main colour, the accents, and what each accent is reserved for. List banned colours.
- **Materials.** Which may shine (normally only glass and polished metal). The rest is matte or satin.
- **Line.** Outline colour (a dark tint of the palette, not pure black) and weights for near, middle and far.
- **Ranking.** What must be noticed first, second and last. The loudest colour and most detail go to the first.
- **Background it will be judged on.** The real one, never the cut-out key colour.

## 3. Brief
Use the template in `references/brief.md`. Attach the references, and say what each one is for. Describe shapes, materials and use, not mood words.

If the shape or pose must be exact, draw a simple blueprint first (outlines, flat colours, joints) and have the image tool finish it. This stops invented details.

## 4. Generate
- One image at a time. Review it before making another.
- Two tries per brief. If both fail the same way, the brief is wrong: rewrite it, add a better reference, or use a blueprint. Do not keep rolling.
- One subject per image. A whole sheet in one go flattens the quality of each item.
- For a series, attach the approved first piece as the style reference for every later piece.

## 5. Critic
The maker never approves its own picture. Start a separate critic agent with the prompt in `references/critic.md`. Give it the image, the references, `STYLE.md` and the brief. Do not tell it what you think of the image.

First build its evidence:
```
python scripts/image_check.py numbers ours.png --refs refs/a.png refs/b.png refs/c.png
python scripts/image_check.py sheet ours.png --refs refs/a.png refs/b.png --out review.png
```
The numbers show where the picture sits outside its references. They are evidence, not a verdict: a picture can pass every number and still be bad.

Verdicts:
- **PASS:** no hard tell and at most one soft tell.
- **FIX:** a hard tell, or two or more soft tells, in one small area that can be edited cleanly.
- **RE-ROLL:** anything else.

## 6. Fix
- Check each finding by zooming in on the named spot. Drop it only if it is plainly not there, and say so.
- Fix with an edit of the whole object, not a patch. Joining cut-up pieces shows seams.
- Hand + held object is one drawing. So is any limb.
- Change the brief so the same fault cannot return, then run a **new** critic on the result.
- After two failed critic rounds, stop and show the person the best version with its open faults.

## 7. Show
Put the picture beside a reference at the same size. Say what is still weak before what works. Never call it finished because the files or tests are fine.

## Rules that never bend
1. No image before references and a style lock.
2. Never water down the person's own references. Match their finish and mood in full.
3. References teach quality and structure. Never copy another artist's character, logo or distinctive look.
4. Final lettering and numbers come from a font or are drawn by hand, not left to the image tool.
5. One light policy, one finish and one palette across the set.
6. A character keeps the same face, hands, outfit and props in every picture.
7. "Good enough" is a re-roll.
8. Follow the rules of the place where the art is published, including any on disclosing AI use.

## Adding to this skill
When a person rejects a picture, write the reason as a new row in `references/ai-tells.md`: what it looks like, and how serious it is. That list is what makes the results improve over time.
