# How Engine decides what gets published, released and shown

Researched 25 December 2026. Labels: **OFFICIAL** = Engine's own docs or contract. **MEASURED** = third-party data, or my own count from Engine's public Insights API. **OPINION** = judgement or a claim nobody has proved.

Stake Engine is now called **Engine**. The local copy in `docs/stake-engine/` (13 November) is out of date in places: the 0-3 star placement rules and "automatic 3-star" studios are no longer in the live docs. OFFICIAL, [FAQ](https://studio.engine.io/docs/faq).

## What this means for the four games

1. **Passing review only gets you listed.** New Releases takes one game per studio per week, ordered by the studio's 30-day turnover. A small studio sits near the bottom. (OFFICIAL)
2. **Do not release all four in one week.** Games 2-4 in the same release week miss New Releases. (OFFICIAL rule; the advice is OPINION)
3. **A typical game earns very little.** Median first month in my sample: about $11k turnover, roughly $46 to the studio. (MEASURED, arithmetic mine)
4. **Studio audience matters far more than the single game.** Median first day: 24 players for all sampled games, about 1,990 for games from today's top-50 studios. (MEASURED)
5. **Four reskins are not allowed.** Each game needs its own maths and assets. (OFFICIAL)

## 1. Review

| Point | Finding | Label and source |
|---|---|---|
| Scoring | 3 random reviewers, total out of 9, 6 or more publishes. Scores private, no feedback. | OFFICIAL, [How games are reviewed](https://studio.engine.io/docs/approval-guidelines/game-quality-rankings) |
| Common fails | Shallow play (1-2 bets then gone); generic AI assets; mismatched art, poor animation; no bonus modes or extra mechanics. FAQ adds: basic win animations, static symbols, plain bet UI and menus. | OFFICIAL, same page and [FAQ](https://studio.engine.io/docs/faq) |
| Burst games | Simple concepts "do not perform well"; depth expected. | OFFICIAL, same page |
| Then | A second pass: submission checklist, then device test. Checklist includes "sufficiently distinct from existing titles and series". | OFFICIAL, [Checklist](https://studio.engine.io/docs/approval-guidelines/submission-checklist) |
| Approval rate | **Nobody publishes one.** | [engineplayers/approvals](https://engineplayers.com/approvals) shows queue counts only |
| Queue now | 515-537 in queue, 219-240 awaiting rating (two readings minutes apart). | MEASURED, [approvals](https://engineplayers.com/approvals), [games](https://engineplayers.com/games) |
| Time | "As quick as a couple of hours"; support gives no estimate. Order is by last thread update, so each new message sends you to the back. "Reviews are prioritised internally." | OFFICIAL, [Checklist](https://studio.engine.io/docs/approval-guidelines/submission-checklist), [FAQ](https://studio.engine.io/docs/faq) |
| One studio's experience | Aug-Sep 2026: 13 days and 8 days across several rating rounds (old star system). | MEASURED, one studio, [Bottle Cap](https://bottlecapgaming.com/blog/stake-engine-approval-2026/) |
| Relock | Fail: 3 days, then new reviewers. Too similar (reskin, reused assets or maths): 7 days to permanent. | OFFICIAL, [FAQ](https://studio.engine.io/docs/faq) |
| How many at once | 1 until the first game is live, then 5. A second publisher account is allowed, with its own limits (and its own turnover rank, starting at zero). | OFFICIAL, [FAQ](https://studio.engine.io/docs/faq) |

Maths gates (OFFICIAL, [Math verification](https://studio.engine.io/docs/approval-guidelines/math-verification)): RTP 96.0-96.7% per mode; base std dev at least 0.6; max win should usually be more frequent than 1 in 10,000,000; 90,000 non-paying results in 100,000 "may be grounds for rejection"; large max wins and heavy tails lower the bet limits. Maths cannot change after approval.

Banned designs (OFFICIAL, [General requirements](https://studio.engine.io/docs/approval-guidelines), [FAQ](https://studio.engine.io/docs/faq)): jackpots, gamble feature, continuation, early or mid-round cash-out, anything that depends on earlier bets.

## 2. After approval: release and placement

All OFFICIAL from [Stake page](https://studio.engine.io/docs/operators/stake) unless marked.

- Three release batches a day: 07:00, 15:00, 23:00 Belgrade (11:30, 19:30, 03:30 IST in winter). Dates cannot be scheduled or requested; usually within a day of approval.
- Inside a batch, games are ordered by each studio's 30-day turnover.
- Every game goes into **Slots** or **Burst Games**, the publisher page and Only on Stake.
- **New Releases:** each studio's first release of the week only. The week starts Friday 10:00 Melbourne; games are then arranged by studio 30-day turnover rank. They leave after about two weeks.
- Only on Stake: 10% of GGR, streamers can promote it, eligible for promotion. Network release: 5%, less promotion. [Distribution](https://studio.engine.io/docs/distribution)
- Everything else (home page, features, promotions) is decided by Stake's casino team. [How Engine works](https://studio.engine.io/docs/operators)
- Volume: the 24 Dec 14:00 (UTC) batch had 48 games, 26 in New Releases and 22 not (MEASURED, [release queue](https://engineplayers.com/release-queue)). Releases by month: Oct 1,912, Nov 3,319, Dec (to 24th) 3,836 (MEASURED, my count of the [Insights directory](https://stake-engine.com/insights/developers); counts games currently listed).

**Ways a small studio gets seen** (OFFICIAL, [Promote](https://studio.engine.io/docs/promote)): followers on Stake (launch email, about 30% open rate); Stake Challenges (needs 1 live game, KYC level 2, $100 minimum prize); paid promotion via promoteonstake.com; Kick streamers (e.g. via Watchtowr); X; giveaways. The FAQ no longer says "no paid placements".

**What big studios get** (OFFICIAL structure): higher position in batches and New Releases; a review checklist that "may vary" once a team has a track record. MEASURED: [engineplayers/placements](https://engineplayers.com/placements) tracks home-page spots, a "daily slot" and player "boosts"; its studio list shows only about 25 names. It does not show per-studio counts, so I cannot say how those are shared.

## 3. What to expect

**All games on Engine** (MEASURED, [what-to-expect](https://engineplayers.com/what-to-expect); turnover; "realistic" drops top and bottom 10%):

| Period | Realistic average | All-in average |
|---|---|---|
| First day | $4.9k | $37.9k |
| First week | $16.9k | $168k |
| First month | $44.6k | $427k |

**My sample** (MEASURED): 300 games picked at random from 2,963 released 20 Oct to 20 Nov, via the [public Insights API](https://stake-engine.com/insights/developers). Medians. Day 1 = the day after release. Raw rows: `B-sample-launches.csv`.

| Group | Games | Day-1 players | Day-1 turnover | Week turnover | Month turnover | Avg daily players, week 1 / month |
|---|---|---|---|---|---|---|
| All | 300 | 24 | $839 | $5.5k | $11.5k | 15 / 7 |
| Studio with 1 game | 26 | 21 | $543 | $3.8k | $11.1k | 14 / 6 |
| Studio with 2-4 | 57 | 22 | $836 | $5.2k | $10.5k | 15 / 7 |
| Studio with 5-14 | 112 | 20 | $786 | $5.2k | $10.3k | 14 / 6 |
| Studio with 15+ | 105 | 33 | $2.3k | $8.9k | $18.1k | 20 / 9 |
| Top-50 studio | 23 | 1,990 | $331k | $2.18M | $4.70M | 2,369 / 741 |

- Median game has **0** average daily players in week 4. The 75th percentile has 2.
- Studio size and rank are as of today, so "top-50" partly reflects these games' own success. The direction is clear; the exact gap is not causal proof.
- Missing games (removed or unlisted) would make the real medians lower, if anything.

**Timing** (MEASURED, Insights API, last 28-30 days, bets): Saturday is busiest (18.5% of the week), Monday quietest (12.1%). Busiest hours about 15:00-19:00 UTC (20:30-00:30 IST), quietest 08:00-11:00 UTC. In my sample, studios under 15 games releasing on Saturday had a higher median day 1 (44 players against about 20), but that is only 14 games: weak. You cannot pick the release time anyway.

## 4. How a studio earns

OFFICIAL, [Payments](https://studio.engine.io/docs/payments), [Distribution](https://studio.engine.io/docs/distribution):

- **Profit Share:** 10% of actual GGR (bets minus wins). Negative months carry forward; you never pay.
- **Guaranteed:** 7.5% of expected GGR = turnover x (1 - RTP of the mode). No swings.
- Network: 5% / 3.75% per operator.
- Only "Real" bets count; streamer and affiliate play is not paid. Public figures include it, so they overstate pay. Paid monthly in USDT or USDC.

So at 96% RTP, $10k turnover = $400 GGR = $40 (Profit Share) or $30 (Guaranteed). Under Guaranteed a 96.0% mode pays 21% more per dollar bet than a 96.7% mode (arithmetic). No "high-RTP mode" above 96.7% exists for Engine games.

Concentration (MEASURED, Insights API, 30 days to 24 Dec; platform turnover $3.96B, 13,534 games, 3,132 studios):

| Slice | Share of turnover | Share of bets |
|---|---|---|
| Top studio (Valkyrie) | 38% | 26% |
| Top 10 studios | 72% | 59% |
| Top 50 studios | 92% | 79% |
| Top game | 29% | 7% |
| Top 100 games | 71% | 51% |

**Heavy bettors matter a lot.** All-time, bets of $10 or more are about 0.5% of bets ([breakdown](https://stake-engine.com/api/insights/breakdown?range=30d), [stats](https://stake-engine.com/api/insights/stats)). My bound from the bet-size bands puts them at least about 17% of all money bet and probably over a third (the bands do not add exactly to the total, and turnover per band is not published).

## 5. Content rules

Core rules (OFFICIAL, [General requirements](https://studio.engine.io/docs/approval-guidelines)):

- "Games deemed offensive, explicit, in poor taste... may be rejected." Reviewer's discretion.
- "likely to appeal to underage persons are not permitted", including children or child-like characters.
- Names and assets must comply with copyright law; "Infringement is grounds for rejection."
- Originals only; no Stake branding.

Contract (OFFICIAL, [Terms, published 1 Dec 2026](https://studio.engine.io/docs/terms)): the game must be free of "Prohibited Content", which covers content that "promotes pornographic material or is lewd, profane, obscene, unlawful", defamation, hate speech, infringement and racism. Also no game "substantially similar" to an earlier one, including cosmetic-only differences. Engine or an operator may remove a game at its absolute discretion.

| Theme | Rule | Live examples by name only (MEASURED, not inspected, not proof of what is allowed) |
|---|---|---|
| Flirty / sexy adults | **Not banned by name.** "Explicit" may be rejected; contract bars lewd, obscene, pornographic. Where the line sits: **not stated**. Age gate or country limit for adult themes: **not stated**. | MILF Snail, Cookies and Milf, Naughty District, Booty Call; a studio called Playboy |
| Nudity | Not stated as a word; falls under explicit / obscene | - |
| Real people, celebrities | **Not stated** specifically. Rights and defamation clauses apply; developer indemnifies Engine. | JEAN-CLAUDE VAN DAMME (The Game Valley), Diddy Party, trump capture maduro, Drake Foundry |
| Known characters, trademarks | Infringement banned. Parody: **not stated**. Public-domain characters: **not stated**. | Santa, Krampus and Greek-god titles are common |
| Drugs | **Not stated** | Ganja Snail is No. 4 game by turnover rank |
| Violence, gore | **Not stated** (only "offensive / poor taste") | - |
| Religion | **Not stated**; hate speech barred | God and Nun titles |
| Appeals to children | **Banned**, including child-like art | - |
| Versus themes | **No rule** | Santa Vs Kramp (rank 44) |
| Own sequel / series | Allowed only if clearly distinct. Same maths or assets = lock. Sequel as such: **not stated**. | - |
| Copied maths / reskin | **Banned**; 7 days to permanent lock; repeat copiers can be banned | - |

- **Country restrictions by theme: not stated.** A studio can ask support to block its games in a country (not guaranteed). [Stake page](https://studio.engine.io/docs/operators/stake)
- **Stake.us:** Social Mode is mandatory for release (no "bet", "buy", "pay" wording). [Jurisdiction rules](https://studio.engine.io/docs/approval-guidelines/jurisdiction-requirements). Press reports Stake's US social casino stopped new US sign-ups on 11 December 2026 ([Tubefilter](https://www.tubefilter.com/2026/12/10/stake-com-gambling-site-us-shut-down-kick/)).
- **Tiles:** bright, no extra words or multipliers. Anything specific on skin or suggestive art: **not stated**. [Game tiles](https://studio.engine.io/docs/approval-guidelines/game-tile-requirements)
- **Context (OPINION):** Stake left the UK in 2025 after an ad controversy involving an adult performer ([Irwin Mitchell](https://www.irwinmitchell.com/news-and-insights/expert-comment/post/102jzyl/stake-ends-uk-operations-following-gambling-ad-scandal)). That was marketing, not a game. A flirty, clearly adult, clothed cartoon game looks possible; explicit or young-looking art does not.

## 6. Favouritism and "secrets"

| Claim | Verdict |
|---|---|
| Bigger studios are shown higher | **Supported, official:** batch order and New Releases order follow 30-day turnover. |
| Money concentrates at the top | **Supported, measured** (table above). |
| Some studios got automatic passes | **Was official** ("automatic 3-star ratings based on their track record", local copy `faq.md`, 13 Nov). **Gone from the live FAQ.** Whether it still happens: not stated. |
| Track record changes the checklist | **Official:** the checklist "may vary". |
| Reviewers favour top studios | **Unproved.** Scores are private; no data either way. |
| Engine favours in-house or friendly studios | **Rumour.** I only saw it in a search-result summary of one social post, which I did not open or verify, so no link is given. |
| A secret release day or theme the algorithm likes | **No evidence.** The only published ordering input is studio turnover. |

One contract point every studio should read (OFFICIAL, [Terms 5.2](https://studio.engine.io/docs/terms)): Engine has a **right of first refusal** on a developer's new games (30 days to answer), to be notified before disclosing them to others. Check how this sits with posting previews, or selling elsewhere. Get legal advice if it matters.

## Not found

- Approval rate or average review time.
- Any official definition of where "sexy" becomes "explicit".
- Any rule on parody, celebrity likeness, drugs, violence or religion beyond the general clauses.
- How home-page, daily-slot and boost places are chosen.
- Reddit: the search tool cannot read it, so community claims from there are missing. stake.com was not checked (blocked on this network per project notes).

## How this was gathered

Public pages only, no forms. `engineplayers.com` was read with WebFetch only: its robots file blocks AI training crawlers (including ClaudeBot) but allows other agents, and disallows `/api/`, which I did not touch. Numbers from it are that site's own, not checked by me. The Insights API is Engine's documented no-key API.
