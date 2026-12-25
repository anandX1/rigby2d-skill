# Critic 3: citation check

25 December 2026. 125 claims checked; row by row in [citation-check.csv](citation-check.csv).

**Error rate** = (partly + not supported) / claims I could check.

| File | Checked | Supported | Partly | Not supported | Could not open | Error rate |
|---|---:|---:|---:|---:|---:|---:|
| science/claims.csv | 28 | 23 | 3 | 0 | 2 | 3/26 = 12% |
| industry/claims.csv | 22 | 13 | 7 | 1 | 1 | 8/21 = 38% |
| community/claims.csv | 10 | 7 | 3 | 0 | 0 | 3/10 = 30% |
| craft/claims.csv | 19 | 15 | 2 | 0 | 2 | 2/17 = 12% |
| 2-INDUSTRY.md | 12 | 10 | 2 | 0 | 0 | 2/12 = 17% |
| 3-COMEDY.md | 10 | 7 | 1 | 1 | 1 | 2/9 = 22% |
| 12-WHY-THEY-WORKED.md | 14 | 10 | 2 | 1 | 1 | 3/13 = 23% |
| 13-ADVANTAGE-AUDIT.md | 10 | 7 | 1 | 0 | 2 | 1/8 = 12% |
| **All** | 125 | 92 | 21 | 3 | 9 | 24/116 = 21% |

## How far to trust this
- Pages were read through WebFetch, which summarises with a small model. PDFs I read as text myself.
- "Search summary only" rows are not proof.
- **community/claims.csv was only recounted against statements.csv.** I did not reopen the reviews or forum threads, so its 'supported' means the count is right, not that the comments are real or well coded.
- craft C01, C73, C75 and the recounts (industry C06-C08, report 13 totals) were checked against our own files, not an outside source.
- craft symbol-timing claims (C29-C33, C36-C38) come from our own measuring scripts, which I did not run.
- I picked claims by judgement and checkability, so this is not a random sample.

## Fix these first
1. **Report 13's two streamer ties could not be verified** (Valkyrie/Trainwreckstv co-owner post, Evoslot/Kazlic). Both are on X. A person should open them before they stay CONFIRMED.
2. **Reports 12 and 13 disagree on Haunted Duels.** 12 calls it the cleanest case with no owner tie; 13 calls it a creator studio.
3. **industry C17:** Hacksaw's game counts are Q3, not January to September.
4. **industry C10:** the launch-decay figures are for the 40 biggest launches only.
5. **3-COMEDY:** the 48% aged 35-54 figure is all online casino players, not slots; the pallbearers' 10M BBC views are not on the cited page.
6. **Report 12:** "hard to stop" was a warning on the page, not a tester's finding.
7. **community CM05-CM07:** the counts are whole topic codes, so they overstate "drain", "rigging" and "reskin" complaints.
8. **craft C64 and C66:** the UK rule still allows a brief sound; 50-60 effects is a ceiling.

