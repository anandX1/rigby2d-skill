# Proven games to reverse engineer (25 December 2026) - TAKES PRIORITY over the "Core 10" in TEARDOWN-SET.md

## WHICH GAMES TO LEARN FROM, corrected 25 December 2026, 03:25 - read this first
The full audit is [13-ADVANTAGE-AUDIT.md](13-ADVANTAGE-AUDIT.md) with [advantages.csv](advantages.csv). **All ten games in the old list below had a large advantage.** An earlier version of this section put Haunted Duels first as "nothing unfair found". That was wrong: its studio, Evoslot, belongs to streamer Kazlic. Do not use the old list as proof that a theme, look or mechanic brings players.

**A. Clean, as far as we can see. Learn everything from these, including what attracts players**

| Game | Engine id | Released | Players, 30 days | Note |
|---|---|---|---:|---|
| Angry Balls | coreffect-interactive/angry-balls | 1 Jan 2026 | 6,500 | Players return 1.96x as often as in games its age |
| Drop the Boss (the original) | mirror-image-gaming/drop-the-boss | 26 Jun 2025 | 10,040 | Still alive after 18 months. Uses a real politician: we never do |
| Plinko 100000 | lk7/plinko-100000 | 16 May 2026 | 11,763 | Not a slot |
| Grease Monkey | black-coffee-studios/grease-monkey | 31 Oct 2026 | 5,173 | Studio was already in the top 25 |
| The Deep | black-coffee-studios/the-kraken | 20 Mar 2026 | 1,404 | Same studio |

**Final list after all reports, 25 December 2026, 04:32** (from [14-WHY-CLEAN-GAMES-WORKED.md](14-WHY-CLEAN-GAMES-WORKED.md)).
- **Earned and steady, learn from these:** Angry Balls, Plinko 100000, Drop the Boss (its maths and act, never its real person), Blackjack 100, Plinko Xtreme, Keno Xtreme (the steadiest untied game, about 1,766 a day; a streamer won big on it in January). Scratch Mania is earned but small.
- **A steady daily line alone does not prove earned success.** Every game over 90 days old from Terminal Games (10), Daedalus (3) and Glass Cannon (4) is steady. So Motherclucker, Immortal and Dead Canyon mostly show what their studio gets: craft lessons only.
- Almost all of the steady untied games are quick games or one simple toy, not slots.

**Daily check, 25 December 2026, 04:12 (official Insights API, last 30 days).** A game counts as a success only if people keep coming, so look at the daily line and never only at the total.

| Game | Players a day, first 7 days of the 30 | Last 7 days | Best two days as a share of all |
|---|---:|---:|---:|
| Angry Balls (12 months old) | 688 | 686 | 7% |
| Plinko 100000 (7 months) | 679 | 626 | 8% |
| Drop the Boss (18 months) | 685 | 518 | 8% |
| Motherclucker (7 months) | 462 | 476 | 7% |
| Immortal (2 months) | 665 | 558 | 8% |
| Dead Canyon (5 months) | 233 | 306 | 8% |
| Grease Monkey (2 months) | 411 | 245 | 9% |
| The Deep (9 months) | 132 | 111 | 9% |
| **Hard Hat Havoc (1 month)** | **210** | **11** | **73%** |

**Hard Hat Havoc is NOT clean and was removed from this list.** 5,875 and 4,626 people came on 1 and 2 December, about 10 a day came by mid-December. Cause unknown, a push is likely. Use it for craft only.

**Using games-master.csv:** for ties use the columns `untied` and `push_group`, never the column `clean`. That one also filters on bets per player, so it marks Angry Balls, Plinko 100000, Grease Monkey and The Deep as not clean.

Also clean: Plinko Xtreme, Blackjack 100, Sugar Factory 2, Scratch Mania. Six of the nine clean games with a measured reach are not reel slots. They are winners only: the audit gives no failure rate.

**B. Held their players, but why so many came is unexplained (a shared push is likely). Craft, maths and return play only**
Motherclucker, Five Horsemen and Immortal (terminal-games), Dead Canyon (daedalus), Lilith's Curse (monolith), Skull Gates (glass-cannon).

**C. Tied to Stake or a streamer, or pushed. Craft and return play only, always against a weaker game from the same studio**
Ganja Snail and Odin's Vault (the only two of the ten that clearly kept their audience: 91% and 56% two months after the best month), Tongue Game, Haunted Duels, Rack City Baddies, Lazy Vampire, Candy Swipe ($50,000 Stake draw), Drop the Boss 2 ($15,000 launch prize).

**D. Leave out:** Bank Basher 2 and Midas Squares. They did only what their studio normally does (x1.1 and x1.0 of its middle game).

