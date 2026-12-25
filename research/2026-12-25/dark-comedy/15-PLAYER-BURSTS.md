# 15. The eight-day player burst, and the real odds

25 December 2026, 04:22. Written by the main session. MEASURED = my own count. OPINION = my reading.

## Four small studios got the same burst (MEASURED)
Official Insights API, last 30 days. Scripts: `scripts/burst_dates.py`, `scripts/burst_income.py`.

| Game | Released | Burst began | Players the day before, then that day, then the next | Day 8, day 9 | Money bet in the 8 days | 10% of the expected house win | Players a day, last week |
|---|---|---|---|---|---:|---:|---:|
| Outlaw Coast | 23 Nov | Mon 30 Nov | 27, 4,869, 4,098 | 278, 58 | $727,705 | $2,401 | 14 |
| Hard Hat Havoc | 24 Nov | Tue 1 Dec | 31, 5,875, 4,626 | 244, 48 | $978,542 | $3,229 | 11 |
| Mummy Mayhem | 23 Nov | Thu 3 Dec | 157, 5,307, 4,144 | 397, 141 | $1,672,021 | $6,688 | 49 |
| Golem Mine | 24 Nov | Tue 8 Dec | 17, 5,315, 4,186 | 278, 80 | $1,029,730 | $4,118 | 31 |

- Same size, same eight days, normal bet sizes, 7 to 14 days after release. None kept the players.
- The income column is an estimate: money bet x (100% - the game's return) x 10%, the "Only on Stake" share.

## What it probably is (OPINION, not confirmed)
A placement or promotion that Stake runs for a fixed time. Engine's own guide says studios can pay to promote their games on Stake through promoteonstake.com (`docs/stake-engine/promote/promote.md`). That site (read 25 Dec 2026) calls itself the official advertising platform for Stake.com, shows no prices, and names Paperclip Gaming, Twist Gaming ("Game Launches, X, Forum, Telegram") and Titan Gaming ("Challenges") as clients. Stake Challenges are the other candidate.

**How to settle it:** ask Stake through that form, or ask one of the four studios what ran on those dates. Only the owner can do this.

## The real odds for a small studio (MEASURED twice)
Released 1 October to 23 November 2026, no known tie, no earlier game over 10,000 players. My recount (`scripts/recount_odds.py`, 3,838 games) and critic 1 (3,829 games) agree.

| Passes | Critic 1 | My recount |
|---|---:|---:|
| 1,000 players | 22 of 100 | 21.9 |
| 5,000 players | 1.3 | 1.4 |
| 10,000 players | 0.3 | 0.3 |
| Four games in a row, at least one over 1,000 | 42 | 42.9 |
| Same, over 5,000 | 5.6 | 6.7 |

"Passed 1,000" is mostly a two-day event: only 6.7 of 100 still have 10 or more players a day in weeks three and four.
