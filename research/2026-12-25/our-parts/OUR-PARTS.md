# What Beanie Studio already has, and how long things really took

Written 25 December 2026, about 04:10. Read only. No game, browser or build was run. "Ready" means the code is there and games use it. It does not mean I tested it today.

## 1. Reusable parts

The full table with paths is in [parts.csv](parts.csv).

**Ready to reuse**
- `studio/ui`: controls, menu, bonus page, settings, Stake server link, currencies, social wording, message cards, reconnect, replay, brand intro. Used by GULLET and MR. CHUCKLES. About 630 lines.
- `studio/tools/mock_rgs.py`: a stand-in for Stake's server.
- Maths lab, maths atlas, image tool, cut tools, top-game study tool, name check.

**Works, but each game has its own copy (tidy this first)**
- Rig runtime: three copies of `rigby2d-pixi-0.5.1.mjs`, all a little different.
- Upload builder: one per game.
- Sound player: one per game. Only CHUCKLES packs its effects into one file.
- Low-end mode: Missprint and GULLET have one. I found none in CHUCKLES.
- Loader and game tests.

**Not reusable**
- Art, rigs, moves, symbol effects, win screens, bonus scenes, sound recordings, the maths rules engine.
- These are the things reviewers have failed us on.

Missprint does not use the shared kit. It keeps the older code the kit was taken from.

## 2. Real time per game

**How hours were counted.** I sampled the time stamps in the Claude session files on this PC and counted the quarter hours with work in them. Each file is assigned to the game it mentions most.
- This is session time, including long unattended runs. It is **not** the owner's time, which is unknown.
- It is a floor. Sampling misses some gaps, and Codex and Antigravity work is not counted.
- It cannot be split by stage. Stage dates below come from commits, file dates and notes.

| Game | Session hours (at least) | Dates | Result |
|---|---|---|---|
| Missprint | 68 | 12 to 25 Dec | Not published twice (17, 24 Dec) |
| Butcher vs Glutton | 19 | 22 to 25 Dec | Uploaded to Studio, not submitted |
| MR. CHUCKLES | 20 | 22 to 25 Dec | Uploaded to Studio, not submitted |
| Dung Roller | 58 (about 5 of them Dung Roller 2) | 22 Nov to 7 Dec | **Approved 6 Dec, live** |
| Sink or Roll | 44 | 30 Nov to 11 Dec | Not published 8 Dec |
| Shoji Strike | 21 | 17 to 22 Nov | 5.3 of 9, not published |

About 71 more hours could not be tied to one game (research, studio tools). Zero Rizz took another 24 hours and has not shipped.

Stage dates. "(g)" marks a guess.

| Game | Idea | Maths | Art | Rig and moves | Front end | Sound | Upload | Review |
|---|---|---|---|---|---|---|---|---|
| Missprint | 12 Dec | 12-17 Dec, again 24 Dec | 12-23 Dec | 12-21 Dec | 14-24 Dec | 16, 19, 23 Dec | 17, 24 Dec | 17 and 24 Dec |
| Butcher vs Glutton | 22 Dec | 22, 23, 24 Dec | 22-24 Dec | 22-25 Dec (g) | 23-25 Dec | 24 Dec | 24 Dec 23:45 | own review 24 Dec |
| MR. CHUCKLES | 22 Dec | 22, 23, 24 Dec | 22-23 Dec | 22-23 Dec | 22-25 Dec | 24-25 Dec | 24, 25 Dec | own review 24 Dec |
| Dung Roller | 22 Nov | 22 Nov to 7 Dec | 23-27 Nov | 25-27 Nov (g) | 22-28 Nov | 27-28 Nov | about 28 Nov (g) | approved 6 Dec |
| Sink or Roll | 29 Nov (g) | 1-7 Dec | 1-7 Dec | 2-7 Dec (g) | 1-11 Dec | 2-3 Dec, 11 Dec | about 7 Dec (g) | 8 Dec |
| Shoji Strike | before 17 Nov (g) | 17 Nov | 17-21 Nov | 18-21 Nov | 17-21 Nov | 21 Nov | 21-22 Nov | 22 Nov |

## 3. Where time was lost

| What was redone | How often | Why |
|---|---|---|
| Missprint maths | B9 then B9h to B9s (13 named versions), an earlier B8 dropped, then retuned 24 Dec | Feel changes after each play; two Stake maths rules found late (90% empty rounds, 100k rounds a mode) |
| Missprint mascot | 3 characters (operator, raccoon, rabbit), rabbit rebuilt front-on | Character chosen by building it; moves made from formulas |
| Missprint look | at least 3 (print, cartoon, semi-real) | No full screen approved first |
| Dung Roller maths | v1 to v19 | v13 to v19 were made after approval and can never ship |
| Sink or Roll maths | v1 to v6.1 | No proven reference copied first |
| Sink or Roll art | sprites, then 3D ships | Same |
| Art rolls | owner rejected many (GULLET monsters, first two tiles; piece cuts patched by code) | Weak or missing references; watered-down results called better |
| Sound on the live server | same fault in 2 games, likely 3 | Only tested on localhost; effects arrived 7 to 15 s late and were dropped |
| Uploads | Missprint thread still showed old versions; GULLET front published before a fix; CHUCKLES at v3 | Upload before the last check |
| Rejections | 4 failed reviews plus 1 refused update | Poor animations (all four failed reviews), low quality assets, sound |
| Shelved work | Zero Rizz, Gym Gran, Gravity Gone | Build started before the idea was settled |
| No commits | last commit 16 Dec | GULLET and CHUCKLES are not in git. Old versions are kept by hand in `locked/` folders |

