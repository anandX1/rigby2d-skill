# Why slot sound feels good, and how we build it

24 December 2026, for MR. CHUCKLES. A small study: papers, sound designers' own words, and two live Stake games measured. Use it for every game.

## What the brain does
| Finding | Source | What we do with it |
|---|---|---|
| Dopamine comes twice: while waiting for the peak, and at the peak | [Salimpoor 2011](https://www.doi.org/10.1038/NN.2726), [2013](https://www.zlab.mcgill.ca/publications/docs/Science-2013-Salimpoor-216-9.pdf) | Every win has a wind-up, then a blow. Never the blow alone |
| Changing dopamine changes how much people enjoy music | [Ferreri 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6397525/) | Music is part of the reward, not wallpaper |
| Medium off-beat rhythm gives the most pleasure and urge to move; too simple or too messy gives less | [Witek 2014](https://doaj.org/article/743d9013fbde436999b78a244c718d37) | Swinging, steady grooves at one tempo |
| Pleasure is high when we were sure and get surprised, or unsure and get confirmed | [Cheung 2019](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/) | Same steps every win, but the size at the end is the surprise |

## What sound designers do
- A sudden drop towards silence builds more tension than one more layer ([Loukas](https://igamity.com/talks/stellita-loukas)).
- Small win: a short ding. Big win: fanfare and count-up ([Gambling News](https://www.gamblingnews.com/news/behind-the-scenes-how-slots-sound-design-is-heading-for-the-next-level/)).
- The win may sound bigger than it looks ([Push Gaming](https://www.pushgaming.com/blog/q-audio-spotlight-senior-audio-designer-greg-dugan-lead-composer-alex-dopierala.html)). Our limit: never on a result at or below the price.
- Music gets hotter with the action ([Silverback](https://slotbeats.com/featured/silverback-gaming-sound-steers-slot/)).
- Each scoring step pings higher and faster as the multiplier piles up ([Balatro](https://www.engadget.com/gaming/engadgets-balatro-of-the-year-2024-140021833.html)).
- Sound, shake and picture on the same frame; freeze 3 to 5 frames on the blow; keep heavy effects rare ([Slashskill](https://www.slashskill.com/game-feel-and-juice-the-complete-guide-to-making-your-game-satisfying/)).

## Measured in live games (listened to in memory, nothing kept)
| | Ganja Snail (50 sounds, 3.9 MB) | Hot Tub (9 files, 1.2 MB) |
|---|---|---|
| Calm music | 55 s loop, -17 dB | 24 s loop, 117 BPM, C, -15 dB |
| Hot music | twice as fast, same key, -11.7 dB | |
| Small frequent sounds | -22 to -28 dB, bright (3 kHz), rising pitch | |
| Win hits | -7 to -8.5 dB, 7 to 9 s, more than half deep bass | wild lands at -15.5 dB, full force in 20 ms |

**The lesson: about 20 dB between an everyday sound and a big win.** If everything is loud, nothing is a win.

Not covered: Arch Angel would not open for measuring. No good source found on build-up and drop in dance music.

## Eight more games, 24 December 2026 (for GULLET, the dark ones first)
Loudness = the strongest 0.4 s, except where marked (whole). Most pack every sound into **one file**.

| Game | Size | Music | Everyday, short | Middle | Big |
|---|---|---|---|---|---|
| Waylanders Forge ($6 bn bet) | 7.6 MB, 1 file | 61 s, B minor, -11.8 | -16 | -17 | -8 |
| Hellborn (butcher horror) | 7.7 MB | base 67 s, G minor, 99 BPM, **-24 (whole)**; three bonus songs of 30 s | -17, hits in 40 ms | -9 | -3 to -6, 5 s long |
| Lazy Vampire | 8.3 MB, 1 file | 29 s loops, -19 | -25 | -12 | -8.5 |
| Tongue Game | 6.2 MB, 1 file | 65 s, B minor, -20 | -20 | -14 | -7 |
| Fenrir Unchained | 5.4 MB, 1 file | 62 s, -30 | -24 | -22 | -15 |
| Underworld 2 | 3.6 MB, 57 files | base 56 s, bonus 53 s, **D minor**, -28 / -23 (whole), under it a room sound at -46 | reel stop -42 (whole), 84% deep bass | multiplier hit -24 | win signs -20 |
| Day Zero Outbreak | 5.5 MB, 92 files | base 30 s, only 15% bass, -18; the same song "highlight" -9.5 (whole) | | | **four win songs, all 9.4 s, -14 to -10** |

**What they share**
1. Minor key, one home note. Base music is calm and quiet; the game's sounds sit on top of it.
2. A reel stop is a soft deep thump, heard within 20-40 ms. It is felt, not listened to.
3. 13 to 25 dB from an everyday sound to the biggest one.
4. A big win is a song of its own, 4-9 s, and each size is louder than the last.
5. Bonus rooms have their own music, 5 dB hotter than the base.

## Words of the trade, and what we do
| Word | Meaning | In our games |
|---|---|---|
| Transient, body, tail | the first click, the weight, what rings after | every blow is layered from three recordings on one instant |
| Headroom | room left under the loudest level | a limiter at the end; big hits may use the last 6 dB |
| Loudness (LUFS) | how loud the ear finds it, not the peak | mobile target about [-18 LUFS](https://audiokinetic.com/en/mastering-a-game-with-wwise-part1) over a session |
| EQ slots | each sound owns a pitch range | bass: blows. Middle: voices, music. Top: ticks, sparks |
| Ducking | music steps back for a moment | 12 ms down, 200 ms back, only for real events |
| Reverb, dry and wet | the room around a sound | one shared room. Rare big sounds get it, everyday ones stay dry. A Nolimit City designer uses it on [99% of effects](https://d30fs6k224lpag.cloudfront.net/news/nolimit-music-day-interview-2023.html) |
| Panning | left to right place | each reel at its own place, at most 60% to a side. Deep bass always in the middle |
| 3D sound | near and far | near = loud, bright, dry. Far = quieter, duller, more room. True 3D (HRTF) is ["very expensive"](https://padenot.github.io/web-audio-perf/) and needs headphones: not used |
| Round robin | several takes in turn | three takes, small changes of pitch (over 10% sounds wrong) |
| Roughness | 30-150 Hz flutter, as in a scream | [goes straight to the fear centre](https://pmc.ncbi.nlm.nih.gov/articles/PMC4562283): only for the roar, never in a loop |

## Honest sound
- With sound on, players [remember 24% too many wins, against 15% in silence](https://uwaterloo.ca/news/news/music-gamblers-ears), because losses were played like wins. We never do that: at or below the price there is no win sound.
- "One more spin" comes from a press that feels good, a quick answer, and music nobody tires of. Never from a near miss or a promise.
- A Nolimit City composer's test for a loop: impactful, but [not annoying after a couple of hours](https://d30fs6k224lpag.cloudfront.net/news/nolimit-music-day-interview-2023.html).

## Light on phones
- An echo machine (ConvolverNode) is the dearest part: [very expensive](https://padenot.github.io/web-audio-perf/). One for the whole game, and none on weak phones.
- A song unpacks to about 21 MB a minute in memory (stereo, 44.1 kHz). Keep one song unpacked, let the last one go.
- Cheap phones answer a sound up to 150 ms late: the press must fire at once, before the server answers.

## Our recipe
1. One home note for the whole game. Win notes, tickets and fanfares share it, so nothing ever clashes.
2. The win ladder: string pulled tight, amount drops, one note per multiplier **going up**, wind-up, the blow, all lines gathered, total. The music steps back for the blow.
3. Two versions of the main song from one recording: calm for hours, full band for 12 seconds after a real win, on the same beat.
4. Five win sizes and four banner sizes, each longer and fuller.
5. Everyday sounds in three takes, never the same twice in a row.
6. Songs at 120 BPM: 16 bars are exactly 32 seconds, so loops never drift.

## Tools (`tools/sound/`)
| Tool | For |
|---|---|
| `listen.py <studio/game>` | measure a live demo, also games with every sound in one file |
| `kit.py` | cut, tune, layer, level, encode recordings |
| `song.py <file> <bpm>` | tempo, key and loudness bar by bar: where to cut a loop |
| `joins.py <loops>` | can you hear the loop start again? |
| `devices.py <clean folder>` | phone, laptop, earbuds test |

ElevenLabs costs: 4 takes of an effect 136 credits, a 1:25 song 1,275. Ask for several separate hits in one take. For fanfares ask for "a recording session" with silence between; take the better of two versions.
