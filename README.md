# Animation kit

A studio-style pipeline for 2D game characters, run with Claude Code:

1. **Draw** every part of the character with the image tool (ChatGPT through the Codex CLI).
2. **Rig** it in one step with Rigby2D (free and open source).
3. **Act** the move on video: Google Flow, your phone, or free motion clips.
4. **Capture** the video onto the rig: MediaPipe tracks the body, and Rigby2D's solver turns it into keys.
5. **Push** it into a cartoon: bigger moves, breath, springs, pose-to-pose keys.
6. **Check** it against the gates, then render it.

Claude Code knows the steps through four skills in `.claude/skills/`:
- `studio-animation`: the whole pipeline;
- `image-cli`: making art;
- `anti-slop-images`: studying references, writing the brief, and a separate critic agent that rejects generic AI-looking pictures. It also works on its own, without the rest of the kit;
- `slot-sound`: sound and music for slots: research, ideas, instrument tests, music that leaves its loop on a win, mixing, 3D sound, ElevenLabs.

## What you need
- Windows 10 or 11, a GPU (any recent one), about 2 GB of free disk space.
- These programs. Install them first, then open a **new** PowerShell window:
  - Git: `winget install Git.Git`
  - Node 20 or newer: `winget install OpenJS.NodeJS.LTS`
  - Python 3.10, 3.11 or 3.12: `winget install Python.Python.3.12`. MediaPipe has no build for 3.13 yet.
  - ffmpeg: `winget install Gyan.FFmpeg`
- Claude Code.
- A ChatGPT account for the image tool. It uses that account's allowance.
- A Google account for Flow acting videos. This one is optional.

## Install
1. Unzip the kit anywhere, for example `C:\anim-kit`.
2. Open PowerShell in that folder and run:
   ```
   powershell -ExecutionPolicy Bypass -File .\setup.ps1
   ```
   It downloads and checks:
   - Rigby2D 0.6.2: the source and the portable editor, with its checksum checked;
   - the MediaPipe body-tracker model;
   - the Python packages, into `.venv`;
   - the Codex CLI.
   It ends with a self-check.
3. Sign in for the image tool: `codex login`.
4. Run the check again at any time: `.venv\Scripts\python tools\selfcheck.py`.

## Use
Open this folder in Claude Code and ask, for example:
- "Make a mascot: a grumpy pirate cat holding a spyglass. Start with the master drawing."
- "Rig the cat from the parts in work/cat/parts."
- "Animate a 4-second idle loop for the cat from work/cat/ref/idle.mp4."

Keep each character in `work/<name>/`.

## What's inside
| Path | What it is |
|---|---|
| `.claude/skills/studio-animation/` | The pipeline, step by step, with gates |
| `.claude/skills/image-cli/` | How to brief and review art |
| `.claude/skills/anti-slop-images/` | Reference study, style lock, brief template, AI-tells checklist, critic prompt and a measuring script |
| `.claude/skills/slot-sound/` | The sound pipeline, a sound card for each game, techniques and evidence. For Beanie Studio only: remove it and `library/sound/` before sharing the kit |
| `tools/sound/` | Cut, layer, measure and check sounds; `music_form.mjs` plays music in parts and jumps on a win. Its Python packages: `tools/sound/requirements.txt` |
| `library/sound/` | Slot sound research, and a guide to making audio with AI |
| `tools/codex_img.py` | Image tool: brief + reference pictures → PNG |
| `tools/rigby.mjs` | Runs the Rigby2D command line (`autorig`, `render`, `call <tool>`) |
| `tools/anim/track.py` | Video → body track (MediaPipe) |
| `tools/anim/apply_mocap.mjs` | Body track → keys on the rig |
| `tools/anim/push.mjs` | Makes captured motion bigger, layers breath and lean, closes the loop |
| `tools/anim/cartoon.py` | Pose-to-pose cartoon timing: anticipation, snap, overshoot, settle |
| `tools/anim/make_psd.mjs` | Part PNGs → layered PSD for AutoRig |
| `tools/anim/examples/` | Working settings files from our first character |
| `tools/rigby-templates/templates.py` | Move timing templates for Rigby2D scripts |
| `library/mascot/` | Research notes: how studios animate, cartoon rules, face rigs, the mascot template |
| `research/` | Dated studies of slot games, character movement, sound and maths. For Beanie Studio only: remove this folder before sharing the kit |
| `brand/beanie-studio-intro/` | The "Beanie Studio Presents" intro: live web version and videos. For Beanie Studio projects only |
| `library/style-rule.txt` | House style added to every image brief (flat 2D, no shading). Edit it to change the style |
| `kit.json` | Where the tools find Rigby2D, the editor and the model. Relative to this folder |

The notes use **Bun** as the worked example: a fat, lazy rabbit mascot holding a paint roller, the first character made with this pipeline.

## Rules the kit follows
- Motion comes from an acted video, then it's pushed into a cartoon. Never write body motion as formulas.
- Every moving part is a whole drawing. Never cut a part out of a picture by code, and never swap whole-body drawings.
- One move at a time: build it, check it, lock it, then start the next.
- Learn from top games, but never copy their characters, art, rigs or files.

## Licences
- Rigby2D: MIT or Apache-2.0.
- MediaPipe: Apache-2.0.
- The Codex CLI and Google Flow follow their own terms, under your own accounts.
- The Beanie Studio name, hat and intro in `brand/` are not licensed for use outside Beanie Studio.
- Pictures you make belong to you, under the image service's terms.
