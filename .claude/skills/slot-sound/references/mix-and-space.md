# Mix and space

Working example with all of this: `games/mr-chuckles/game/src/sound.mjs` (ranks `TIER`, `DUCK`; rooms `SPACE`; round the head `PLACE`). Copy its structure into a new game, not its settings.

## The desk
```
effect -> own level -> left/right or 3D -> rank bus (hero | act | env | low) -> out -> phone tone -> limiter -> 0.88 -> speakers
                                    \-> room (one reverb)  \-> echo (only named sounds)
song parts -> music level -> duck -> door (low-pass) -> width -> out
```
- **Ranks:** hero 1.1, act 0.95, env 0.75, low 0.8 with a low-pass at 3.2 kHz. While a hero speaks the others step back (act 0.7, env 0.4, low 0.3).
- **Limiter:** threshold -4 dB, ratio 14, attack 2 ms, release 160 ms. It is a safety net. If it works all the time, the levels are wrong.
- **At most 16 sounds** at once, 5 that matter. Quiet ones give way.
- **Same sound again within 25-120 ms:** play it once, a little louder.

## Loudness steps (strongest 0.4 s of the file)
| Step | Level |
|---|---:|
| Room air | -46 to -33 |
| Buttons, stops, idles | -33 to -24 |
| Music, base (whole song) | -24 to -20 |
| Small event | -24 to -14 |
| Press | -14 |
| Bonus music (whole song) | -18 to -16 |
| Good win, beast arrives | -15 to -10 |
| Big events | -11 to -7 |

Session on a phone about -18 LUFS overall. In live games win sizes differ by only 1-5 dB: **bigger means longer, deeper and fuller**, not just louder.

## Techniques
| Technique | What the ear gets | Use in a slot | Settings to start | Cost, trap |
|---|---|---|---|---|
| **Layering** | one hit with weight and detail | wins, press, multiplier | weight, air, crack, theme. All attacks within 5 ms | two basses cancel: keep one below 120 Hz |
| **Ducking** | room for the hero | wins, tease, voice | down in 12 ms, back in 200 ms. 0.5 for a press, 0.3 for a smash, 0.22 for a total | pumping if every sound does it |
| **Pre-silence** | the blow doubles in size | level 4 and up | 100-400 ms of music at 0-0.1, tail of the room stays | rare, or it reads as a fault |
| **EQ slots** | everything stays clear | whole game | bass: blows. 200-2k: music, voices. Above 3k: ticks, sparks | cut before you boost |
| **Phone bass** | weight without a subwoofer | every heavy hit | `kit.carry`: overtones at 330-1500 Hz | too much is a buzz |
| **Reverb: room** | where we are | one per place | see rooms | everyday sounds stay dry |
| **Reverb: throw** | importance | only the last hit of a win | send up to 0.12-0.3 for that sound | washes out fast play |
| **Reversed tail** | something is coming | into a title, a bonus door | 0.5-1.5 s, ends exactly on the hit, recorded | only for things already decided and shown |
| **Echo in time** | playful, spooky answers | laughs, multiplier notes | one beat or 3/4 beat, feedback 0.2-0.4, low-pass 2-2.6 kHz, left then right | with songs of another tempo it stumbles |
| **Left-right** | the board is wide | each column at its place | at most 60% to a side | bass and voice in the middle |
| **3D, round the head** | someone walks behind you | one or two rare events per bonus | `PannerNode`, HRTF, path below | see 3D |
| **Near and far** | depth without headphones | who is in front | near: loud, bright, dry. Far: quiet, low-pass, more room | |
| **Width** | bonus opens up | wide for a full house, narrow for a box | 0.65 narrow, 1 plain, 1.3 wide | check in mono |
| **The door** (low-pass) | outside, waiting, underwater | tease, idle, empty stage | 420-700 Hz shut, 19 kHz open | |
| **Pitch ladder** | progress | symbols, multipliers, scatters | steps of the home scale (C D E G A). Over 10% change of a voice sounds wrong | high end gets shrill: start low |
| **Rate rise** | faster, tighter | wind-up before a blow | `kit.rise(x, 1, 1.6)`, 0.6-1.2 s, cut dead | |
| **Round robin** | alive | anything heard often | 3 takes, never the same twice, pitch ±2-6% | |
| **Roughness** (30-150 Hz flutter) | fear | the monster's roar | in the recording itself | never in a loop |
| **Endless rise** (Shepard) | tension that does not end | a long tease | layers an octave apart, fading in below and out above, from recordings | it must land on something real |
| **Drive, tape** | dirt, age | theme colour | in the prompt: "tape saturation" | |
| **Tape stop** | sudden end | leaving a bonus, a joke | `kit.rise(x, 1, .3)`, 0.4 s | once per game |
| **Air** | the place exists | under everything | recorded room, -46 to -33, another one per bonus | hiss on phones |
| **Freeze** | sound and picture are one | levels 3-5 | 3-5 frames on the contact, sound does not stop | |

