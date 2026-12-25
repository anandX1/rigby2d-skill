# 7 · Sound: what the studied games do, and what ours lack

> **Correction, 25 December 2026, 04:20.** Hard Hat Havoc is called "clean" below, but it is not a success: 73% of its visits came on 1 and 2 December and about 10 people a day were left two weeks later ([PROVEN-SET.md](PROVEN-SET.md)). Use it for craft only. Checked in code by the main session: Butcher vs Glutton has 92 sounds, 13 are fetched behind the title and the other 79 only start after the first touch, two at a time. Not yet timed on the live server.

25 December 2026, first round (stopped at 04:15 on request). 12 games of other studios and our 3. Every measured sound: [sound.csv](sound.csv). Raw files, recordings and logs: `studio/library/research/raw/games/<studio>__<game>/audio/` (study only, not in git).

**Labels.** MEASURED = our own count or measurement. SOURCE = linked or named file. OPINION = our reading.
**Limits, read first.** Nobody listened to these files: roles come from file names, everything else from measurement. One capture per game, few rounds each. The laptop was overloaded, so times in the captures are stretched; loudness and lengths are not affected. Loudness is LUFS: every 10 lower sounds about half as loud. "Loudest" is the strongest 0.4 seconds.

## Short answer
1. **The two clean games are simple in sound.** Hard Hat Havoc has 27 sound files, Angry Balls 24. No voices by name, no spare takes of any effect. So a rich sound set is not needed to bring players (MEASURED, 2 games).
2. **What they do well is delivery.** 26 of 27 and 24 of 24 files were asked for before the first bet. Missprint's came 7 to 15 seconds late on the live server on 24 December. We think the reviewers heard that (OPINION: their note says only "Bad sound design").
3. **Big single sound files came late.** All three files above 11 MB were ready 19 to 56 seconds after the first bet. The files up to 8.3 MB came before or with it, except the music of Odin's Vault, 8 seconds late (7 games, one capture each, overloaded PC).
4. **Most "rich" habits are house style.** Five to seven reel-stop takes, layered music, flat win levels: the weaker siblings have them too.
5. **Our files are not the problem, our loading is.** Levels sit inside the range of the others. Missprint and Butcher still fetch most sounds after the first touch.

## The games side by side (MEASURED)
Group letters are from PROVEN-SET.md. Loudness of press, stop and wins is the loudest 0.4 s of the file, before the game's own volume.

