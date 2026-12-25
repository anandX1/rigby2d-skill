# Which theme categories work on Stake Engine? (random sample, 25 Dec 2026)

Data: public Engine Insights API, fetched 25 Dec 2026 (series run to 24 Dec). Tagged rows: [games-tagged.csv](games-tagged.csv) (794 games: 600 random + 200 top, 6 in both).

## Read this first
- **Sample:** 600 games drawn at random (seed 20261225) from the 13,785 in the live directory. Unreleased: 0. Missing: 0. No players: 0. The directory lists only released games, so games never released are invisible.
- **Base rates:** median game 509 all-time players. 1,000+: 245/600 (40.8%). 10,000+: 40 (6.7%, CI about 5-9%). 50,000+: 7 (1.2%). The top 200 has 173 games over 10K.
- **Young catalogue:** 327 of the 600 were released in November or December.
- **Tags:** from name and description only. No covers were viewed (studio.engine.io robots.txt disallows AI crawlers). Only 102 of 600 had a description. "Unclear from name" is 58 of 600. The confidence column: high = description, medium = clear name, low = guess.
- **Blindness:** tagging was done from a list with no player numbers. The tagger had already seen a few chart names (for example Ganja Snail) with their numbers.
- **One theme per game.** Holiday titles count as holiday, explicit "vs" titles as versus.

## Definitions
- **Age-adjusted rank:** the game's percentile of all-time players among random-sample games released in the same month (December split at the 11th; 2026 H1 and 2025 pooled). 50 is average. p is a permutation test within those groups.
- **Studio-once rank:** average rank per studio first, then across studios.
- **Top ÷ random:** share of the top 200 (by 30-day players) divided by share of the random sample. Above 1 = over-represented.
- **Staying power:** random-sample games released before 1 Oct 2026 (n=191). (a) 100+ players in the last 30 days. (b) November players ÷ players in the game's best calendar month, where that month had 200+ (n=190).
- 18 categories are tested, so expect about one p<0.05 by luck. Treat only p<0.003 as solid.

## Findings
1. **Studio matters far more than theme.** Random games from studios that have a top-200 game (top-200 games excluded): median 12,263 players, 30 of 56 over 10K. All other studios: median 375, 6 of 538 over 10K. Partly built in, since these studios were picked for having a hit, but the gap is very large. Ten studios hold 105 of the top 200.
2. **Most games die.** Of 191 games released before October, 38 (20%, CI 15-26) still had 100+ players in the last 30 days. The median one had 1% of its best month's players in November. This holds in nearly every category.
3. **No theme produces hits reliably.** Every category's 10K+ count is 0-9 games. The one clear age-adjusted lift is **adult/flirty: rank 73, n=15, p=0.001** (67 on the 11 surer tags). Its median is 1,090 players, but it is only 4 of the top 200 (0.80×). So: a better floor, not proven bigger hits.
4. **Mythology/fantasy is where the chart is:** 41 of the top 200 (18 studios) against 12.0% of the random sample (1.71×, p=0.005), 1.65× for games since September. Yet the average random mythology game ranks 51, exactly average. Likely reading: strong studios choose it. It does not lift a weak studio.
5. **Job/roleplay is weak:** rank 38 (n=30, p=0.02), 0 of 30 over 10K, 2 of the top 200 (0.20×, p=0.01). The group is mixed (office, mailman, builder), so this does not judge one specific fantasy.

Also seen:
- **Holiday** is 15 of the top 200 (2.25×) but only 2 of 20 random holiday games passed 1,000 players. It is December and these are all new: a seasonal spike that favours big studios.
- **Classic/retro/table** stays: 7 of 8 older games still had 100+ players (others 31 of 183, p<0.001). These are mostly blackjack, baccarat, video poker and keno, not themed slots. Median Nov ÷ best month is still only 0.16.
- **Food/candy** leans up (rank 59, 1.82× in the top 200) but p is about 0.05-0.10: could be luck.
- **Versus/duel** is rare in the random sample (7 of 600) with 3 in the top 200. Far too few to judge.
- Horror is the most released named theme (13.2%), with average results.

