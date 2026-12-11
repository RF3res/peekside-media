# Peekside weekly review — 2026-12-11 (week 2)

Window: 2026-12-04 → 2026-12-11 (Metricool brand 8475762), with 2026-11-13 → 2026-12-11 (28 days = the whole life of the account) for context.
YouTube per-video numbers come from the public channel page (Metricool's YouTube per-video connectors returned empty again); Metricool gave only channel-level daily views and subscribers.
**Still a small sample (6 new videos). Patterns below are tentative — run them as experiments.**

## 0. Process problems found (fix first)

1. **No video on Dec 10 or Dec 11.** The daily task generated the cat-purr narration twice (voice/2026-12-10-cat-purr and voice/2026-12-11-cat-purr) and then stopped: no video, cover, log line or Metricool post exists for either day. The task is stalling after the voice step. Topic 37 (cat purr) is still pending — reuse the newest voice files instead of generating them a third time.
2. **Flu was posted twice on Dec 7** (Metricool 457384020 at 18:00 and 458230827 at 18:45 to IG, TikTok, YouTube). The two copies split views on IG (134 + 117), and the second IG copy had a 71% skip rate. The duplicate YouTube copy is no longer on the channel page.
3. log.csv has no line for the duplicate or for Dec 10/11.

**Rule:** before scheduling, list Metricool's scheduled/published posts for today and do not create a second post for a slug that already exists. If a day fails, publish the next pending topic the next day — never two posts on one day, never skip silently.

## 1. The week in numbers

| Video (hook) | Pillar · hook type · length | YouTube views | IG views / reach | IG avg watch (% of video) | IG skip (first 3s) | FB views / avg watch | TikTok views | Likes · comments · shares · saves |
|---|---|---|---|---|---|---|---|---|
| muscle-soreness — "Leg day pain isn't lactic acid." | body · myth-bust · 43.5s | 1.2K | 139 / 113 | 12.5s (29%) | 42.2% | 214 / **18s** | 425 | IG 2, FB 1, TT 9 · 0 · 0 · 0 |
| **black-ice — "Hit black ice? Never slam the brakes."** | danger · "never" · **31.0s** | **1,258** (16 likes) | **1,575 / 1,355** | **13.3s (43%)** | **35.5%** | 262 / 2s | 353 | IG 30, TT 4, YT 16 · 0 · **IG 1 share · IG 2 saves** |
| dog-chocolate — "Chocolate makes a dog's heart race. For hours." | pets · claim · 33.5s | 1K | 116 / 101 | 5.7s (17%) | 58.8% | **1** / 2s | 373 | TT 4 · 0 · TT 1 share · 0 |
| flu-aches — "The flu doesn't make you ache. Your body does." | body · myth-bust · 35.2s | 1K (+ duplicate) | 134 + 117 (dup) | 7.2s / 5.2s (21% / 15%) | 57.7% / 71.0% | 211 / 3s | 329 | IG 3+1, TT 2 · 0 · 0 · 0 |
| contagious-yawn — "You'll probably yawn before this ends." | body · participation · 35.2s | 1K | 171 / 136 | 12.5s (35%) | 36.8% | 239 / 6s | 393 | IG 1, TT 1 · **TT 2 comments** · TT 1 share · 0 |
| garage-car — "Never warm up your car with the garage shut." | danger · "never" · 33.6s | 996 (2 days) | 124 / 111 | 9.2s (27%) | 43.0% | 196 / 4s | not synced yet | IG 2, FB 2 · 0 · 0 · 0 |
| *(context)* hold-sneeze, Dec 3 — "Never hold in a sneeze like this." | body · "never" · 38.5s | 971 | 261 / 214 | 13.8s (36%) | 33.5% | 201 / 11s | **704** | IG 1, TT 8 · 0 · IG 1 share · 0 |

Week totals (6 videos, Dec 4–9 publishes): **≈ 11,800 views** — YouTube ≈ 6,450 (55%), IG ≈ 2,380 (black-ice alone 1,575), TikTok ≈ 1,870 (garage not synced), FB ≈ 1,120.
YouTube channel daily views (Metricool): Dec 4: 1,560 · Dec 5: 1,531 · Dec 6: 1,212 · Dec 7: 1,001 · Dec 8: 1,074 (Dec 9–11 not synced). **Subscribers 4 → 8.**
Followers: IG / FB / TikTok follower growth not reported for this window by Metricool.

Not available / gaps:
- YouTube per-video watch time, % viewed and swipe-away rate: Metricool empty. Views above are public counts (rounded "1K" on most).
- TikTok reach, full-watch rate, average watch time, traffic source and saves: returned empty for every video.
- Facebook reach: reported as 0 for every reel (not provided). FB shares/saves not exposed for reels.
- IG "retention" field empty; % watched = average watch time ÷ length.
- Comments: none readable except the TikTok yawn count (2); no comment text available.

## 2. What held attention, what flopped

- **Best: black-ice.** It is the only video any platform pushed beyond its test batch: Instagram sent it to 1,355 people (≈10× every other reel), it had the lowest skip (35.5%), the highest % watched (43%), and the first shares and saves we've ever had. It was also the shortest (31s). What it had: an everyday scene the viewer recognises in frame 1 (a car on a road), a "never do X" command, a clear what-to-do payoff, and a seasonal reason to care that week.
- **Worst: dog-chocolate** (IG 17% watched, 58.8% skip, Facebook delivered it to 1 person) and **flu-aches** (21%/57.7% skip, plus the duplicate at 71%). Both are strong seasonal topics, so the problem is the opening, not the subject: both open on an *inside-the-body* idea (a heart racing, an immune reaction) that is abstract in the first second. The three lowest-skip videos (sneeze 33.5%, black-ice 35.5%, yawn 36.8%) all open on something you can see from the outside: a face about to sneeze, a car on ice, someone yawning.
- **Participation works for comments:** "You'll probably yawn before this ends" got the first TikTok comments (2) and a share. It makes the viewer do something during the video.
- **The YES/NO caption CTA failed:** 7 videos, effectively 0 comments from it. Drop it.
- **The "send this to…" line produced the first shares/saves only where the payoff was practical** (black-ice). It did nothing on flu/chocolate.
- **YouTube = a flat ~1K floor per Short.** Every Short lands at 0.97–1.26K: that's YouTube's test audience; none has broken out yet, and channel daily views drifted down from 1.5K to ~1K. Breaking out needs better retention, not more uploads.
- **TikTok recovered:** every video since Dec 2 got 330–700 views (sneeze 704 best). Muscle-soreness got the most TikTok likes (9).
- **Facebook:** people swipe past (2–6s) except on the body myth-busts — muscle-soreness 18s, sneeze 11s. One data point each.
- **Length:** all were 31–35s except muscle (43.5s). The best video was the shortest. Keep 28–33s.

## 3. Rules for next week (daily task: apply these; they replace last week's where they conflict)

**Publishing hygiene (most important)**
1. One video per day, every day. Check Metricool for an existing post for today/that slug before scheduling; never post the same slug twice. If yesterday failed, post the next topic today — no catch-up doubles.
2. Cat purr (topic 37) first: its narration already exists in voice/2026-12-11-cat-purr — render from it; if the render/publish step fails again, log the error in the repo instead of silently stopping.

**First 3 seconds**
3. Frame 1 = an everyday scene seen from the OUTSIDE, in motion, that the viewer recognises from their own life (a car on ice, a cat on a lap, a hand on a frozen windshield). No organs, cells, hearts or X-ray views in the first 3 seconds — cut inside only after the hook has landed.
4. Spoken hook at 0.0s, ≤8 words, same words on screen. Prefer, in order: "Never do X when Y" (danger) → "You're about to / you'll…" participation hooks (body) → "Your [pet] isn't… / can't…" (pets). Myth-bust ("X isn't Y") only when frame 1 still shows the familiar outside scene.

**Length & pacing**
5. 28–33 seconds (black-ice was 31s). ~85–100 words. First payoff by second 8.
6. A visual change every 1.5–2s.

**Ending, captions, CTA**
7. End on one practical "do this instead" line, on screen, then "Send this to someone who …" — only when there is a real practical takeaway.
8. Replace "Did you know this? YES or NO 👇" with a specific choice from the viewer's own life, answerable in one word: "Be honest: do you pump the brakes or steer? 👇", "Does your cat purr when you pick it up? 👇". First line of the caption = the hook; second line = that question.
9. Keep burned-in captions out of the bottom 20% and right edge; keep YouTube titles search-phrase-first (they worked: "Black Ice: Never Slam The Brakes #shorts").

**Pillars**
10. Mix this week: 3 danger (winter), 2 pets (Christmas hazards / cat), 2 body (participation or winter). Lean on the cold snap forecast for the US around Dec 17–20 — put the cold/winter danger topics on those days.

## 4. Relevance research (what US/UK people are curious about now)

- **Cold snap:** a polar-vortex lobe is forecast to push freezing air to northern Texas and the Southeast around Dec 17–20, with sub-zero °F possible in the Northern Plains/Upper Midwest (Severe Weather Europe, 7 Dec 2026). → frostbite/fingers, frozen windshield, space heaters.
- **Flu:** UK flu "increased and circulating at moderate levels" — lab positivity 23.8% (from 17.9%), hospital admissions 12.62/100k (from 8.99), highest positivity in children 5–11; RSV rising (UKHSA week-49 report, updated 10 Dec 2026). Flu itself is now covered; the topic did poorly on hook, so no second flu video this week.
- **Christmas pet hazards (evergreen vet warnings):** chocolate, raisins/sultanas (mince pies, Christmas pudding), grapes, xylitol, lilies, antifreeze, tinsel (BVA list). Chocolate is done → raisins/mince pies and lilies next.
- **Evergreen "why" questions** that are participatory: why you can't tickle yourself, why static shocks are worse in winter.
- Peekside comments: only 2 (TikTok, yawn); text not readable via our tools.

## 5. Topic plan (next 7, in order)

| # | Topic | Pillar | Hook (spoken, frame 1) |
|---|---|---|---|
| 1 | Why cats purr (it's not just happiness) — voice already recorded (2026-12-11) | pets | "Your cat isn't always purring because it's happy." (frame 1: cat on a lap) |
| 2 | Why the cold attacks your fingers first | body/danger | "In freezing cold, your body gives up your fingers on purpose." (frame 1: red hands at a bus stop) |
| 3 | Why you should never pour hot water on a frozen windshield | danger | "Never pour hot water on a frozen windshield." (frame 1: kettle over an iced car) |
| 4 | Why a mince pie can be worse for a dog than chocolate | pets | "This Christmas treat can hurt a dog more than chocolate." (frame 1: dog eyeing a mince pie) |
| 5 | Why winter static shocks are so strong | body | "That door-handle zap is thousands of volts." (frame 1: finger reaching for a handle) |
| 6 | Why you should never plug a space heater into a power strip | danger | "Never plug a space heater into a power strip." |
| 7 | Why one lily in a vase can kill a cat | pets | "One lily in a vase can kill a cat." (frame 1: cat sniffing a bouquet) |

Next in line: why you can't tickle yourself (body, participation), why snow makes the world go quiet (world), brain freeze (body).
Pushed to summer: hot-car, mosquito, lake jump.
Dropped: microwave "heats from the inside" (the premise is a myth — microwaves heat the outer layer first), fish breathing (low curiosity, no takeaway), tremor spoon (niche, product-like, medical).

## 6. Next review should check
- Did the daily task post every day, with no duplicates?
- Did outside-scene first frames keep IG skip below 40% on every video?
- Did the specific-choice question get more comments than YES/NO?
- Did any YouTube Short break the ~1K floor? (Ask the owner for YouTube Studio "stayed to watch" % if possible.)
- TikTok garage-car numbers once synced.

Sources: Metricool (brand 8475762); YouTube channel page @peeksideofficial; [UKHSA flu report week 49](https://www.gov.uk/government/statistics/national-flu-and-covid-19-surveillance-reports-2026-to-2027-season/national-flu-and-covid-19-surveillance-report-3-december-2026-week-49); [Severe Weather Europe, 7 Dec 2026](https://www.severe-weather.eu/global-weather/polar-vortex-lobe-north-america-december-cold-snow-forecast-united-states-canada-fa/); [BVA pet Christmas hazards](https://www.politicshome.com/members/article/bva-issues-warning-as-chocolate-tops-vets-naughty-list-of-top-pet-christmas-hazards).