| Game | Group | Files | MB | Minutes of sound | Main song, seconds | Main song, LUFS | Press | Reel stop | Stop takes | Big-win sounds | Loudest |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Hard Hat Havoc | A clean | 27 | 4.5 | 4.7 | 37 | -18.3 | -37.6 | -38.4 | 1 | one 30 s song, -16.5 | -15.1 |
| Angry Balls (launcher) | A clean | 24 | 2.3 | 3.2 | 60 | -13.9, played at 9% | -26.2 | none | - | 3: -9.5 / -9.5 / -8.2 | -8.2 |
| Ganja Snail | C | 50 | 3.9 | 3.2 | 55 | -17.8 | -13.9 | -23.6 | 1 | 3 songs, -5.4 to -5.8 | -5.4 |
| Rack City Baddies | C | 73 | 6.2 | 6.7 | 46 | -15.3 | -13.9 | -25.8 | 1 | 4 songs, -5.5 to -6.0 | -3.3 |
| Odin's Vault | C | 1 | 7.9 | 9.9 | 58 | -35.5 | -30.1 | -23.8 | 1 | 5: -22.3 to -18.5 | -17.7 |
| Tongue Game | C | 1 | 6.2 | 8.9 | 136 | -24.6 | -9.3 | -27.6 | 7 | 4: -13.6 to -11.5, plus voice | -6.6 |
| Lazy Vampire | C | 1 | 8.3 | 9.8 | 49, 3 layers | -24.5 to -19.9 | -19.7 | -26.9 | 6 | 5: -13.4 to -10.0 | -8.4 |
| Haunted Duels | C | 2 | 4.3 | 5.5 | 110 | -23.5 | -44.1 | -39.1 | 1 | 5: -11.8 to -8.3 | -6.5 |
| Clock | sibling | 1 | 11.1 | 16.3 | 107, 2 layers | -22.3 to -20.5 | -11.3 | -20.7 | 5 | 4: -10.9 to -9.6 | -6.5 |
| Toon Biker | sibling | 1 | 12.6 | 14.8 | 106, 3 layers | -26.0 to -20.9 | -17.3 | -27.4 | 5 | 5: -16.6 to -11.8 | -9.5 |
| Bank Basher 2 | D | 1 | 3.4 | 4.9 | 60 | -30.7 | -23.6 | -26.5 | 5 | 1: -11.6 | -9.2 |
| Midas Squares | D | 1 | 11.8 | 12.9 | 36, 3 layers | -27.8 to -19.7 | -15.5 | -30.5 | 7 | 5: -15.4 to -11.6 | -8.2 |
| **Missprint** | ours | 163 | 5.6 | 5.8 | **30** | -21.2 | -12.9 | -22.5 | 3 + last | 7: -12.5 to -8.4 | -8.4 |
| **Butcher vs Glutton** | ours | 92 | 5.2 | 5.6 | 43 | -21.5 | -13.4 | -35.4 | 4 + last | 4: -10.3 to -7.3 | -7.0 |
| **Mr. Chuckles** | ours | 92 | 11.6 | 11.4 | 33, 37, 33 in turn | -20.9 to -22.1 | **-9.5** | -30.0 | 3 + last | 4: -8.3 to -6.3 | -6.3 |

- **Win tiers are nearly flat:** 1 to 5 LUFS between the quietest and the loudest tier (7 games with four or five tiers). Size comes from length, content and music. Winners and siblings alike.
- **One take of the press** in all 12 games. Ours have 3, which is better.
- **Files with peaks above digital zero:** 35 of 73 in Rack City Baddies, 9 of 50 in Ganja Snail, 6 in Mr. Chuckles.

## When the sound is ready (MEASURED, seconds after opening the page, overloaded PC)
| Game | How it ships | Last sound ready | First bet | Result |
|---|---|---:|---:|---|
| Angry Balls | 24 files, all asked within 2 s | 8 | 40 | in time |
| Haunted Duels | 2 files | 15 | 37 | in time |
| Hard Hat Havoc | 27 files, during loading | 24 | 20 | song and effects in time, two bonus songs just after |
| Ganja Snail | 50 files in order of need | 35 | 36 | in time |
| Rack City Baddies | 73 files in order of need | 43 | 36 | 21 files later, mostly shop and menu |
| Tongue Game | 1 file, 6 MB | 29 | 31 | in time |
| Bank Basher 2 | 1 file, 3 MB | 33 | 42 | in time |
| Lazy Vampire | 1 file, 8 MB | 34 | 33 | on the edge |
| Odin's Vault | 1 file, 8 MB | 60 | 52 | effects in time, music 8 s late |
| Midas Squares | 1 file, 12 MB | 125 | 106 | 19 s late |
| Clock (sibling) | 1 file, 11 MB | 62 | 38 | 23 s late, then 52 waiting sounds fired within a second |
| Toon Biker (sibling) | 1 file, 13 MB | 85 | 29 | **56 s late, all 9 bets silent** |

- With one big file nothing plays until all of it is unpacked. Unpacking took up to 57 s here. A normal PC is faster, but a weak phone meets the same problem (OPINION).
- Donut's order is the best pattern: both base songs and the ten sounds of a first spin together, then win songs, scatter and bonus, then menus. Rack City Baddies, from the same studio, does it too.
- Both weaker siblings carry a heavier file than their winner (11 against 6 MB, 13 against 8 MB). Two pairs only: this can be luck, and it does not show why players left.

