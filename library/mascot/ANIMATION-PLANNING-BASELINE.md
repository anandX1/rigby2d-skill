# How animation is decided and planned: the baseline (research, 19 December 2026)

Studio rule: research this once, properly, from respected sources, then use it every time. Don't invent from scratch. Get the hang of it first, then tweak.
This is the baseline. [CARTOON-ANIMATION-RULES.md](CARTOON-ANIMATION-RULES.md) keeps the timing numbers.
[MOVE-IDEATION.md](MOVE-IDEATION.md) is superseded where it disagrees with this page.

---

## 0. The sources (what the industry learns from)

| Source | What it gives us |
|---|---|
| Thomas & Johnston, *The Illusion of Life* (Disney, 1981) | The 12 principles. [Alan Becker's 12-video series](https://www.openculture.com/2015/04/disneys-12-timeless-principles-of-animation-demonstrated-in-12-animated-primers.html) shows each in about 2.5 min. |
| John Lasseter, [*Principles of Traditional Animation Applied to 3D Computer Animation*](https://courses.cs.washington.edu/courses/cse557/08wi/projects/animator/linkedItems/lasseter.pdf) (SIGGRAPH 1987) | Same principles in software. The meaning stays; only how you apply it changes. Every action is driven by a thought. |
| Richard Williams, [*The Animator's Survival Kit*](https://www.awn.com/print/animationworld/animators-survival-kit-most-valuable-how-animate-book-you-will-ever-want-own) | Keys, extremes, breakdowns, timing vs spacing, takes, accents, weight. |
| Preston Blair, [*Cartoon Animation*](https://quarto.com/books/9781633228900/cartoon-animation-with-preston-blair-revised-edition) | Cartoon construction, character types, expressions, **the take**, mouth chart. |
| Eric Goldberg, [*Character Animation Crash Course*](https://www.cartoonbrew.com/books/eric-goldbergs-character-animation-crash-course-5906.html) | Cartoon acting. Movement must serve the character's intent, or it is wasted. |
| Ed Hooks, [*Acting for Animators*](https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781003289753) | Acting = action in pursuit of an objective, overcoming an obstacle. Freeze any frame and ask "what are you doing?" ([Cartoon Brew analysis](https://cartoonbrew.com/ideas-commentary/disneys-frozen-the-acting-and-performance-analysis-97605.html)). |
| Walt Stanchfield, *Drawn to Life* ([class notes PDF](https://archive.org/download/ART15PDT/ART-7-GDF.pdf)) | Gesture first, line of action, every line serves the gesture. |
| Jonathan Lyons, [*Comedy for Animators*](https://www.oreilly.com/library/view/comedy-for-animators/9781317679547/) | Gags and comic events (ch. 9), comic acting (ch. 11), structure (ch. 8). |
| Chuck Jones, *Chuck Amuck*, and [the Road Runner rules](https://www.mentalfloss.com/article/62035/chuck-jones-rules-writing-road-runner-cartoons) | Give a character **disciplines**: rules that limit the game. Humiliation beats harm. Timing is "the spine of humor" ([PBS](https://www.pbs.org/wnet/makeemlaugh/?p=26)). |
| Tex Avery, via [6 lessons Jones learned from Avery](https://www.cartoonbrew.com/educational/6-comedy-lessons-that-chuck-jones-learned-from-tex-avery-104583.html) and [rule of three in Avery](https://tralfaz.blogspot.com/2024/09/the-rule-of-three.html) | Two false starts, then the gag. Extreme takes. |
| Jonathan Cooper, [*Game Anim*](https://www.routledge.com/Game-Anim-Video-Game-Animation-Explained/Cooper/p/book/9780367707651) ([12 principles in games excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)) | Game-specific fundamentals. Principles reframed for loops and states. |
| AnimSchool, [Breathing life into idle animations](https://blog.animschool.edu/2024/06/14/breathing-life-into-idle-animations) | Idle = base loop broken by rare variations every 3–6 loops. Never repeat the same fidget. The seam must be invisible. |
| GDC 2019 Animation Microtalks ([Kotaku write-up](https://kotaku.com/i-spoke-at-gdc-2019-and-gave-a-short-talk-at-the-animat-1835809460)) | Idles as the only place a game character acts freely. |
| Laban Movement Analysis ([Wikipedia](https://en.wikipedia.org/wiki/Laban_movement_analysis), [Neff perceptual study](https://www.cs.ucdavis.edu/~neff/papers/TAP__The_perceptual_consistency_and_association_of_the_LMA_Effort_Elements.pdf), [EMOTE](https://www.cis.upenn.edu/~badler/siggraph00/emote.pdf), [PERFORM, ACM TOG 2016](https://www.cs.ucdavis.edu/~neff/papers/PERFORM_TOG.pdf)) | A measurable way to give movement a personality (see §2). |
| Wallbott 1998, *Bodily expression of emotion* ([summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC7432155)); Kleinsmith & Bianchi-Berthouze 2013, [*Affective body expression* survey](https://core.ac.uk/download/158249668.pdf) | Research: the body carries emotion even with the face hidden. Collapsed posture = shame/sadness; pride is shown more with the body than the face. |
| Shawn Kelly, [5 steps for blocking](https://animationmentor.com/blog/5-key-steps-for-effective-blocking/); Carlos Baena, [thumbnails](https://carlosbaena.com/resourcethumbnails); Victor Navone (Pixar), thumbnail galleries | How a pro plans a shot: reference → thumbnails at each weight change → simple, clear blocking → polish. |
| Wang et al. 2006, *The Cartoon Animation Filter* (SIGGRAPH) | Automatic anticipation and follow-through. Already used in our push tool. |

---

## 1. The planning process (what pros do, in order)

| # | Step | Output | Source |
|---|---|---|---|
| 1 | **Context.** Where it plays, how often, how long, what triggers it, what the player looks at | One line per field | Cooper; slot practice |
| 2 | **Character truth.** Who he is in one sentence + Laban profile (§2) + his disciplines (Jones rules) | Character card | Hooks, Jones, Laban |
| 3 | **Objective and obstacle.** What he wants in this move, and what's in the way | One sentence | Hooks |
| 4 | **Many ideas, fast.** 20+ one-line ideas, then thumbnails of the best 5. Quantity first, judge later | Idea list + thumbnails | Baena, Navone |
| 5 | **Pick with gates** (§4) | 1–3 survivors | — |
| 6 | **Act it.** Film it (phone, or Google Flow / [Runway Act-Two](https://www.imagine.art/blogs/best-ai-video-models-for-motion-control-and-animation) / Wan-Animate) | Reference video | Kelly, De Lotto |
| 7 | **Thumbnail from the reference** at every big change of weight or pose, with the frame number. Then push each pose further than the video | Key pose sheet | Kelly |
| 8 | **Golden poses.** Silhouette test (fill it black, does it still read?), clear line of action | 3–6 keys | Stanchfield, [silhouette check](https://www.lynda.com/Animation-tutorials/Silhouetting-flow/134617/159431-4.html) |
| 9 | **Timing chart.** Beats in seconds, fast vs slow contrast, holds, accents | Beat table | Williams, Jones |
| 10 | **Block** (keys only, stepped). Review. Only then spline | Blocking video | Kelly, Nguyen ("rushing to polish is like pulling teeth") |
| 11 | **Polish.** Overlap, follow-through, secondary action, face last | Final | Lasseter, Kelly |
| 12 | **Gates + side-by-side** with a top game at the same size | Pass/fail | studio rule |

---

## 2. Personality in numbers: Laban Effort

Every movement has four qualities. Each is a slider between two ends ([Laban](https://en.wikipedia.org/wiki/Laban_movement_analysis)):

| Factor | One end | Other end |
|---|---|---|
| **Weight** | light | strong / heavy |
| **Time** | sustained (unhurried) | sudden |
| **Space** | indirect (wandering) | direct (pinpoint) |
| **Flow** | free (loose) | bound (controlled) |

These four factors are separate: you can change one and keep the others.
Research maps them to personality traits ([PERFORM](https://www.cs.ucdavis.edu/~neff/papers/PERFORM_TOG.pdf)). Viewers read them reliably ([Neff](https://www.cs.ucdavis.edu/~neff/papers/TAP__The_perceptual_consistency_and_association_of_the_LMA_Effort_Elements.pdf)).

**Bun's baseline profile** (worked example):
- **At rest:** heavy, sustained, indirect, free. A lazy boss sinking into himself.
- **When he acts:** strong, **sudden**, **direct**, bound. A boss who snaps.
- **The comedy is the switch.** Long lazy holds, then one sudden precise action, then straight back to lazy.

This is the same contrast Lazy Vampire and Lazy Santa use. Every move must show both halves.

---

## 3. The rules: do and don't

### Do
1. **Every move starts with a thought.**
   - Show it first: eyes or brows, then body (Lasseter, Hooks).
   - The player should see him decide.
2. **Know the objective.** Freeze any frame: can you answer "what is he doing, and why?" (Hooks).
3. **Pose to pose for cartoon moves.** Strong keys, few in-betweens, snaps between holds (Williams, Blair).
4. **Contrast in timing.**
   - Slow, slow, FAST, hold.
   - Even timing reads as robotic (Jones: one frame decides the laugh).
5. **Anticipation before every big action, opposite in direction.**
   - The bigger the action, the bigger the antic.
   - Gags live in the "pregnant moment" before the punchline ([PBS on Jones](https://www.pbs.org/wnet/makeemlaugh/?p=26)).
6. **Hold the payoff pose** long enough to read: 6–24 frames.
7. **Rule of three.** Setup, setup, twist (Avery).
8. **Disciplines.** Fix his rules and never break them (Jones). For Bun:
   - he never runs;
   - he never looks impressed;
   - the roller always obeys him;
   - he gets the last smirk.
9. **Body first, face second.** The body carries the emotion (Wallbott, Kleinsmith). The face only confirms it.
10. **Silhouette must read at slot size.** Test at the real phone size.
11. **Overlap and follow-through** on ears, belly, tail and roller after every stop.
12. **Idle = base loop + rare moments.**
    - The base loop is calm and the seam is invisible.
    - Moments come every 3–6 loops.
    - Never the same moment twice in a row (AnimSchool).
13. **Name every clip after its game event** (`idle`, `idle_moment_n`, `win_small`, `win_big`, `bonus_start`).

### Don't
1. **No chores**: scratching, stretching, yawning on a loop. They have no objective. The art director rejected these.
2. **No move that can't repeat.**
   - A big gag every 2–3 s gets boring (the boomerang lesson).
   - Big gags are rare moments.
   - The base loop stays small.
3. **No even timing, no floaty motion.**
   - No sine waves on everything.
   - Formula motion is banned (studio rule).
4. **No hands across the face.** No limb crossing the head in a way that breaks the silhouette.
5. **Don't pull the eye from the board** during spins. The idle stays quiet. The board is the star ([slot practice](https://gamixlabs.com/blog/the-evolution-of-2d-animation-in-slot-games-modern-techniques-production-insights/)).
6. **Don't celebrate a result at or below the price.** Hard rule.
7. **No swapping whole drawings.** One body in pieces.
8. **Don't polish before the blocking is approved** (Kelly, Nguyen).
9. **Don't copy other games' moves.** Study their structure, invent our own.
10. **No mixed expressions.** One clear emotion per beat.

---

## 4. Gates every move idea must pass before it is animated

1. **Objective:** he wants something, and it fits his character truth.
2. **Thought shown:** a visible decide-beat before the action.
3. **Contrast:** it uses the lazy → snap → lazy switch.
4. **Repeat test:** watched 20 times in a session, it still isn't annoying (base loop), or it is rare enough (moment).
5. **Silhouette:** all keys read at phone size, filled black.
6. **Rig-possible:** our pieces can do it without new drawings, or with one listed swap.
7. **Board-safe:** it doesn't cover or pull from the board during play.
8. **Rules:** no celebration at or below the price; flat art; not cute or innocent.
9. **Original:** not a copy of another game's move.

---

## 5. The move card (fill one per move, before any keying)

```
Move: ________   Event/trigger: ________   Length: __ s   How often: ________
Objective: he wants ________ but ________ (obstacle)
Laban: rest = W__ T__ S__ F__   action = W__ T__ S__ F__
Gag shape: (setup-setup-twist / take / slow burn / reversal / topper / prop transform)
Beats (s):  0.0 ____  |  __ ____  |  __ ____  |  __ hold  |  __ settle
Golden poses (3-6): 1 ____ 2 ____ 3 ____
Face per beat: brows ____ eyes ____ mouth ____
Overlap: ears / belly / tail / roller
Reference: video file ____   thumbnails ____
Gates 1-9: pass/fail each
```

---

## 6. Baseline plan for Bun (worked example)

| Clip | When | Length | Plan |
|---|---|---|---|
| `idle` base loop | Always | 8–10 s | Heavy and sustained. Breath, belly settle, a slow half-lid, one tiny ear overlap. Face nearly still. Seam invisible. |
| `idle_moment` ×5–7 | After 6 s of rest, then every 25–45 s, never the same twice | 2–4 s | Pick from your gag ideas (MOVE-IDEATION.md), each run through the gates and a move card. |
| `win_small` | Win above the bet, no banner | ~1 s | One thump or nod-smirk. Body only. |
| `win_mid` | Nice / Big banners | 2 s | Thump ladder step 2. |
| `win_big` | Super / Mega | 3–4 s | Bigger take, roller involved. |
| `win_huge` | Epic / Legendary / Max | 5–6 s | Full take: squash, stretch, hold, smug settle. |
| `bonus_start` | Bonus trigger | 3–4 s | "Fresh Coat": he paints over the board (backup: "Boss Seal"). |

**Order of work:**
1. Loop first, beside Lazy Vampire / Lazy Santa at the same size.
2. Then one moment.
3. Then the win ladder.
4. Then bonus start.

Nothing new until the loop passes.
