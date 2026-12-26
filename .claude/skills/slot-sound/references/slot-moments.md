# A slot, moment by moment

[20K] = [slot sound designers and a researcher, interview](https://www.20k.org/episodes/slotmachines). [OURS] = measured or decided here, see [evidence.md](evidence.md). [OPINION] = our reading, try it and judge.

## Physical slot, online slot, playful game
We make slots that play like small games. Know what each parent gives, then choose on purpose.

| | Machine on a casino floor | Playful video game | What we take |
|---|---|---|---|
| Start | a lever or a big button you feel in the hand | tap answers at once | the press is a **real mechanical event** with weight, at 0 ms |
| Reels | clicks and thunks of metal | characters and things move | stops are made of *our* material: bone, wood, paper |
| Win | bells, "ding ding ding", coins hitting a tray | level-up, combo, power-up | steps that climb, then one blow. Coins only if the theme has coins |
| Between plays | the machine calls to people passing by | a living world | ambience and the mascot's small noises, never a call to bet |
| Body | loudspeakers around the head, a subwoofer in the seat [20K] | headphones or phone | fake the seat: overtones of the bass that a phone can play |
| Music | older machines were in C; that is no longer true [20K] | own theme, changes with the action | any key, but **one home note** for the whole game |
| Tempo | one cabinet designer wants 130-140, "something that drives" [20K] | follows the scene | groove by theme. Tempo is **not** a lever for more bets: studies disagree |
| Hours of play | first rule: "don't be annoying", nothing shrill [20K] | varied levels | parts that take turns, rests, soft everyday sounds |

**The mistake on each side:** too much machine gives the same bells as a thousand other slots. Too much game gives a busy soundtrack where a win does not stand out. A Nolimit City designer says it well: glitter and generic positive sounds are everywhere, so [surprise me](https://d30fs6k224lpag.cloudfront.net/news/nolimit-music-day-interview-2023.html).

## Every moment
Rank: 1 hero, 2 act, 3 surroundings, 4 low. Times are starting points.

| Moment | Rank | Its job | Sound | Never |
|---|---|---|---|---|
| Loading page | 3 | hold the theme | silence, or soft air after a touch | music that starts by itself |
| First touch | 2 | the machine wakes | one signature sound, then the band comes in | |
| **Press** | 1 | "I did that" | crack + body + short bass, 0.3-0.6 s, 3 takes. Owner likes a gunshot weight | waiting for the server |
| Reels turn | 4 | movement | almost nothing: air, a faint bed | a loop with a hum or whistle |
| Reel stops | 4 | counts the board in | soft deep knock, left to right, last one heavier | bright clicks |
| High symbol lands | 4 | small notice | its material, a touch brighter | a promise |
| Scatter lands | 1 | "one of three" | own sound, one step higher each | resolving the tune before the last one is down |
| **Tease** | 1 | hope | music behind a door, pulse, rise per reel, 1.5-2.5 s | on boards that cannot win it |
| Tease fails | 3 | let go kindly | music simply opens again | sad trombone, "so close" sound |
| Nothing won | - | rest for the ear | the music goes on | any comment |
| Paid at or below the price | 3 | inform | the plain tick of the balance | any win sound |
| Winning symbols connect | 1 | show the line | one note higher per symbol, on the home scale | same pitch for all |
| Multiplier | 1 | power | small murmurs, big is thunder. Step up per level, wind-up, then the blow | shrill high notes |
| Amount lands | 1 | the hit | 5 sizes, see levels below | two loud sounds at once |
| Count-up | 1 | how much | ticks that speed up, stop on the last figure | going on after the number stopped |
| Big win banner | 1 | the peak | short near-silence (0.1-0.4 s), hit, its own song 4-9 s | the base loop underneath |
| Bonus won | 1 | travel | three beats: hit, ride, arrival | cutting to the new song |
| Bonus runs | 1/2 | another place | own song, room and stops; hotter with what stands on the board | same mix as the base |
| Bonus total | 1 | result | above the price: fanfare. Below: a quiet close | celebrating a loss |
| Mascot acts | 2 | personality | on their contact frame, grunts travel better than words | a cartoon sound on every move |
| Mascot idles | 3 | alive | very quiet (-28), every 12-20 s, never two the same in a row | sleeping, snoring (owner) |
| Player away 45 s | 3 | rest | band goes behind a door or to ambience; the next press brings it back | calling the player back |
| Buttons, pages | 3 | touch | felt taps 0.05-0.2 s, -25 to -30 | a melody |

A studio does the last one as "Hey DJ, bring the beat back": [idle turns to ambience, the press returns the full band](https://casinobeats.com/2024/12/23/silverback-gaming-sound-experience/). It is a cheap, strong way to give the press power.

## Win levels
Always in times the **price paid**. Take the game's own levels if it has them. Default (Mr. Chuckles, `impact.mjs`): 0 at or below the price, 1 under 5x, 2 from 5x, 3 from 10x, 4 from 25x, 5 from 100x, max.

| Level | Effect | Music |
|---|---|---|
| 0 | none | unchanged |
| 1 | short hit, home note | unchanged. Small wins stay small |
| 2 | hit with body | full band opens under it for a few bars |
| 3 | wind-up and blow | lift, then hot part |
| 4 | 0.1-0.2 s of near-silence, layered blow, voice | short win song, back through the cool part |
| 5 | silence, blow, crowd or mascot | big win song |
| max | the only time this is ever heard | its own piece |

In a bonus nearly every spin wins, so raise the steps there or the show tires.

## Bets and modes
| | Sound | Never |
|---|---|---|
| Bet up, bet down | the same soft click both ways, a little higher or lower in pitch | a cheer or sparkle for betting more |
| Highest bet | the normal click | "power" sound |
| Buy page opens | a drawer, a door, a shelf of the theme | rising excitement |
| Buy confirmed | one heavy commit sound, the largest mechanical sound in the game | win colours: nothing is won yet |
| Raised-chance mode on | the room changes slightly (a lamp, a motor under the music) while it is on | a sound that says "you will win" |
| Turbo | press, last stop, wins. Shorter tails, same loudness | speeding recordings up until they squeak |
| Autoplay | press at half level, no idle noises, music parts keep changing | |
| Replay | the same as live | |
| Sound off | silence everywhere, and every moment still readable by eye | |

**Commit sound against win sound:** a commit is dark, dry and short with no note. A win is bright, has the home note and rings. If a player could mix them up, change the commit.

## Idea deck: sound as play
Draw three when making the worlds. All of them follow the real board only.

1. **The board is a drum kit.** Each column lands as another drum, so each spin is a fill.
2. **The win plays the tune.** Winning symbols play the notes of the hook. More symbols, more of the tune.
3. **The press is an instrument.** Three takes tuned to the chords of the song.
4. **The band is on stage.** The mascot's tools are the percussion: cleaver on the offbeat, stamp on the beat.
5. **One object does everything.** A whole game from a piano, a kitchen, a car.
6. **Wrong instrument, straight face.** A death-metal riff on a recorder. A serious sound on a silly act is funnier than a silly sound.
7. **Radio.** Every bonus is another station: turning the dial is the change-over.
8. **Rising floor.** The bass goes one step deeper with each multiplier.
9. **The gap.** The loudest moment starts with nothing at all.
10. **A crowd with an opinion.** Three people, not a stadium; they react only to real wins.
11. **The mascot hums** the hook while idle, and is out of tune.
12. **Reverse the room.** Base game dry and close, bonus huge. Or the other way round.
13. **Material change.** Wood in the base, glass in the first bonus, iron in the last.
14. **Signature word or noise** under one second, used only for one thing.
15. **Forbidden sound.** Decide what this game never uses (no coins, no bells, no riser) and solve it another way.

Repeated gags wear out faster than music. Leave minutes between them and change the ending [OURS].