## Rooms
One place, one room. From Mr. Chuckles:

| Place | Echo length | Gap before it | Colour | Band | Feels like |
|---|---:|---:|---|---|---|
| Base | 1.1 s | 12 ms | dull | width 1 | small theatre, dry, heard for hours |
| Midnight bonus | 2.9 s | 34 ms | dark | 1.2, drifts slowly | empty house |
| Full-house bonus | 2.1 s | 24 ms | bright | 1.3 | crowd |
| Box bonus | 0.5 s | 3 ms | dull | 0.65 | under the floor |

A longer gap before the echo means a bigger room. One reverb machine at a time, none on weak phones. Better still, bake the room into the recording when a sound lives in only one place (GULLET does): free at run time. One slot designer calls reverb their ["best friend"](https://d30fs6k224lpag.cloudfront.net/news/nolimit-music-day-interview-2023.html) and puts it on 99% of effects; ours stays off the everyday sounds because they repeat every 4 seconds.

## 3D sound
- Works **only on headphones**. On a phone speaker fall back to plain left-right. A web page cannot know which one is in use, so nothing important may depend on it.
- HRTF is ["very expensive"](https://padenot.github.io/web-audio-perf/): one or two sounds at a time, short, never music, never on phones.
- Up, down, front and back are easily mixed up with a general head model. **Movement** and a little room make it believable: let the sound travel, do not park it behind the player.
- Bright, rattling sounds show the way. Deep ones do not: keep them in the middle.
- Good uses: a laugh that walks once round you, roses thrown over your head, a crowd behind, a hand coming down from above.

```js
// one effect with place, room and ducking. hero: Set of names. room: { into }. music: { duck: GainNode }
function play(ctx, buffer, { out, room, music, pan = 0, path = null, wet = 0, vol = 1, duck = 0, phone = false, at = 0 }) {
  const t = Math.max(ctx.currentTime, at), s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = buffer; g.gain.value = vol; s.connect(g);
  let end = g;
  if (path && !phone) {                       // path: [[x, y, z], ...]  x right, y up, z behind. Walked from first to last point
    const p = ctx.createPanner(); p.panningModel = 'HRTF'; p.rolloffFactor = 0; g.connect(p); end = p;
    path.forEach((v, i) => ['positionX', 'positionY', 'positionZ'].forEach((k, a) => i ? p[k].linearRampToValueAtTime(v[a], t + buffer.duration * i / (path.length - 1)) : p[k].setValueAtTime(v[a], t)));
  } else {
    const p = ctx.createStereoPanner(); p.pan.value = Math.max(-.6, Math.min(.6, path ? path[0][0] : pan)); g.connect(p); end = p;
  }
  end.connect(out);
  if (wet && room) { const w = ctx.createGain(); w.gain.value = wet; end.connect(w).connect(room.into); }
  if (duck && music) { const d = music.duck.gain; d.cancelScheduledValues(t); d.setTargetAtTime(duck, t, .012); d.setTargetAtTime(1, t + buffer.duration * .85, .2); }
  s.start(t); return s;
}
// his laugh walks once round the head, starting on the right:
const round = Array.from({ length: 13 }, (_, i) => { const w = i / 12 * Math.PI * 2; return [Math.cos(w), .2, Math.sin(w)]; });
```

## One win, on the clock (level 4)
| ms | Picture | Sound |
|---:|---|---|
| 0 | line lights, symbol by symbol | notes climb, 70-120 ms apart |
| 500 | multiplier winds up | wind-up rises, music behind the door |
| 1,000 | everything holds | music to 0.1, only the room rings |
| 1,150 | number slams, 4 frames frozen | layered blow in the middle, reverb throw, duck 0.22 |
| next beat | count-up starts | lift, then win song |
| last figure | number stops | ticks stop, last chord |
| +1 s | board is free | cool part |
Players may tap to skip: then stop the ticks, play the last chord, no pile-up.

## Loading
1. **With the pictures, one packed file:** press, stops, buttons, small wins, scatter, tease, three mascot noises, first calm part. Unpacked before the first bet.
2. Straight after: big wins, hot parts.
3. One pack per bonus, ready before its door opens; the title card may wait up to 2 s.
Pack loader: `soundsAhead` in `games/mr-chuckles/game/src/sound.mjs` (it answers each sound by itself if the pack fails). Unlock the audio context on the first touch, resume it when the tab returns, use `.ogg` with `.mp3` as the spare. Raise the version number after each change, or returning players hear the old set.