**Who is tied:** Twist, Paperclip, Massive, Uppercut and Knucklehead are named by [Easygo](https://easygo.io/pages/twist), the company behind Stake; Twist, Massive and Knucklehead moved to the new company Juice on [9 September 2026](https://next.io/news/casino/stake-game-studios-spin-out-juice/). Donut and Valkyrie each announced streamer Trainwreckstv as co-owner. Full table in the audit, part "Who is tied to whom".

**Order of work now:** Angry Balls, Drop the Boss, Motherclucker, Immortal, Dead Canyon, then Ganja Snail and Odin's Vault for return play, then Grease Monkey, The Deep. Hard Hat Havoc for craft only. Keep anything already finished.

---

Owner's direction, 25 December 2026: do not start from scratch. Take apart the games that worked according to the numbers, completely (art style, symbols, expressions, animation, effects, sound, wins, maths, why they worked), then plan our games from that.

**How they were chosen:** `scripts/rank_proven.py` over 797 games, 30 days to 23 December: many players, more days played per player than games of the same age, and most of the audience still there weeks or months later. Waylanders Forge (98% RTP, not open to us) and Hooked (mostly automated-looking tiny bets) were left out.

| # | Proven game (Engine id) | Players, 30 days | Days per player vs same age | Last week vs first week of the 30 days | Weaker sibling from the same studio |
|---|---|---:|---:|---:|---|
| 1 | Ganja Snail (donut-gaming/ganja-snail) | 177,747 | 2.44 | 0.88 | Cattle Clash, Gym Rat |
| 2 | Tongue Game (twist/40-tongue-game) | 41,185 | 1.68 | 0.79 | Clock |
| 3 | Lazy Vampire (paperclip/lazy-vampire) | 21,276 | 1.44 | 0.68 | Toon Biker |
| 4 | Bank Basher 2 (twist/48-bank-basher-2) | 16,517 | 1.56 | 0.69 | Samurai Dogs 2 |
| 5 | Odin's Vault (valkyrie/odins-vault) | 74,525 | 1.61 | 0.71 | Tiki Wiki Wild |
| 6 | Haunted Duels (evoslot/haunted_duels) | 25,218 | 1.52 | 0.69 | PumpOween |
| 7 | Candy Swipe (coreffect-interactive/candy-swipe) | 59,564 | 1.47 | 0.44 | Bouncy Skelly |
| 8 | Midas Squares (paperclip/midas-squares) | 21,980 | 1.25 | 0.80 | Zephyrs Blessing |
| 9 | Rack City Baddies (donut-gaming/rack-city-baddies) | 16,351 | 1.30 | 0.69 | Gates of Destiny |
| 10 | Drop the Boss 2 (mirror-image-gaming) | 3,000+ | 2.11 | see D | Drop The Neta |

Order of work: 1 to 10. Siblings after the first five winners; do at least 4 siblings. Keep anything already finished for the older "Core 10"; do not start more of those until this list is done.

**The question for every finding:** does the winner have it AND its weaker sibling not? If both have it, it is the studio's house style, not the reason this game worked.

**Limits.** Winners chosen after the fact always look special; say what the sibling shows. Study the act and structure only. Never copy art, characters, names, sounds, or a game's unique maths tables: Engine refuses games that directly copy one specific game's maths model (ticket 5730). Drop the Boss and similar games caricature politicians; we never use a real person's likeness.

## Unfair advantages: read before drawing conclusions (added 25 December 2026)
The owner warned that creator-backed games give a false picture. First check, sources graded; the full audit is 13-ADVANTAGE-AUDIT.md.

| Studio | Reported tie | Strength | Games on our list |
|---|---|---|---|
| Donut Gaming | Streamer Trainwreckstv described as a "confirmed co-owner" ([win.gg, 23 Sep 2026](https://win.gg/kick-streamer-yassuo-claims-part-ownership/)); streamer Yassuo claims a smaller share, partly confirmed by the studio | CONFIRMED (studio announcement on X, 10 May 2026, reported by win.gg) | Ganja Snail, Rack City Baddies |
| Valkyrie | Trainwreckstv named co-owner by a fan account ([X, May 2026](https://x.com/TrainUpdates/status/2054594926696964424)) and a third-party slot site; Yassuo claims a share (same win.gg article). No official source found | CONFIRMED by the studio's own post of 24 Mar 2026, see the audit | Odin's Vault (and Waylanders Forge, already left out for its 98% RTP) |
| Meta Gaming, Infinity Labs, Elevation, Lucky Labs, Maverick, All or Nothing | Yassuo claims a share (same article) | RUMOUR: one person's claim | none, but Hellborn and Farm 51 were near the list |

**How to use these three games:** as lessons in craft and return play only (their siblings share the same studio advantage, so winner against sibling is still fair). Never use their player counts as proof that a theme, look or mechanic brings players.
**Replaced by the audit:** see the corrected list at the top.
