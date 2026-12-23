# Research and observation

The aim is to see how good work is built, so the brief can ask for it. Observe first, form opinions second.

## 1. Choose the references
- 5-8 pieces of the same kind: newest strong work and current leaders, not the first search results.
- See them where they are really used (live screen, shelf, feed), at the real size.
- Add 1-2 pieces the person already loves. Those set the bar.
- Crop off browser bars, site headers and captions so they don't affect the numbers.
- Compare like with like: an empty background against backgrounds, a full screen against full screens.
- Save each file and note its source. Leave out anything that looks AI-made, or you will copy its faults.

## 2. Look in layers
Judging a whole picture at once gives vague answers. Take one layer at a time across all references, side by side.

**A screen or scene:** logo, minor items, special items, main items, frame, background, transitions, character, lettering, pop-ups.
**A single picture:** silhouette, focal point, big shapes, line, palette, light, materials, detail placement, edges.

For each layer write one line: **what do the good ones share?** Then one line: **what do none of them do?** The second is often the more useful.

## 3. Ask of every reference
- What do I notice first, second, third? What makes that happen?
- Can I name it at 64 px tall?
- Where is there nothing to look at? Those calm areas are deliberate.
- Where is the most saturated spot? The darkest and the lightest?
- How many main colours are there really?
- Where does the light come from? What is allowed to shine?
- Where does detail sit, and what is the reason (wear, use, importance)?
- What did the artist leave out?
- What is odd, funny or specific here that a generic version would lack?

## 4. Measure
```
python scripts/image_check.py numbers refs/*.png
```
Compare your picture with the range of *your* references. If there are no references yet, these are starting points. They come from a study of 16 leading cartoon-style game screens, so adjust them for other kinds of work:

| Check | Starting point |
|---|---|
| Main colour families (hue peaks) | 1-2 in a background, 3 at most on a full screen |
| Vivid pixels in a background | about 3%, rarely above 13% |
| Near-black pixels on a full screen | about 14%, fail above 20% |
| Area directly behind the main content | saturation 40 or less, brightness 35-70, little detail |
| Background overall | at least 40% calm; busy detail in the outer quarter |
| Hero props in a scene | 6 at most |

A background may be detailed, or saturated, or many-coloured. In that study no good one was all three.

## 5. Write the study (one page)
1. References, with source and one line on why each was chosen.
2. One "they share" line per layer.
3. The number ranges.
4. Three things to do and three to avoid.
5. **Our own angle:** what makes this piece ours. If the subject could be swapped for any other and nothing would change, the idea is still generic.

Mark what you saw or measured apart from what you are guessing.
