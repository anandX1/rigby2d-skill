---
name: image-cli
description: Generate game art (character masters, rig parts, props, symbols) from the command line with tools/codex_img.py, which drives the Codex CLI signed in with the user's ChatGPT account. Use whenever a picture is needed for a character, a rig part or any asset, and before any art is drawn in code.
---

# Image CLI: art through the Codex CLI

`tools/codex_img.py` sends one art brief plus reference pictures to the Codex CLI, which draws with ChatGPT's image tool and saves a PNG. Every picture comes from it. Never draw characters, arms, hands or props as code shapes, not even as tests.

## Setup (once)
- `setup.ps1` installs the Codex CLI (`npm i -g @openai/codex`).
- Sign in once: `codex login` (your own ChatGPT account). Check with `codex login status`.
- If the CLI's default model is unknown, set `$env:CODEX_IMG_MODEL` to a model your account has.

## Use
```
.venv\Scripts\python tools/codex_img.py --brief work/hero/master-brief.txt --out work/hero/gen/master_v1 `
    --ref work/hero/ref/sketch.png "pose and proportions only" `
    --ref work/hero/ref/palette.png "colours only"
```
- Output: `work/hero/gen/master_v1_a.png` (a second roll gives `_b`).
- `--ref PATH NOTE`: every reference gets a note saying what it is for (identity, angle, layout, colours). The model uses each one only for that.
- `--rolls 1` by default, at most `max_rolls` in `kit.json` (2). Runs one after another, and only one run at a time (a lock file in `~/.codex`). Image sessions use a lot of your ChatGPT allowance: write the brief carefully so one roll is enough.
- `--timeout 900` seconds per roll.
- The style rule in `library/style-rule.txt` is added to the end of every brief: flat 2D art, solid colours, no light or shade. Edit that file to change your house style, or pass `--no-rule` for one run.

## Briefs
- Start from `library/mascot/template/master-brief.txt` (the character master) and `parts-brief.txt` (rig parts drawn as separate edits of the locked master).
- Brief like a real artist: who, attitude, prop, pose, canvas size, background key colour, line weight, what must stay the same.
- Rig parts: one whole drawing per moving part, same canvas as the master, hidden areas painted in, round ends at joints. Never cut and rebuild a part by code.
- Props: one polished prop image, then fit it into the hand. Never piece a prop together from parts.

## Review every picture strictly
- Look at it at full size before using it. Flag every flaw: wrong hands, extra fingers, lines across joints, shading that breaks the style rule, a background that isn't flat.
- Fix the brief, then roll again. Never accept a flawed picture to save a roll.
- Never copy another game's character, art or files. References from other games are for style, angle or layout only, and the note must say so.
