# Music: instruments, form, and leaving the loop

## Why one loop fails
| Length before it repeats | Heard in 10 minutes |
|---:|---:|
| 30 s | 20 times |
| 60 s | 10 times |
| 2 min | 5 times |
| 5 min | 2 times |

Long songs cost megabytes and memory (21 MB unpacked a minute). So we do not make one long song. We make **short parts that never come in the same order**, and let the game's real events change them.
Good news from research: liking of music kept rising over 28 plays, while pictures wear out. Repetition itself is not the enemy. *The same thing happening whatever I do* is.

## The form
| Part | Bars | What it is |
|---|---:|---|
| A, B, C (calm) | 8-16 each | one groove, one chord plan. A has the hook thin, B moves it to another instrument, C drops the tune and leaves bass and drums |
| Rest | 4-8 | almost only bass, or room and one instrument. The ear recovers, the next part feels new |
| Lift | 1-2 | the ramp: drum fill, rising line, or everybody stops |
| Hot 1, Hot 2 | 8 each | whole band, the hook loud. This is the reward |
| Cool | 2-4 | the band steps down, last note rings |

All parts: same tempo, same home note, same recording session. 3 x 16 calm bars at 120 BPM are 96 s; with changing order and rests it is minutes before a player can sing along with the order.

`tools/sound/music_form.mjs` plays exactly this:
```js
const form = makeForm({ ctx, out: musicBus, song: { bpm: 120, hotParts: 2, restEvery: 4, parts } });
form.start();
// when the amount hits the board, and only if win > price and level >= 3:
fx('blow'); const at = form.win();   // audio-clock time of the jump, or null if already hot (it then stays hot longer)
if (at) slamAt(at);                  // optional: let the big number land on that beat
```
Calm parts take turns, never the same twice running; a win jumps within one beat into the lift; more wins keep it hot; it returns through the cool part. Part recordings may be longer than their bars: the tail rings over the next part, so no hole. Suspend the audio context when the tab is hidden. Test: `node tools/sound/music_form.test.mjs`.
Memory: unpack only the parts of the room you are in.

## Twelve ways to break a loop
Take three or four, not all.

| # | Way | How | Good for |
|---|---|---|---|
| 1 | Parts in changing order | above | base music |
| 2 | Layers on one clock | calm and full version run together, fade between them in 40 ms up, 900 ms down | small and middle wins |
| 3 | Jump on a win | lift, hot, cool | level 3 and up |
| 4 | The door | low-pass 700 Hz to 19 kHz | idle, tease, empty stage |
| 5 | Drop-out | bass and drums stop for 1-2 bars, tune goes on | every 32 bars, before a bonus |
| 6 | Song change | 2-3 songs take turns every 3 rounds of the loop, change on a full bar | long sessions |
| 7 | Win song | own piece 4-26 s, base stops | levels 4, 5, max |
| 8 | Stinger in key | 1-2 s phrase on top, music goes on | scatters, multipliers |
| 9 | New lead | same bars, another instrument plays the hook | each time the bonus grows |
| 10 | Key up | the whole band one or two steps higher | once per bonus at most, for the final spins |
| 11 | Half time | drums at half speed, same tempo | dark turn, last spin |
| 12 | Silence | everything off for 0.1-0.4 s | only before the biggest blow |