### Ten rules that would have saved the most time

1. Approve one full-screen picture and one style before making any asset.
2. Copy a proven game's maths and flow first. Change one thing at a time.
3. Run every Stake maths check early: under 90% empty rounds, 100,000 rounds a mode, all checks green.
4. Never touch maths after approval. Do not even start.
5. Start the mascot and the main moves first. One move at a time, from a performance, beside a top game.
6. Draw each piece whole and for the rig. Never patch art with code.
7. Test on Engine's own server with an empty cache in week one. Load all effects in one file on the loading screen.
8. Build the upload folder daily and walk the whole Stake checklist on it.
9. Fix shared things in `studio/`, not in a game's copy.
10. Commit at every locked step.

## 4. What can run in parallel

**Can run side by side**
- Research, idea cards, reference study.
- Maths design and book building (watch the CPU; heavy builds can go to the helper PC).
- Front-end code for separate games, as long as only one session edits `studio/ui`.
- Writing rules pages and Studio texts. Waiting for review.

**Cannot, or only in turn**
- **Owner approvals.** Every picture, name, maths lock and submission waits for one person. This is the main limit (my judgement).
- **Image generation.** One run at a time, one roll by default (owner rule). Four games share one queue.
- **Animation.** One move at a time, shown and locked (owner rule). In practice one queue too.
- **This PC.** 16 GB, at 100% now. Simple file commands took over two minutes tonight. Browser films and smooth tests give false results under load, so run them alone.
- **New Releases.** One game per studio per week (Engine rule, see `docs/research/category-dec25/B-how-engine-works.md`). Four games need at least four weeks of release slots.
- **Approval queue.** Our notes say one game at a time until a first game is live, then five. Dung Roller is live, so five should apply. Confirm in Studio.

## 5. What is left on the three unfinished games

### Butcher vs Glutton
1. Upload and publish the front end again. The last note (24 Dec 23:45) says Studio's version is from before the knife fix, and code changed up to 00:49 on 25 Dec. The upload folder was rebuilt 00:50.
2. Fix sound loading (from code reading, not measured): 92 sounds, only 13 fetched ahead. Pack them as CHUCKLES does and load on the loading screen.
3. Play all four modes on Engine's server with an empty cache.
4. Try a real phone.
5. Run the full checklist on the new upload folder.
6. Owner calls: gore (cleaver, blood, heart in a jar), game name not on the play screen, no own max win scene, final yes on maths (v1 in Studio passed 6 of 6; I infer it is v3.2).
7. Set approval versions by hand and submit, on the owner's yes.

Done already: Studio page, tile, cover, banner, texts, reviewer note, replay IDs (`games/gullet/docs/STUDIO-TEXTS.md`).

### MR. CHUCKLES
1. Upload the newest front end (360 files, effects in one file). Publish it.
2. Time the sounds on Engine with an empty cache.
3. Play all five modes there (base, ante, encore, show, strings). Check maths in Studio matches `math/publish`.
4. Try a real phone and a weak one. There is no low-end mode that I found.
5. Tagline, description, reviewer note and replay IDs: I saw no file for these. Tile layers and banner exist in `art/tile/final`.
6. Name check: listed as left in `docs/FRONTEND.md`; it may be done.
7. Run the checklist, set versions, submit on the owner's yes.

### Missprint
1. Locked until **27 Dec 21:33**.
2. **Poor animations**, ticked in both reviews. This is the main job and it is art work, not code.
3. **Bad sound design.** `greybox/sound.js` drops any sound more than 0.25 s late and has no one-file pack. It was last changed before the rejection, so the fault is still there. Music is 30 s loops.
4. Rebuild with `tools/build_stake.py`, upload as front v5, test on Engine, set approval versions by hand, resubmit. Maths v4 can stay.
5. Real phone test. Owner or reviewer judgement on content and distinctness.

## 6. Hours for one new slot that reuses all it can

Session hours to a **published** game, not owner hours. Owner hours are unknown. These are estimates, not measurements.

| Case | Session hours | Calendar days | What it means | Evidence |
|---|---|---|---|---|
| Best | 18 | 3 | Passes first time | GULLET 19 h and CHUCKLES 20 h reached an upload, partly while the kit was still being made. I take a little off for the finished kit (guess). Neither has passed review yet |
| Normal | 35 | 7 to 10 | One fail, one rework, then pass | 19 to 20 h build, plus about 15 h rework and a 3 day lock. Missprint spent about 36 h more between its first and second review |
| Bad | 70 or more | 15 or more | Two fails or a new theme | Missprint: 68 h and still not through. Dung Roller, our only pass: about 54 h of its own and 15 days |

Honest reading: we have no proof yet that a three day build passes review. Plan on the normal case.
For four games: about 140 session hours in the normal case (4 x 35). Run them staggered, because art, animation and approvals queue behind one another.