## What is uncertain
- Most tags rest on a name. A wrong tag blurs real differences.
- Small groups (versus 7, Asian 11, money 12, western 14, classic 14, adult 15) have wide intervals. Staying power by category rests on 2-33 games each.
- All-time players mixes launch traffic, promotion and lasting interest. Nothing here shows why players came, how many returned, or studio profit.
- Theme is confounded with mechanic, art quality, studio and lobby placement.
- The top 200 by 30-day players is dominated by releases from the last 7 weeks (144 of 200).

## Tables

| Category | Random n | Share % (95% CI) | Median all-time players (95% CI) | >=1K | >=10K | >=50K | Top 200 n | Top ÷ random | p (Fisher) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| horror/dark fantasy | 79 | 13.2 (11-16) | 339 (277-1,083) | 32 (41%) | 5 (6%) | 0 (0%) | 30 | 1.14 | 0.552 |
| other | 75 | 12.5 (10-15) | 812 (292-1,245) | 37 (49%) | 2 (3%) | 1 (1%) | 19 | 0.76 | 0.310 |
| mythology/fantasy | 72 | 12.0 (10-15) | 562 (286-1,534) | 31 (43%) | 9 (12%) | 0 (0%) | 41 | 1.71 | 0.005 |
| unclear from name | 58 | 9.7 (8-12) | 356 (229-696) | 19 (33%) | 2 (3%) | 0 (0%) | 17 | 0.88 | 0.677 |
| animals | 58 | 9.7 (8-12) | 313 (209-874) | 20 (34%) | 4 (7%) | 0 (0%) | 16 | 0.83 | 0.573 |
| sci-fi | 32 | 5.3 (4-7) | 963 (254-1,449) | 16 (50%) | 1 (3%) | 0 (0%) | 5 | 0.47 | 0.120 |
| job/roleplay | 30 | 5.0 (4-7) | 305 (183-886) | 9 (30%) | 0 (0%) | 0 (0%) | 2 | 0.20 | 0.011 |
| food/candy/fruit | 28 | 4.7 (3-7) | 934 (302-1,865) | 13 (46%) | 1 (4%) | 1 (4%) | 17 | 1.82 | 0.051 |
| meme/satire/dark humour | 27 | 4.5 (3-6) | 321 (208-1,408) | 11 (41%) | 2 (7%) | 0 (0%) | 10 | 1.11 | 0.846 |
| crime/gangster | 26 | 4.3 (3-6) | 428 (251-1,092) | 8 (31%) | 2 (8%) | 0 (0%) | 6 | 0.69 | 0.533 |
| sports | 22 | 3.7 (2-5) | 986 (495-3,079) | 11 (50%) | 3 (14%) | 0 (0%) | 4 | 0.55 | 0.357 |
| seasonal/holiday | 20 | 3.3 (2-5) | 240 (182-342) | 2 (10%) | 1 (5%) | 1 (5%) | 15 | 2.25 | 0.017 |
| adult/flirty | 15 | 2.5 (2-4) | 1,090 (510-4,532) | 8 (53%) | 2 (13%) | 1 (7%) | 4 | 0.80 | 0.795 |
| classic/retro/table | 14 | 2.3 (1-4) | 1,676 (682-12,994) | 8 (57%) | 4 (29%) | 2 (14%) | 3 | 0.64 | 0.584 |
| western | 14 | 2.3 (1-4) | 805 (309-2,233) | 6 (43%) | 1 (7%) | 0 (0%) | 1 | 0.21 | 0.133 |
| money/luxury | 12 | 2.0 (1-3) | 1,888 (474-3,103) | 8 (67%) | 0 (0%) | 0 (0%) | 6 | 1.50 | 0.413 |
| Asian luck | 11 | 1.8 (1-3) | 259 (156-2,541) | 4 (36%) | 0 (0%) | 0 (0%) | 1 | 0.27 | 0.312 |
| versus/duel | 7 | 1.2 (1-2) | 398 (207-1,691) | 2 (29%) | 1 (14%) | 1 (14%) | 3 | 1.29 | 0.717 |
| **All** | 600 | 100 | 509 | 245 (40.8%) | 40 (6.7%) | 7 (1.2%) | 200 | 1 |  |

