# Dark comedy and modern-life games on Stake Engine: the census

Numbers read 24-25 December 2026 from the official [Engine Insights API](https://stake-engine.com/api/insights/directory). Claims are MEASURED unless marked OPINION.

Files: [taken.csv](taken.csv) (search this before any new idea), [census.csv](census.csv) (all 2,024 candidates).

## The answer

1. **The joke type does not pick winners. The studio does.** Candidates from a studio with another top-200 game reached 10,000 players 54% of the time (94 of 175). For all others it was 2% (37 of 1,849).
2. **"The character changes the board" did not beat decoration.** This is a no-difference result, not proof that acting is useless.
3. **Death/afterlife and gross-out are the best-supported joke types.** Both beat their own studio's other games. The groups are small, and the larger name-only groups show much less (+4 and +3), so treat this as a lean, not a rule.
4. **An animal or a sad loser alone gives nothing extra.**
5. **Two small-studio slots already do what we plan:** Hard Hat Havoc and Dead And Breakfast.

## How it was done

- All 13,785 live games. I read every name that was not only generic words, without player numbers, and picked 2,024 candidates.
- Only 351 of them have a public description (17%). I tagged those before joining player numbers. 314 are in the category.
- **Age rank** = where a game stands among all games released within about a week of it (wider when few came out). 50 is average, 100 is best.
- **Small studio** = no *other* game in the top 200, by all-time or 30-day players.
- **Own-studio test** = the game's age rank minus the average of that studio's other games. This is the fairest test, because it removes studio size.

## Joke type (314 described games)

| Joke type | n | Median players | 10K+ | Age rank | Rank, one vote per studio | Luck p | Against own studio's other games (range) |
|---|---|---|---|---|---|---|---|
| Family / old folk | 11 | 390 | 0 | 74 | 73 | 0.006 | +24 (+16 to +32), only 5 studios |
| Revenge | 9 | 361 | 2 | 66 | 66 | 0.09 | +8 (-6 to +22) |
| Death / afterlife | 27 | 398 | 4 | 61 | 62 | 0.03 | **+13 (+5 to +21)**, 20 studios |
| Gross-out | 18 | 226 | 1 | 53 | 54 | 0.54 | **+17 (+8 to +25)**, 9 studios |
| Satire (job, tech, money, politics) | 70 | 242 | 3 | 52 | 51 | 0.75 | +7 (0 to +13) |
| Other | 44 | 264 | 7 | 52 | 51 | 0.80 | +3 (-4 to +10) |
| Crime gone wrong | 40 | 263 | 3 | 49 | 49 | 0.71 | +5 (-4 to +13) |
| Absurd animal | 49 | 208 | 6 | 45 | 44 | 0.18 | 0 (-7 to +6) |
| Character's misery | 46 | 217 | 4 | 44 | 41 | 0.05 | -2 (-11 to +8) |

What to trust:
- I tagged the 351 games twice, both times before joining players. The joke tag matched on 239 (68%). Death (+17) and gross-out (+12) stayed positive in the other pass.
- Family does not hold up. Three of the 11 are weed-granny games, and across all 30 names with a granny or grandpa word the rank is 55 (p 0.37), so a granny alone is average.
- Misery is weak in both passes (44 and 41), but not clearly below average.
- About 60 comparisons were made. Around 3 would look good by luck alone.

## Does the character change the board?

| What the character does | n | Median players | 10K+ | Age rank | Small studios only: rank against other small studios | Against own studio's other games |
|---|---|---|---|---|---|---|
| Changes symbols | 139 | 259 | 15 (11%) | 53 | 52 | +6 (+2 to +11) |
| Triggers a feature | 39 | 242 | 1 (3%) | 46 | 47 | +3 (-7 to +14) |
| Decorates only | 53 | 302 | 5 (9%) | 55 | 54 | +5 (-4 to +13) |
| No character | 45 | 253 | 5 (11%) | 57 | 54 | +10 (+3 to +16) |
| Is the game piece (burst games) | 30 | 182 | 3 (10%) | 35 | 28 | -7 (-14 to +1) |

- My first tagging pass gave decoration 43 instead of 55, so that row moves with the tagging. The two passes matched on 245 of 351 (70%).
- All 3 small-studio games over 10,000 players in this table change the board (3 of 125, about 0.3 expected). None of the 48 decorating ones got there. Three games is a hint, not proof.
- Comedy burst games did badly in both passes (35 and 34). I did not check whether burst games in general do badly.
- Descriptions say what a character does, not how well it is animated. This data cannot judge animation quality.

## By name group (all 2,024, premise not verified)

| Group | n | Median players | 10K+ | Age rank | Against own studio |
|---|---|---|---|---|---|
| Weed | 43 | 970 | 2 | 68 | +14 (+9 to +20) |
| Flirty | 80 | 583 | 1 | 61 | +5 (-1 to +10) |
| Drinking | 49 | 372 | 6 | 56 | +4 (-1 to +9) |
| Internet meme | 264 | 985 | 22 | 54 | +3 (-1 to +6) |
| Gross / rubbish | 131 | 354 | 5 | 54 | +3 (-1 to +7) |
| Money / crypto | 142 | 1,142 | 11 | 53 | -1 |
| Politics | 46 | 466 | 3 | 53 | +2 |
| Funny animal | 218 | 434 | 23 | 52 | +2 |
| Death comedy | 123 | 369 | 5 | 52 | +4 (-1 to +8) |
| Food | 53 | 411 | 4 | 51 | -1 |
| Crime | 215 | 388 | 9 | 51 | 0 |
| Jobs | 243 | 517 | 18 | 50 | +1 (-2 to +5) |
| Odd | 269 | 451 | 15 | 50 | +1 |
| Home / family | 148 | 334 | 7 | 48 | -1 |

**Job themes are average here, not bad** (n=243). That is softer than the earlier finding used to withdraw REPLACED.

## What separated the ones that worked

**Studio record (small studios only).** Average rank of the studio's other games against this game's result:

| Other games' average rank | Candidates | This game's age rank | Reached 10K |
|---|---|---|---|
| No other games | 161 | 38 | 5 |
| Under 30 | 305 | 30 | 0 |
| 30 to 50 | 667 | 43 | 1 |
| 50 to 70 | 453 | 58 | 7 |
| 70 and up | 263 | 78 | 24 |

The link between a game and its studio's other games is strong (0.70 over 1,537 games; 0.62 for small studios only). It could be quality, promotion or loyal players. The data cannot say which.

**Max win.** Among small studios, age rank rises with it: up to 5,000x 38 (n=242), 10,000x 44 (356), 25,000x 50 (687), 50,000x 55 (468), above that 60 (96). OPINION: better studios may simply choose bigger caps, so this is not proof of cause.

**They fade.** For the 96 candidate hits released before 25 September 2026, the last 30 days bring a median 2.2% of their all-time players. Other hits fade the same way (2.4%, n=702). Comedy does not hold players longer.

## Matched pairs

I chose these after seeing the numbers, to look for differences. They illustrate; they do not prove. "Name only" means the premise was not verified.

| Hit | Flop | Players | Studio's other games, average rank | What visibly differed |
|---|---|---|---|---|
| Lazy Santa (Paperclip, 17 Dec) | Lazy Santa (CC Studios, 29 Nov) | 75,191 / 548 | 91 / 26 | Same name, name only. Studio explains it |
| Dead And Breakfast (15 Dec) | Vampire Spa (Beachside, 4 Dec) | 4,018 / 669 | 97 / 37 | Hit has named guests with set multipliers and a waiter who changes symbols. Studio also stronger |
| Hard Hat Havoc (24 Nov) | Wrecking Ball (8 Oct) | 12,730 / 763 | **56 / 57** | **Equal studios.** Hit has a character who throws the ball; flop is name only |
| Toilet Rolls (22 May) | Toilet Rush (5 Jun) | 9,443 / 3,922 | **51 / 79** | **Weaker studio won.** Name only, reason unknown |
| Babushka Boom (3 Nov) | Granny Slam (3 Nov) | 2,435 / 223 | 50 / 27 | Same day. Hit: granny shoots a goose, 50,000x; flop 25,000x |
| Mummy Issues (16 Nov) | Mummy and Danny (7 Dec) | 15,420 / 281 | 94 / none | Clear pun; 50,000x against 3,840x. Studio also stronger |
| Crazy Cat Lady (29 Jul) | Krazy Karen (9 Aug) | 12,447 / 2,263 | 90 / 50 | 50,000x against 25,000x. Studio also stronger |
| Sewer Shellbacks (20 Aug) | Toilet Flush (11 Aug) | 10,489 / 2,449 | 85 / 45 | Same max win. Studio explains it |
| Holy Toilet (15 Nov) | Sewer Kings (30 Nov) | 4,313 / 462 | 92 / 54 | Studio explains it |
| MOO-FO 2 (14 Nov) | Cow Abduction (26 Nov) | 3,665 / 459 | 83 / 66 | Pun name and a sequel; 50,000x against 20,000x |
| Repo Man (11 Nov) | Repo Riot (29 Oct) | 1,524 / 233 | 66 / 26 | Hit has a character with a target (the rich); flop has none |
| Monday Again (8 Nov) | Mad Monday (19 Nov) | 1,413 / 202 | 73 / 32 | Hit's worker staples symbols. Studio also stronger |
| Jingle Junkies (17 Dec) | Drunk Santa (22 Nov) | 4,049 / 260 | 94 / 38 | Studio explains it |
| Loan Shark (Paperclip, 10 Aug) | Taxman (4 Aug) | 107,252 / 1,826 | 91 / 46 | Pun and animal against a plain job title. Big studio |
| Tongue Game (Twist, 22 Sep) | Open Wide (27 Oct) | 181,324 / 286 | 76 / 41 | One tongue grabs prizes; the flop's mouth is the frame. Big studio |
| Bank Basher 2 (Twist, 14 Oct) | Wreck the Bank (18 Nov) | 62,471 / 284 | 76 / none | Hit has characters, flop has none. Big studio |

In 14 of these 16 the hit's studio had the better record, or the flop's studio had no other game. Only Hard Hat Havoc and Toilet Rolls won without a studio advantage.

## Small-studio successes

All 37 candidates over 10,000 players from studios with no other top-200 game. The base rate for small studios predicts about 28 (p 0.04).

**What the game does is known (3):**
- **Hard Hat Havoc** (VANDAL, 24 Nov 2026), 12,730 players in a month. A bulldozer robot throws up to three wrecking balls; each cell hit turns wild. In the bonus he knocks a building down. 50,000x.
- **Shooting Nun** (Blackout, 19 Oct 2026), 14,118. Each goat starts a chase; each shot leaves a wild whose multiplier doubles. 40,000x. Its sequel made 4,598.
- **Splat** (Partyhat Play, 6 Jun 2026), 19,802. A gorilla fires paintballs that become multiplier wilds. 20,000x.

**Name only, premise not verified (34):** Sword Drop 250,462; SlotGPT 52,605; Rotten Fruits 40,368; Bonk Boi 34,143; Brainrot Jackpot 27,271; Suckers 27,190; Sixseven 24,855; brainrot-slot 24,325; No Chill Phil 22,694 (sequels 17,784 and 14,766); Shrex 20,636; Mr. Egg City 19,737; Smells Like Crypto 18,717; Limbo Trader 18,567; Glory to Labor! 16,291; Mummy Issues 15,420; Moles Gone Wild 15,230; Beer Pong 14,264; Hippie Pop 13,682; Short Duck 13,366; Fat Eddie 13,329; Brainrot Bonanza 13,010; Welding Willi 12,449; Crazy Cat Lady 12,447; Cuck Cluck 12,364; Dead Ass 12,304; Trash Bandits 12,071; 101 Dead Pets 11,941; Mr. Egg MMA 11,112; Streamer Bonanza 10,558; Sewer Shellbacks 10,489; Crypto Boyz 10,419; Obey The Reptillians 10,036.

Games from 2025 had far less competition (median 10,048 players for a December 2025 release, 197 for December 2026), so the 2025 names here are weaker evidence.

**Rising, too young for 10,000:** Thor Loser 9,586; Jingle Junkies 4,049; **Dead And Breakfast** 4,018 (coffins grow into wild reels, bats turn symbols wild, a waiter swaps the board to breakfast); Bad Medicine 3,822; **Roached** 3,548 (cockroaches and a swatter, the studio's only game).

## Premises nobody uses

Checked against all 13,785 names and the 2,956 games whose details I fetched. Nothing found:
- human funeral or hearse (undertaker crews exist: Coffin Crew, 226 players)
- in-laws at the family dinner
- wrong family or school photo
- driving test or driving instructor
- flat-pack furniture
- house viewing with an estate agent
- self-checkout
- sat-nav giving bad directions
- TV shopping channel
- IT support
- window cleaner
- lost-pet posters

One weak use each: insurance fraud (Playin Dead), human wedding (WeddingCrush), waiting-room paperwork (Paper Pusher), dog walking (Dog Pound).

Will reading is also free on Engine, but our own bank already has it (RIP Grandpa).

OPINION: funeral and in-laws sit closest to the types that did best. An empty premise may be empty because nobody wants it.

Close but not the same: a fake fortune teller. Nothing uses those words, but seance games exist and Madame Mystery (10,000+ players) could not be checked.

**Crowded (rough name counts):** heists (118), devils and hell (78), chickens (75), weed (63), "Lazy" characters (Paperclip owns this), laundromats (5), pawn shops (10), raccoons and possums (19).

## Limits

- 83% of candidates have no public description, so their premise is only a guess from the name. Described and undescribed games rank the same (52 and 53).
- About 10,800 smaller games were checked by name only. A premise hidden behind an unrelated name would be missed.
- My first name pass missed some. A keyword search added 1,494 names to `taken.csv`; many are not comedies, and they are not in the statistics.
- One tagger did both passes, so the tags are not independent. I had seen a few player numbers earlier (Ganja Snail, Loan Shark).
- `mechanic_auto` and `bonus_names_auto` in `census.csv` were pulled by script and have gaps.
- Players are not profit. Promotion on Stake is not visible.
- Dung Roller, our own game, is one of the 314 and does not change any result.
- For a few minutes the download ran up to about 9 requests at once, above the limit of 3. It was fixed with a lock.