A composer with nearly 250 slots calls a sudden drop to silence before a major feature [stronger than any sound](https://igamity.com/talks/stellita-loukas).

## Changing over
| From, to | Do |
|---|---|
| Base to hot (win) | hit now, jump on the **next beat**. Bar lines are too slow: a bar at 120 BPM is 2 s. The hit covers the jump |
| Hot to base | wait for the end of the part, go through cool, 900 ms fade. Nobody should notice |
| Base to tease | close the door in 120 ms, music carries on behind it |
| Tease to bonus | door bursts open (20 ms) on the last scatter with the cheer |
| Tease to nothing | door opens slowly (350 ms). No comment |
| Base to bonus | three beats: **hit** (music cut or falls away), **ride** 1-4 s of the scene's own sound, **arrival** on beat one of the new song |
| Bonus to total to base | song ends on its real last chord, total, one breath of room sound, base part A |
| Song to song, same tempo | on the bar, 1.8 s equal-power cross-fade (GULLET) |
| Song to song, other tempo | never cross-fade. Ring-out, whoosh or door between them |
| Player returns after idle | press opens the door: they start the band |

Rules for every change: shared home note or a related key; the loud thing on the first beat; the old last note rings over the new start; one change at a time; bass never doubles.

Glue sounds, all recorded: drum fill, cymbal swell, reversed cymbal or reversed tail of the coming hit, tape stop, crowd breath, a prop of the theme (curtain, trapdoor, stamp). The theme's own prop is nearly always the best one.

## Instrument lab
**What decides an instrument:** can a phone play it (energy above 400 Hz), does it leave room for the hits, can you hear it 1,000 times, is it unexpected here. The table is OPINION and a starting list. The lab decides.

| Family | Gives | Phone | Danger |
|---|---|---|---|
| Upright bass, plucked | sly walk, space above it | overtones only: add finger noise | vanishes without body |
| Baritone sax, bass clarinet | dirty swagger, humour | good | crowds male voices and roars |
| Muted trumpet, trombone | cheek, stabs on wins | very good | tires as a constant lead |
| Open brass section | triumph | very good | too big for calm parts |
| Clarinet, bassoon | comedy, sneaking | good | cute if alone |
| Accordion, hurdy-gurdy, fiddle | tavern, drunk, folk | good | constant buzz; use in one place |
| Vibraphone, marimba | light, bounces, easy for hours | good | clashes with win notes: give wins another register |
| Music box, toy piano | creepy sweet | sharp on earbuds | worn out in horror |
| Strings, plucked | tension with humour | good | |
| Strings, bowed low | threat | weak | mud with roars |
| Choir | size, awe | good | everything epic sounds the same; keep for the peak |
| Hand drums, claps, snaps | groove without weight | good | |
| Big war drums | power | weak without attack | owner: not too much drum |
| Electric guitar | rock, speed | very good | owner: not as lead in dark fantasy |
| Synth bass, 808 | modern, streaming crowd | needs drive | masks the press |
| Banjo, slide, jaw harp | western, swamp | good | clichés; pair with a wrong partner |
| **Objects of the theme** | nobody else has them | choose | must keep time |

**Owner's ear so far:** sax and trumpets suit dark fantasy better than electric guitar or heavy drums; a bonus song leads and does not sit behind; no music-box-and-drone horror loop; the drunken tavern dance is his favourite; no high pinched sounds; clearly different styles per place.

**Method (about four short songs):**
1. Fix tempo, key, bars and the tune idea. Change **only the lead and band**.
2. Four tests of 30 s. Two from the expected family, one from the wrong world, one built on objects of the theme.
3. Cut 8 bars of each at equal loudness. Lay them under a real round: press, five stops, a small win, a big win (film a round as in `games/mr-chuckles/docs/SOUND.md`).
4. Measure: does the press still stand 6 dB above it? How much is left on the phone model? `song.py`: steady tempo, right key?
5. Give the owner the four clips with names, not scores. Ask one thing: which would you leave on?
6. If nobody hums or nods, the hook is weak, not the instrument. Change the tune.

A hook that works in slots: 3-5 notes, a gap after them, the same rhythm every time. Middle-strong offbeat rhythm gives the most pleasure and urge to move; very simple or very messy gives less ([study](https://doaj.org/article/743d9013fbde436999b78a244c718d37)).

## Tempo and key
- Choose tempo for the walk of the mascot and the length of the spin. Ours run from 90 to 140. Studies on tempo and betting give three different answers: do not use it as a lever.
- Easy bar lengths: 96 BPM = 2,500 ms, 100 = 2,400, 120 = 2,000, 125 = 1,920, 128 = 1,875, 150 = 1,600.
- Most dark live games sit in a minor key. Keep one home note across songs; another mood on the same note (D minor to D major) is a free surprise for a bonus.
- A plain losing spin never leaves a phrase hanging on purpose. A researcher describes [unfinished phrases on losses](https://www.20k.org/episodes/slotmachines) as a way to pull people into the next bet. We do not do that.