| Category | Age-adjusted rank, mean (50 = average) | p (permutation) | Studios in random | Studio-once rank | Top 200 games / distinct studios | Without low-confidence tags: n, rank |
| --- | --- | --- | --- | --- | --- | --- |
| horror/dark fantasy | 54 | 0.186 | 76 | 54 | 30 / 17 | 52, 54 |
| other | 43 | 0.035 | 69 | 43 | 19 / 13 | 42, 43 |
| mythology/fantasy | 51 | 0.754 | 69 | 51 | 41 / 18 | 55, 51 |
| unclear from name | 46 | 0.324 | 57 | 46 | 17 / 13 | - |
| animals | 45 | 0.183 | 54 | 47 | 16 / 11 | 50, 45 |
| sci-fi | 42 | 0.130 | 32 | 42 | 5 / 4 | 22, 42 |
| job/roleplay | 38 | 0.018 | 30 | 38 | 2 / 2 | 21, 37 |
| food/candy/fruit | 59 | 0.102 | 28 | 59 | 17 / 13 | 24, 59 |
| meme/satire/dark humour | 53 | 0.548 | 27 | 53 | 10 / 9 | 13, 56 |
| crime/gangster | 59 | 0.120 | 26 | 59 | 6 / 5 | 17, 54 |
| sports | 47 | 0.644 | 22 | 47 | 4 / 3 | 17, 42 |
| seasonal/holiday | 57 | 0.273 | 20 | 57 | 15 / 12 | 18, 56 |
| adult/flirty | 73 | 0.001 | 13 | 74 | 4 / 3 | 11, 67 |
| classic/retro/table | 65 | 0.040 | 10 | 57 | 3 / 3 | 12, 69 |
| western | 58 | 0.276 | 14 | 58 | 1 / 1 | 10, 60 |
| money/luxury | 42 | 0.363 | 12 | 42 | 6 / 4 | 6, 49 |
| Asian luck | 43 | 0.426 | 11 | 43 | 1 / 1 | 9, 43 |
| versus/duel | 56 | 0.588 | 7 | 56 | 3 / 3 | 7, 56 |

| Category (released since 1 Sep) | Random n | Share % | Median players | >=1K | Top 200 n | Top ÷ random | p (Fisher) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| horror/dark fantasy | 65 | 14.4 | 297 | 18 (28%) | 27 | 1.12 | 0.611 |
| other | 51 | 11.3 | 263 | 15 (29%) | 16 | 0.85 | 0.662 |
| mythology/fantasy | 49 | 10.9 | 252 | 11 (22%) | 30 | 1.65 | 0.022 |
| unclear from name | 50 | 11.1 | 249 | 13 (26%) | 17 | 0.92 | 0.884 |
| animals | 47 | 10.4 | 245 | 11 (23%) | 12 | 0.69 | 0.281 |
| sci-fi | 18 | 4.0 | 236 | 4 (22%) | 4 | 0.60 | 0.465 |
| job/roleplay | 24 | 5.3 | 216 | 5 (21%) | 1 | 0.11 | 0.005 |
| food/candy/fruit | 19 | 4.2 | 302 | 4 (21%) | 15 | 2.13 | 0.028 |
| meme/satire/dark humour | 23 | 5.1 | 303 | 7 (30%) | 8 | 0.94 | 1.000 |
| crime/gangster | 23 | 5.1 | 338 | 5 (22%) | 3 | 0.35 | 0.074 |
| sports | 14 | 3.1 | 588 | 5 (36%) | 2 | 0.39 | 0.258 |
| seasonal/holiday | 20 | 4.4 | 240 | 2 (10%) | 15 | 2.03 | 0.048 |
| adult/flirty | 10 | 2.2 | 607 | 3 (30%) | 4 | 1.08 | 1.000 |
| classic/retro/table | 7 | 1.6 | 682 | 2 (29%) | 2 | 0.77 | 1.000 |
| western | 11 | 2.4 | 549 | 3 (27%) | 1 | 0.25 | 0.196 |
| money/luxury | 6 | 1.3 | 474 | 2 (33%) | 6 | 2.70 | 0.096 |
| Asian luck | 9 | 2.0 | 220 | 2 (22%) | 1 | 0.30 | 0.301 |
| versus/duel | 5 | 1.1 | 349 | 0 (0%) | 3 | 1.62 | 0.451 |