## What plays when (MEASURED from the page's own mix)
| Moment | Hard Hat Havoc | Lazy Vampire | Haunted Duels | Ganja Snail |
|---|---|---|---|---|
| Losing spin | 9 calls, 1-3 at once, -17 to -19: the song hides the effects | 8-10 calls, 2-4 at once, -26 to -27 | 7-8 calls, 3-4 at once, -26 to -28 | 7 calls, 4-5 at once, -13; -8.5 when a scatter lands |
| Quiet level under it | -22 | -31 to -35 | -30 | -23 |
| Small win | 2.1x: 21 calls, -16.4 | 1.1x and 1.9x: -20 | none seen above the price | none seen |
| Big win | not seen | not seen | not seen | 36.6x: -7.5 |

**One bought bonus in Hard Hat Havoc (100x, returned 54.8x).** Each scatter lands with the same sign sound. A 2.2 s riser starts with the second one. The bonus song starts in the same instant the base song stops, with a horn and an engine; a slam follows after 0.5 s. First free spin after 4.4 s. Each win is a fixed chain of seven short sounds in about 2 seconds. At the end a separate big-win song plays for 6.7 s, then the base song returns.

**Does the music step back (duck)?** In base play we saw no game lower its song for a hit (Hard Hat Havoc, Ganja, Haunted Duels, Odin, Rack City; few wins seen). Lazy Vampire does the opposite: on a win it fades in a second music layer for about 5 s. Its sibling Toon Biker also fades layers in and out; we could not tie them to a win.

**Do not copy.** Haunted Duels and Lazy Vampire play win sounds on returns of 0.2x to 0.7x. Hard Hat Havoc played its big-win song for a bonus that paid 54.8x at a price of 100x. Angry Balls played a loud power-up sound (about -13.5) in 4 of 5 rounds that paid nothing. Our rule stays: at or below the price, silence.

## How comedy is done in sound (names and levels only)
| Device | Winner | Weaker sibling | Reading |
|---|---|---|---|
| Character noises while idle, very quiet | Lazy Vampire: 3 sips, 6-10 s, about -26 to -30, every 13 s; a coffin creak | Toon Biker: throttle, engine, 11 passing-car takes at -28 to -36 | House style |
| Same character loud in the act | Lazy Vampire: 6 arrivals and 6 wins, -8 to -15 | Toon Biker: 5 explosions, about -10 | House style |
| Spoken reaction on win tiers | Tongue Game: 8 lines, 3-7 s, -10 to -18 | Clock: none by name | Only difference in the winner's favour. One pair, tied studio |
| Announcer | Bank Basher 2: 10 lines of 5-9 s, 6 boxer shouts | not captured | - |
| A held breath before the blow | Tongue Game bombs: 0.4-0.5 s soft lead inside the file | not found | Usable idea |
| Both clean games | no voice or grunt by name | - | Comedy sound is not required |

Wrong-instrument music cannot be judged by measurement. Somebody has to listen.

## Strict verdict on our three
**Missprint: not ready.** The levels are fine, the delivery is not.
1. Sounds arrived 7-15 s late on the live server on 24 December (SOURCE: owner note). The code fits that: 163 files, about 45 fetched first, the rest two at a time from 1.5 s after the first touch, and anything 0.25 s late is dropped.
2. Shortest main song of all 15 games: 30 s.
3. Four bonuses share two songs. Hard Hat Havoc has one per bonus, 59-72 s each, all at the same level.
4. Voice is switched off (owner, 19 December); 22 unused voice files still ship. The rabbit has five noises left (bonk, boom, gum, sneeze, yawn).

**Butcher vs Glutton: the same rejection is likely (OPINION).** 92 files, only 13 fetched before the first touch, dropped when 0.2 s late. Its range is wide: 28 between reel stop and giant. Only Haunted Duels has more (33). Reel stops may vanish on a phone (OPINION).

