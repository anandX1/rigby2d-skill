---
name: slot-sound
description: Use when planning, researching, making, mixing, fixing or reviewing sound or music for any slot or casino game in this repo - spin press, reel stops, wins, multipliers, tease, bonus songs, mascot voice, ambience, ElevenLabs prompts, instrument choice, loops that get boring, music that should change on a win, reverb, 3D or left-right sound, ducking, loudness, phone speakers, late or missing sounds, or a review note such as "bad sound design".
---

# Slot sound

**The test for everything here:** with closed eyes, the player knows what happened, how big it was and where they are. (A slot sound chief says the same: [20k.org](https://www.20k.org/episodes/slotmachines).)

A slot is a small machine that is pressed hundreds of times. So its sound has two jobs that pull apart: **never tire the ear** on the 95 quiet spins, and **hit hard** on the few that matter. Most mistakes come from doing only one of them.

Paths starting with `games/` are in the main Stake repo, not here. The sound tools need `.venv\Scripts\python -m pip install -r tools/sound/requirements.txt` and ffmpeg.

In commands below, `T name.py` means `python -X utf8 tools/sound/name.py`. Each game keeps its answers in `games/<game>/audio/SOUND-CARD.md`, copied from [SOUND-CARD.md](SOUND-CARD.md).

## Rules that never bend
1. **At or below the price paid: no win sound.** No chime, no sparkle, no hot music. A short neutral sound is fine. For a bought bonus the price is the price of the bonus.
2. **Sound follows what is already on screen.** Nothing hints at a result. A tease runs only when the real board can still win it, and always, not only when it will hit.
3. **Bet size never changes how good a win sounds.** 10x sounds the same at $0.10 and at $100. Raising the bet gets no reward sound.
4. **Recordings only.** No tones or noises made by code (owner). Code may cut, tune, layer, place and mix.
5. **Owner's order of importance:** press and wins first, mascot second, symbol drops last and lowest.
6. **Late is worse than silent.** First-spin sounds are ready before the first bet on the live server with an empty cache.
7. Other studios' sounds are for measuring only. Never copy, sample or name them, or any artist, in a prompt.

## The work, in order
Do not skip to generating. Each phase fills a part of the sound card.

### 1. Understand this game
Read the game's design, maths and moment list. Fill card part 1: the feel in five words, modes and prices, seconds per spin, win levels, who the mascot is, what each bonus is as a *place*. Count from the real books how often each moment happens in 100 spins. **Often = short, quiet, dry. Rare = big, long, wet.**
Read [slot-moments.md](references/slot-moments.md): physical slots against playful games, every moment with its sound, bets, buys, turbo.
Ask the owner only what cannot be found, three questions at most, with a suggested answer.

### 2. Research
- **Three live slots** near this game: `T listen.py <studio/game>` measures them (numbers only, nothing kept). Note press, stop, win sizes, song length, key, tempo, and what changes on a win.
- **Three things that are not slots** with the right feel: a film scene, a toy, a machine, a street band. This is where a fresh sound comes from.
- Look first in [evidence.md](references/evidence.md): what is measured, what is proven, what is only opinion. Do not repeat that work.
- Stop when you can finish this sentence: "Games like this all do ___, so we do ___ instead."

### 3. Ideas: three sound worlds
Write three different worlds, not three versions of one. Each has: one sentence ("the print shop is the band"), three or four **materials** everything is made of, a lead instrument, a home note, a groove, one **signature sound** nobody else has, and one joke. Use the idea deck in [slot-moments.md](references/slot-moments.md).
Score 1-5: fits the theme, new among the games studied, survives 1,000 spins, clear on a phone speaker, funny or thrilling. Give the owner the three as one line each, with your pick. **Stop for their choice.**

### 4. Instrument lab
Do not guess the instruments. Make short tests of the same tune with different leads and hear them under the real press and win. Method, instrument table and scoring: [music-and-transitions.md](references/music-and-transitions.md). Winner and losers, with reasons, go in the card.

### 5. Music that leaves its loop
Never ship one loop. Build a **form**: calm parts A, B, C that take turns, a rest, a lift, hot parts, a cool-down, and one song per bonus. On a real win the hit lands at once and the music jumps on the next beat. Ways to break a loop, every kind of change-over and the ready player (`tools/sound/music_form.mjs`): [music-and-transitions.md](references/music-and-transitions.md).

### 6. Effects
Work down the owner's order. **Wins are stacked** from 3-4 layers (weight, air, crack, theme). **Jokes are one clean sound.** Tune everything with a pitch to the home note. Three takes of anything heard often. Prompts, settings, costs, licence: [elevenlabs.md](references/elevenlabs.md).

### 7. Mix and space
Rank buses, ducking, loudness steps, reverb per room, left-right, 3D, echo, filters, silence: [mix-and-space.md](references/mix-and-space.md). Give every bonus its own room.

### 8. Put it in and check
1. Place each sound on the contact frame: at contact or up to 40 ms before, never after.
2. `T check_set.py <audio folder>`: loudness steps, win sizes, takes, song length, peaks, phone, weight in MB. Fix or explain every line.
3. `T devices.py <clean folder>` for phone, laptop, earbuds. `T joins.py <loops> --len <loop seconds> --bar <240 / tempo>` for loop joins.
4. Live server, empty cache, slow phone profile: 50 spins and every bonus. No sound dropped, none later than 0.1 s.
5. **You cannot hear.** Say so. Numbers find faults, they do not prove that it sounds good. The owner listens on a phone: 20 spins, one win of each size, each bonus, then 10 minutes of base play. Write their words in the card.

## Starting numbers
Measured in 12 live games or set by the owner; details in [evidence.md](references/evidence.md).

| Thing | Start with |
|---|---|
| Everyday sound to biggest win | 13-25 dB apart, aim for 20 |
| Press | 3 takes, 0.3-0.6 s, about -14, clear on a phone |
| Reel stop | 4 takes and a heavier last one, 0.2 s, about -27, last -20 |
| Win sizes | 5, from about 1 s to 9 s. Each longer and fuller, only 1-2 dB louder |
| Base music | 90 s or more before anything repeats, 6-8 dB under the press |
| Bonus song | one each, 45-70 s, about 5 dB hotter than the base song |
| Music answers a win | on the next beat, at most 0.7 s later. The hit itself: at once |
| Stays hot | 8-16 bars after the last real win |
| Whole set | about 60 sounds, 6 MB, peaks under -1 dB |

## Mistakes we already made
| Mistake | What happened | Do this |
|---|---|---|
| Sounds fetched after the first touch | 7-15 s late live, "bad sound design" in review | press, stops, small wins and first song load with the pictures |
| One 30 s loop | heard 20 times in 10 minutes | form with parts |
| A mood piece as bonus song | owner: "sort of background music, not even a frontline hero music" | beat from second one, a riff, a celebrated change at the first good win |
| One style everywhere | owner rejected the first Chuckles set | another style, tempo and room per place |
| Asking for six small sounds in one take | came out small and thin | heroes: one event per recording |
| Weight only in deep bass | silent on phones | body at 330-1500 Hz, check with `devices.py` |
| Everything loud | nothing felt like a win | keep the 20 dB |
| Same mix in turbo | noise | in turbo only press, last stop and wins |

## While working with the owner
Short messages. When they dislike a sound, name the sound, change only that one, and note the reason in the card. Do not touch sounds they approved. Mention the ElevenLabs gambling clause once before a release, no more.