## Every wrong or overstated claim, with corrected wording
- **science/claims.csv · SCI-C09** (partly): Curiosity was the only play-time predictor, n=1,699. 'Largest preregistered test' is not shown. Say: 'in one preregistered test, n=1,699'.
- **science/claims.csv · SCI-C61** (partly): n=1,002 is online roulette at one spin per 60 s, not slots at 2.5 s. Say: 'very slow roulette cut spend; after the UK 2.5 s rules long sessions fell 7.8 to 6.9%, no control'.
- **science/claims.csv · SCI-C66** (partly): Two different designs: visible sure jackpot +20.3%, progressive +17.8%, above average bet. Only the first is a 'visible road'.
- **industry/claims.csv · C02** (partly): Report gives years for only 9 of the top 25 in what was read; 12 of 24 rests partly on affiliate dates I did not open.
- **industry/claims.csv · C06** (partly): 5/17 v 1/34 and 8/17 v 26/34 match the csv. Cited listing page shows none of these fields.
- **industry/claims.csv · C07** (partly): 9/17 v 6/34 and 13/17 v 13/34 match the csv; game pages not opened.
- **industry/claims.csv · C08** (partly): Counts match, but 'high' mixes High, 4/5, 4.5/5, 5/5 and 13 titles have no volatility.
- **industry/claims.csv · C10** (partly): 21/10/4% is for the 40 biggest launches (100,000+ bets), not the typical launch. 21 of 105 of 497 is right.
- **industry/claims.csv · C17** (not supported): 19 in-house + 26 partner games (12+15) are the THIRD QUARTER (Jul-Sep), not Jan-Sep. Top-10 52% (45%) is also Q3, search summary only.
- **industry/claims.csv · C26** (partly): GBP5 and GBP2 right. Buy-ins were withdrawn after a 2020 warning; the article names no formal ban. Say: 'withdrawn after a UKGC warning'.
- **industry/claims.csv · C31** (partly): Sign-up stop on 11 Dec confirmed; full closure disputed; CA/NY pages gave 403.
- **community/claims.csv · CM05** (partly): 40 is every negative 'maths feel' line, not only draining or dead base game (includes volatility, level difficulty, studio gripes).
- **community/claims.csv · CM06** (partly): 31 is all fairness complaints (ads, support, lost rewards too). Only about a dozen are about scripting or rigging.
- **community/claims.csv · CM07** (partly): 29 is all boredom complaints; about 12 mention repetition, reskin or copy.
- **craft/claims.csv · C64** (partly): UK rule bans win-style effects but allows showing the amount, winning lines and a brief sound. Say: 'no win celebration', not 'no sound or show'. Our own rule is stricter.
- **craft/claims.csv · C66** (partly): The speaker says slots use NO MORE THAN 50-60 effects: a ceiling, not a need.
- **2-INDUSTRY.md · Remember Gulag and Mental** (partly): Donation and early refusals confirmed. 'Renamed after backlash' rests only on OLBG, which blocks ClaudeBot.
- **2-INDUSTRY.md · Pissed rule** (partly): Five Donks, then one more each time: confirmed. The 25/50/75% bonus chances were not seen.
- **3-COMEDY.md · Dancing pallbearers 10M+ BBC views (Wikipedia)** (not supported): The page gives no view count for the BBC report. Drop the number (it gives 400M for a later YouTube remix).
- **3-COMEDY.md · UK slots age 48% 35-54, 32% 18-34, 41% women** (partly): 48% is for online CASINO players, not slots. Say: 'slots: 32% aged 18-34, 41% women'.
- **12-WHY-THEY-WORKED.md · Ganja about 500 bets per player each month** (partly): 412 (Aug), 500, 503, 540, 442 (Dec). Say '410-540'.
- **12-WHY-THEY-WORKED.md · Candy tester: half return, hard to stop** (not supported): 44 of 100 moves paid nothing is a test. 'Hard to stop' is a warning list ('may not suit you if'), not a finding. Delete it.
- **12-WHY-THEY-WORKED.md · Haunted Duels: no owner tie found** (partly): Report 13 grades Evoslot a creator studio. Say: 'report 13 found a streamer link (X only, I could not open it)'. Do not call it clean.
- **13-ADVANTAGE-AUDIT.md · Paperclip listed under Easygo Games, calls itself independent** (partly): Listing confirmed; the page has no independence statement by Paperclip.

## Could not open
- **science/claims.csv · SCI-C11** (could not open): Springer 503. Summary confirms middle beat minimal (p<.05), not 12.3%, .048 or .193.
- **science/claims.csv · SCI-C43** (could not open): Direction confirmed; 78.0% and 69.2% not seen.
- **industry/claims.csv · C01** (could not open): SlotCatalog returns 403. A lobby-age claim resting on it is unchecked.
- **craft/claims.csv · C06** (could not open): lcb.org robots.txt blocks ClaudeBot. The figure should not rest on this page.
- **craft/claims.csv · C72** (could not open): Audiokinetic returns 403.
- **3-COMEDY.md · This is fine still sold as a toy** (could not open): NPR did not answer.
- **12-WHY-THEY-WORKED.md · Drake $12.68M on Ganja** (could not open): rg.org returns 403.
- **13-ADVANTAGE-AUDIT.md · Valkyrie made Trainwreckstv co-owner 24 Mar (CONFIRMED)** (could not open): X returned 402; a search found nothing. Downgrade to 'unverified' until a person opens the post.
- **13-ADVANTAGE-AUDIT.md · Evoslot: Kazlic builds it (CONFIRMED)** (could not open): X returned 402; search found no link. By the report's own rule, one person's bio and post is not CONFIRMED.

## Sources that refuse AI readers
The research cites pages on sites whose robots.txt blocks ClaudeBot: next.io (reports 12 and 2, community statements), olbg.com (report 2), lcb.org (craft C06, report 2's Shiva case), intergameonline.com (report 13) and dl.acm.org (science SCI-011, 018, 019). I did not open next.io, olbg, lcb or intergameonline pages; for the two ACM papers I checked, I used university-hosted copies. Also refused or blocked here: slotcatalog.com, sbcamericas.com, rg.org, sweepsy.com, audiokinetic.com.