| Category (released before 1 Oct) | Random n | >=100 players in last 30 days | n with peak month >=200 | Median Nov ÷ peak month (95% CI) | Top-200 pool n | Median Nov ÷ peak (top 200) |
| --- | --- | --- | --- | --- | --- | --- |
| horror/dark fantasy | 18 | 3 (17%, CI 6-39) | 18 | 0.01 (0.00-0.02) | 6 | 0.46 |
| other | 33 | 5 (15%, CI 7-31) | 33 | 0.01 (0.00-0.02) | 4 | 0.36 |
| mythology/fantasy | 26 | 8 (31%, CI 17-50) | 26 | 0.01 (0.00-0.02) | 13 | 0.27 |
| unclear from name | 13 | 2 (15%, CI 4-42) | 12 | 0.01 (0.01-0.03) | 0 | - |
| animals | 16 | 2 (12%, CI 3-36) | 16 | 0.01 (0.00-0.02) | 4 | 0.19 |
| sci-fi | 15 | 1 (7%, CI 1-30) | 15 | 0.01 (0.00-0.01) | 2 | 0.35 |
| job/roleplay | 9 | 0 (0%, CI 0-30) | 9 | 0.02 (0.01-0.06) | 1 | 0.13 |
| food/candy/fruit | 13 | 4 (31%, CI 13-58) | 13 | 0.01 (0.01-0.04) | 2 | 0.22 |
| meme/satire/dark humour | 7 | 1 (14%, CI 3-51) | 7 | 0.01 (0.00-0.05) | 2 | 0.11 |
| crime/gangster | 4 | 2 (50%, CI 15-85) | 4 | 0.02 (0.00-0.17) | 3 | 0.19 |
| sports | 9 | 1 (11%, CI 2-44) | 9 | 0.02 (0.00-0.35) | 2 | 0.37 |
| adult/flirty | 5 | 1 (20%, CI 4-62) | 5 | 0.01 (0.01-0.02) | 0 | - |
| classic/retro/table | 8 | 7 (88%, CI 53-98) | 8 | 0.16 (0.02-0.28) | 2 | 0.63 |
| western | 5 | 0 (0%, CI 0-43) | 5 | 0.01 (0.00-0.02) | 0 | - |
| money/luxury | 6 | 0 (0%, CI 0-39) | 6 | 0.02 (0.00-0.04) | 0 | - |
| Asian luck | 2 | 0 (0%, CI 0-66) | 2 | 0.00 | 0 | - |
| versus/duel | 2 | 1 (50%, CI 9-91) | 2 | 0.06 | 1 | 0.35 |
| **All** | 191 | 38 (20%, CI 15-26) | 190 | 0.01 (0.01-0.01) | 42 | 0.27 |

## Files
`fetch.py` (resumable fetch, cache/), `tags.txt` (blind tags by id, `?` = low confidence), `analyze.py` (writes the CSV and tables.md). `sheets.py` built the blind list; its cover download must not be run again.