**Mr. Chuckles: best set, too heavy.** Loading was already rebuilt (one pack plus the first song during loading). We did not test it live. The press (-9.5) is about as loud as the loudest of the 12 others (-9.3), and it is the sound heard most. The folder ships the pack and the single files: 11.6 MB.

## Sound specification for the next game
Targets are OPINION, set from the ranges above and the owner's order (24 December: spin and wins first, mascot second, symbol drops last; tease on two).

| Priority | Sound | Takes | Length | Loudest | Notes |
|---:|---|---:|---|---:|---|
| 1 | Press (spin) | 3-4 | 0.3-0.5 s | -14 | clear, little deep bass; it repeats every 3 s |
| 1 | Small win, above the price only | 3, rising | 0.8-1.2 s | -14 | one hit, one number |
| 1 | Five win tiers | 1 each | 2.5 / 3.5 / 4.5 / 6 / 9 s | -12 to -9 | grow by length and content, not by volume |
| 1 | Tease, only with two real scatters on the board | 2 | 1.5-2.5 s | -16 | never staged |
| 2 | Character reacts (win, big win, bonus, special) | 3 per event | 0.6-2.5 s | -13 | grunts, no words; 0.4 s near-silence before the big one |
| 2 | Character idles | 4 | 1-6 s | -28 | every 12-20 s, never two in a row |
| 2 | The special act | 3 | up to 2 s | -13 | |
| 2 | Scatter lands | 3 rising steps | 1-2 s | -13 | |
| 3 | Reel stop, plus a heavier last one | 4 + 1 | 0.2 s | -27, last -20 | |
| 3 | Buttons | 2 | 0.15 s | -30 | |
| Music | Base song, calm and hot version | 2 | 60-90 s | -22 LUFS | about -28 LUFS in the mix |
| Music | One song per bonus | 1 each | 45-70 s | -18 LUFS | all songs within 0.5 |

- **Mix.** Music drops to half under win tiers and character lines only. A return at or below the price: music carries on, no sound. True peak at most -1. At most 5 sounds at once.
- **Budget.** About 60 sounds plus songs, 6 MB, 8 minutes in total. A bonus is unpacked only when it is near.
- **Load order.** Pack A, 1.5 MB: press, stops, buttons, small win, scatter, tease, three character noises, first song. It loads with the pictures and must be unpacked before the first bet. Pack B, 1 MB: win tiers and big reactions, asked for straight after A, still on the loading page. One pack per bonus: ready before its title card leaves; the card may wait up to 2 s. Unused files do not ship.
- **Gate.** Live server, empty cache, slowed-down phone profile, 50 spins and every bonus: pack A ready before the first bet, no sound dropped, no sound later than 0.1 s. Then one person listens on a phone speaker.

**First jobs now:** (1) give Missprint and Butcher the pack loader of Mr. Chuckles; (2) make a song for each Missprint bonus and lengthen the base song; (3) bring back a wordless rabbit voice, if the owner agrees; (4) remove unused files.

## Missing, for round two
- **Not opened:** Drop the Boss, Motherclucker, Grease Monkey, The Deep, Immortal, Dead Canyon.
- **Failed or unfinished:** Drop the Boss 2 and Gym Rat (demo button did not appear in 30 s), Samurai Dogs 2 (stopped halfway). Not started: Cattle Clash, Tiki Wiki Wild, PumpOween. So only two siblings are measured, not the four asked for.
- **Candy Swipe:** 18 rounds recorded, 134 sounds heard by the page, but no sound file found. We did not try to get around it.
- **Too few rounds:** 1 each in Tongue Game, Bank Basher 2 and Odin's Vault; 2 to 3 usable in Ganja Snail. Bonus recorded only in Hard Hat Havoc. In Angry Balls the two buys were confirmed but not launched. Its lose, collect and win sounds were never heard.
- **Not recorded in play:** our three games. Their verdict rests on files and code.
- **Not measurable here:** what sounds good or funny, a real phone speaker, true timing on a normal PC.
