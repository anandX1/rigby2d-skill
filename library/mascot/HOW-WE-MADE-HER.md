# How we made a mascot that moves like a big studio's (our printer-shop slot, 18 December 2026)

The art director, after many rejected tries: "after so many time this is the exact thing i see in big studio animation".
This is the road there, the wrong turns included, so the next mascot starts at the end of it.

## The wrong turns (do not repeat)
| Try | What we did | Why it failed |
|---|---|---|
| 1 | Asked the image tool for a finished, posed, lit character | Barbie-like, too loud, light and shade everywhere. Every new pose was a new guess |
| 2 | Swapped whole pictures for each reaction | Engine reviewers failed the game for poor animation. Swapping pictures is not animation |
| 3 | Sat her on a stool and bent the one picture | Weight on nothing, one foot in the air, halfway between sitting and standing |
| 4 | Let the image tool invent the pose, then cut it up | Wrong poses, stray details, hidden parts missing, joints that did not line up |

What they share: **we let the picture decide, and then tried to make it move.** Big studios do it the other way round.

## The order that worked
1. **Study before drawing.** Watch 10 to 15 top mascots closely (screen-record their demos): where they stand, what moves, how far, how often ([POSE-STUDY](POSE-STUDY.md)). Measure; do not guess.
2. **Find the one rule in what you studied.** Ours: one attitude, one prop, one joke with the prop, feet never move, every reaction is the same body bigger, and it ends where it started.
3. **Write the character in two lines before any drawing.**
   - Attitude: she could not care less, until there is real money.
   - Prop: a paint roller across her shoulders. It is also how the game works: her ink opens the tiles.
4. **Pick the stance with the art director using rough guides**, not finished art. Three to four quick sketches, one chosen and locked: roller on the shoulders, right of the board, turned to it, both feet planted.
5. **Draw the blueprint ourselves** (a small script that draws each piece as exact shapes). Every piece is a closed shape with an exact outline and one flat colour. The pivots are written down, and limbs are drawn so no line shows across a joint. The approved face is kept as it is.
6. **Make the blueprint move in the real game before any finished drawing** (`toon/her.js`). If it does not move well as flat shapes, no artwork will save it.
7. **Then add pieces, still as blueprints** (`extras.py`): face pieces cut from the approved face at fixed places (eyes behind the lenses, lids, brows, five mouths), two extra hands, the tools, the outfits as colour swaps.
8. **Only then does the image tool trace** the blueprint (`trace.txt`), and `fit.py` rejects anything whose edges moved more than 5 px. Nothing is left to invent.
9. **Strict review by filming every move** (`toon/strip.py`), frame by frame, at the size the player sees. Example: at game size the crossed fingers read as a rude finger, so they were redrawn as a clear X.

## How the moves were found (the ideation)
Ask these questions for every game event. The answers became her moves.

| Question | Her answer |
|---|---|
| What is the character's joke? | Bored. The roller slips and she catches it without looking. She blows gum. Left alone too long, she falls asleep standing, and the gum bubble becomes her snore |
| How does the prop do the game's job? | She flicks the roller and its ink opens the winning tiles |
| How does each tool arrive *through her*? | It drops onto her roller's end. The weight nearly takes her down, then she flings it at the board |
| What can the prop do that nothing else can? | Roller tool: she plays it like a snooker cue down one row, then checks her nails until it comes home |
| What is the game's own visual pun? | It is a misprint: when a bonus starts, her colours slide apart like a bad print and snap back as a new outfit |
| How small can the big moments be and still read? | Poster done: whistle and thumb up. Last lock: crossed fingers, eyes shut |
| What is the one time she drops the act? | Max win: roller thrown out of the picture, ink rains, she really laughs, and the roller lands on her shoulders without a look |
| What does she do when nothing is won? | Carries on with her loop. Never sad, never mocking, never cheering a win at or below the price |

## The machinery (copy it)
- **Puppet, not pictures.** Hips → chest → neck → head, then two-bone arms and legs solved every frame. Feet stay on the floor, and the hands stay on the pole unless a move takes them off.
- **Moves are data** (`toon/acts.js`). Tracks of [second, value] that start and end at rest, laid over an idle loop that never stops. A new move is a few lines and needs no new art.
- **Overlap for free.** One sway every 3.25 s. Each part outward swings a little later, and springs make the head and the loose strap lag.
- **Face as pieces.** Eye whites and irises sit behind a plain head with the lenses cut out, and lids, brows and mouths sit on top. Blinks every 2-4 s, eyes look at the board on spins, and the mouth follows the old voice files (`greybox/audio/lips.json`).
- **Sounds come from what she does.** Gum pop, bonk, yawn, tool landing, voice: all reused from the rejected game.

## Where it lives
- Moving test: `http://localhost:5197/toon/` (`?moves` adds a button for every move).
- Rules this follows: [mascot template](template/MASCOT-TEMPLATE.md), [style rule](../style-rule.txt) (flat, no light).
