# Making the sounds in ElevenLabs

Read on their own pages on 26 December 2026. Check the marked dates again before relying on them.

## Facts
| | Sound Effects | Music |
|---|---|---|
| Model | **SFX v3**, `eleven_text_to_sound_v3` | **Music v2.5**, `music_v2_5` |
| Old one ends | v2: 1 March 2027 | v1: 31 January 2027 |
| Length | 0.1-30 s | 3 s to 10 min |
| Prompt | 450 characters on the website | text, or a plan of up to 30 sections |
| Per press | 4 versions | choose the number |
| Settings | prompt influence, default 30%. We use 50% | instrumental on |
| Loops | the loop switch works **only on v2** ([Nov 2026](https://elevenlabs.io/blog/sfx-v3-for-developers)). Make loops ourselves: `kit.seam` | cut whole bars, or a glue section |
| Download | WAV 48 kHz | best quality offered |
| We paid | 4 versions of 10 s: 136 credits | 1:25: 1,275. 0:45: 675 |

If the API is ever used, name the model each time: it still picks the old one by itself. The API needs the owner's key, which only the owner enters.
Sources: [effects](https://elevenlabs.io/docs/overview/capabilities/sound-effects), [music prompting](https://elevenlabs.io/docs/overview/capabilities/music/best-practices), [plans](https://elevenlabs.io/docs/eleven-api/guides/how-to/music/composition-plans).

## Licence: say it once before a release
- The [use policy](https://elevenlabs.io/use-policy) (9 October 2026) bans "operating or facilitating real-money gambling". The owner knows this and chose ElevenLabs on 16 December 2026. Do not argue it again. No written permission exists; a draft request is in the main Stake repo.
- [Music terms](https://elevenlabs.io/music-terms): the Starter plan covers an "indie game": under $500,000 earned by the game and under $1,000,000 a year by the company. Above that there are 60 days to change plan.
- Never an artist, song, label or game name in a prompt.
- Keep every prompt, take number and date in `games/<game>/audio/PROMPTS.md`.

## Working on the website
The owner's account, in the built-in browser. The owner signs in and presses Save when a window asks. Before generating, tell them roughly how many credits it takes. Turn automatic prompt rewriting off. Save takes as `audio/raw/takes/s_<name>.wav`. Choose by measuring the takes, then download only winners.

## Effects: two recipes
**A. Hero (press, roar, blow, thunder): one event, one recording.**
> One [single event] of [who or what, how big]. It starts with [attack], swells into [body], and dies away in [room]. Cinematic film sound, huge, close to the microphone, starts immediately. No music, no words, no [what usually sneaks in].

Worked: *"One enormous lightning bolt strikes right in front of you. An instant tearing electric crack, then an explosive thunder blast with a body-shaking deep boom, then long rolling thunder. Cinematic film sound, starts immediately, terrifying power. No rain, no music."*

**B. Everyday sounds (stops, ticks, coins): a small scene with many hits.**
> [Person] does [one small action] with [object, material], one at a time. Each is one short [three adjectives] [sound], no ringing. Nine separate knocks, with a full second of silence between them. Very close and dry, nothing else in the room.

Worked: *"A puppet maker sets chunky carved wooden pieces down on a hollow wooden stage floor, one at a time. Each is a short, round, friendly knock..."*

Exact counts are not always followed: ask for more than you need, cut the best.

**Rules**
1. Describe an action in a place, not a job in the game. "Win sound" gives the average of everything.
2. Order of words is the order of events.
3. Real objects 50-70% influence, fantasy 30-40%.
4. Change one word and try again: "arguing" worked where "fighting" failed, says ElevenLabs.
5. Four bad versions: change the prompt, not the number of tries.
6. Voices: noises, not words. *"A mischievous wooden dummy laughs with its jaw clacking. First three short giggles, then three wild cackles..."*
7. Real things that are *not* the object often sound better: a crab on sand is a toothpick in rice, says a [slot sound designer](https://casinobeats.com/2024/12/23/silverback-gaming-sound-experience/).

**Prompt starters by moment** (put your theme's material in the brackets)
| Moment | Start from |
|---|---|
| Press | [bolt, latch, stamp] cracks back like a gunshot and in the same instant [door, press] slams with one deep boom |
| Reel stop | thick [bone, wood, tin] tiles dropped flat, one short solid knock each |
| Line of symbols | one single key of [toy piano, iron bell, glass], always the same note, left to ring |
| Wind-up | [clockwork, rope, motor] tighter and tighter, about to burst, then stops dead |
| Blow | giant hammer on [floor of the theme], boom, crack and short ring in one hit, each harder than the last |
| Count-up | tiny dry [button, bead, coin] clicks, one at a time |
| Tease | heartbeat and [wheel, chain] turning, slowly rising, no ending |
| Bonus door | [jaws, curtain, vault] grinds and opens with one enormous boom |
| Crowd | a small [pub, theatre, pit] explodes with joy all at once |
| Room | the empty [place] at night, far away, steady, no events |

## Music: ask for the form
**Decide five things or it picks the average:** genre, mood, instruments, tempo, era. Then room words (close-mic'd, bone-dry, plate reverb, tape), then what is forbidden.

**Way 1: one text, stages by time.** Proven in three of our games: calm and hot come from one performance.
> [Scene in one sentence, with somebody in it.] Exactly [120] beats per minute, [C minor], perfectly steady from the first beat to the last. For the first [48] seconds only [bass, brushes, clarinet] play a sly, simple four-note tune, relaxed, full of space, good to leave on for hours. Then one short drum fill, a crash, and without changing speed or key the whole band plays the very same tune, twice as big: [brass, tuba, claps]. Front and centre, not background music. No intro, no break, no ending. Instrumental.

**Way 2: sections.** On the website open the song, "+ Add Section", set length and styles for each. In the API it is a plan. Lengths are kept by the model, so make each one whole bars. A section is at least 3 s, so record a 1-bar lift as 2 bars. Not tried by us yet: check the first result with `song.py`.

| Section at 120 BPM, C minor | Bars | ms | Include | Exclude |
|---|---:|---:|---|---|
| [A calm] | 16 | 32000 | six or seven styles incl. "120 BPM", "C minor", "only upright bass, brushes and clarinet", "four-note hook" | vocals, crash cymbals, fade in, full band |
| [B calm] | 16 | 32000 | "same groove", "vibraphone takes the hook" | brass, build-up |
| [C calm] | 16 | 32000 | "bass and brushes only", "no melody" | melody |
| [Rest] | 4 | 8000 | "bass alone, room tone" | drums |
| [Lift] | 2 | 4000 | "drum fill, rising brass" | ending |
| [Hot 1] | 8 | 16000 | "full band, loud hook, trumpets, claps" | quiet, sparse |
| [Hot 2] | 8 | 16000 | "full band, trombone answers the hook" | ending |
| [Cool] | 4 | 8000 | "band steps down to bass and brushes" | fade out |

The first section sets the sound of the whole song: give it the most styles. Keep `context_adherence` high.
**Repair:** regenerate only the bad section and keep the rest. **Second song for a bonus:** give our own base song as Audio Reference (about 30 s; it copies feel, not notes).
**Glue loop:** part A, 3-4 s of new "smooth transition", part A again; cut from the middle of the first A to the middle of the second.
**Fanfares:** *"A recording session... eight separate short victory fanfares, each clearly bigger than the one before, with two full seconds of complete silence between them. All in D."*

**What went wrong before:** GULLET's songs came out at 90 BPM whatever was asked: measure, then build on what you got. A song came out in C sharp: tune it to D with `kit.speed`. A "calm first half" that was only a drone: ask for a beat and a tune in it. Mood words like "unsettling, empty" gave background: ask for "impossible not to nod to".

## From take to game
1. `T takes.py <folder>`: every hit with start, length, weight and note.
2. `T song.py <file> <bpm>`: true tempo, first beat, key, loudness bar by bar: where to cut.
3. `build_sound.py` of the game, on `kit.py`: `hit` (cut on the attack), `part`, `mix` (layers), `master(x, target, most=-6)` (level, bass in mono, phone body), `seam` (loop), `save` (clean WAV, ogg, mp3). Example: `games/mr-chuckles/audio/build_sound.py`, heroes in `hero.py`.
4. Listen-by-number for each winner: starts within 45 ms, no voice or hiss at the end, right note, body on a phone.
5. Raw takes stay in `audio/raw/` so any sound can be cut again.
