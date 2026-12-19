# Peekside weekly review — 2026-12-19 (week 3)

Window: videos published 2026-12-11 → 2026-12-18 (Metricool brand 8475762), with 2026-11-21 → 2026-12-19 (28 days) for context.
**Small sample (7 videos, and only Facebook has per-video numbers this week). Every pattern below is tentative.**

## 0. Problems found (fix first)

1. **Instagram and TikTok are no longer connected to Metricool.** The brand now lists only Facebook and YouTube. Instagram reels, Instagram account evolution and TikTok videos all return zero rows for the last 28 days (last week they returned data). We cannot see views, skip rate, watch time or shares on our two best-measured networks. **Owner action: reconnect Instagram and TikTok to the Peekside brand in Metricool.** (Nothing the review or daily task can do from here.)
2. **YouTube per-video numbers are still empty** in Metricool (only 3 old Shorts listed, with no views). The public channel page and RSS feed could not be read by our web tools this week. Only channel-level daily views and subscribers are available.
3. **No video on Dec 17.** Dec 15 (static-shock) and Dec 18 (lily-cat) both failed the SocialBee step first (TikTok "schedule is in the past"); static-shock went out manually, lily-cat went out at 01:00 Cairo on Dec 19 instead of 20:00. The lead-time rule in posts/RULES.md (≥3 h between commit and postTime; after 17:00 Cairo → next evening 20:00) must be followed every day.
4. log.csv no longer gets a platform post id (Zapier/SocialBee ids only), so per-video matching depends on caption text. Keep the hook as the first caption line so videos can be matched.
5. Facebook delivered **static-shock to 1 viewer** (same thing happened to dog-chocolate on Dec 6). That is a distribution failure, not a verdict on the topic: don't judge static-shock on it.

## 1. The week in numbers

Facebook reels (views as of Dec 19; Facebook reports reach = 0 and average watch time = 0 for every reel, i.e. not provided):

| Date | Video (hook) | Pillar · hook type · length | FB views | FB likes | FB comments |
|---|---|---|---|---|---|
| Dec 11 | cat-purr — "Your cat isn't always purring because it's happy." | pets · claim · 31.5s | 252 | 4 | 0 |
| Dec 12 | cold-fingers — "In the cold, your body sacrifices your fingers." | body · claim · 38.3s | 192 | 7 | 0 |
| **Dec 13** | **windshield-hot-water — "Never pour hot water on a frozen windshield."** | danger · "never" · 30.0s | **382** | 3 | **2** |
| Dec 13 | weekly compilation (13 videos, 8 min) | mixed | 225 | **11** | 1 |
| Dec 14 | dog-mince-pie — "Never let your dog near a mince pie." | pets · "never" · 29.7s | 144 | 3 | 0 |
| Dec 15 | static-shock — "That door-handle zap is thousands of volts." | body · claim · 31.6s | **1** (not distributed) | 0 | 0 |
| Dec 16 | heater-power-strip — "Never plug a space heater into a power strip." | danger · "never" · 35.0s | 221 (3 days) | 4 | 0 |
| Dec 18 | lily-cat — "One lily in a vase can kill a cat." | pets · claim · 40.5s | 30 (<1 day) | 1 | 0 |

Context: Facebook median for the 16 earlier reels ≈ 210 views. Only windshield (1.8×) clearly beat it; nothing reached the 3× "winner" bar.

YouTube channel (Metricool, all videos): daily views Dec 11: 1,337 · Dec 12: 1,157 · Dec 13: 1,051 · Dec 14: 907 · Dec 15: 642 · Dec 16: 883 (Dec 17–18 not synced). ≈ 6,000 views in 6 days, still drifting down from 1,500/day in early December. Subscribers 8 → 12 (+4 this week).
Instagram, TikTok: not available (disconnected from Metricool). Watch time / retention / skip rate: not available on any network this week. Shares and saves: not available.

## 2. What held attention, what flopped (tentative)

- **Best: windshield-hot-water** — most Facebook views of the week and the only comments (2). Same recipe as last week's winner black-ice: a "Never do X" command about a car in winter, frame 1 is an everyday outside scene (kettle over an iced windshield), a practical "do this instead", 30 seconds, posted during a real cold snap. Two weeks running, the winter-car "never" video is the best one.
- **Heater-power-strip** (danger · never) is on track for an average-to-good result (221 in 3 days).
- **Weakest: dog-mince-pie** (144, lowest normal delivery). Christmas pet-food hazards have now underperformed twice (chocolate, mince pie). Likely reason: the danger is invisible (nothing happens on screen in the first seconds; the harm comes hours later inside the dog), and the caption asked three questions at once. Pets content itself is not the problem — cat-purr (252) and dog-vision (205) did fine when frame 1 showed the animal doing something familiar.
- **Static-shock** can't be judged (Facebook showed it to 1 person).
- **The compilation** got the most likes of any post (11) — long-form catch-up works as a like-magnet on Facebook, not as a reach driver.
- **Length:** the two best (windshield 30s, black-ice 31s) are the shortest. lily-cat ran 40.5s and cold-fingers 38.3s — both above the 28–33s band. Keep 28–33s.
- **Experiment (30-day test):** 1 upload each in arm A (static-shock), B (heater-power-strip), C (lily-cat). Far below the 6-per-arm minimum; no result yet.

## 3. Rules for next week (daily task: apply these; they replace last week's where they conflict)

**Publishing hygiene**
1. One video every day, posted at 20:00 Cairo, following posts/RULES.md lead-time rule. If a day is missed, post the next topic the next day — no doubles.
2. Caption line 1 = the spoken hook, word for word (needed to match videos in analytics now that post ids are missing).

**First 3 seconds**
3. Frame 1 = an everyday scene seen from the outside, with motion, that the viewer recognises (hands on a steering wheel in a snowstorm, a cat batting tinsel, a family dozing on a sofa). For pet hazards, show the animal *about to* do the risky thing — never open on the food or an organ.
4. Spoken hook at 0.0s, ≤8 words, same words on screen. Danger: "Never X when Y". Body: a myth the viewer believes ("Wet hair won't give you a cold"). Pets: "Never let your cat/dog …" + the animal on screen.

**Length & pacing**
5. 28–33 seconds, ~85–100 words, hard cap 34s. First payoff by second 8. A visual change every 1.5–2s.

**Ending & caption**
6. End on one practical "do this instead" line on screen.
7. Caption: hook, one sentence of payoff, then ONE either/or question from the viewer's life ("Scraper or defrost? 👇"). Never two questions or a YES/NO.

**Pillars this week (Christmas week + pre-Christmas storms in the US and UK)**
8. 3 danger (winter/holiday home), 2 body (winter/Christmas myths), 1 pets, 1 hidden world. Winter-car and home-safety "never" videos are our only repeat performer — keep at least 3 a week.

## 4. Relevance research (US/UK, now)

- **Storms before Christmas:** forecasts point to a low crossing the US just before the holidays (a "potential winter storm event"), with a strong cold anomaly in the central US, and another low dropping into Europe in the same days, with snow potential over the UK for Dec 18–24 (Severe Weather Europe, updated 17 Dec 2026). → snow/car safety, cold body questions.
- **Christmas pet hazards (vets' lists):** tinsel and ribbons (intestinal blockage, worst for cats), lilies, mistletoe, holly, electrical cords, candles, snow globes (antifreeze chemical), ice melt / road salt, fatty leftovers and bones (ASPCA 2025 list; Parade/AOL 2025). Lily is done; tinsel and road salt are next.
- **Most-searched health myths (UK, Google+TikTok, LloydsPharmacy):** washing hair daily causes baldness, "starve a fever, feed a cold", the flu shot gives you flu, eating at night makes you gain more weight, sweating = burning fat, 8 glasses of water, muscle turns into fat. → winter myth video: wet hair / cold.
- **Peekside comments:** none readable (Instagram/TikTok disconnected; Facebook shows only counts: windshield 2, compilation 1).

## 5. Topic plan (next 7, in order)

| # | Topic | Pillar | Hook (spoken, frame 1) |
|---|---|---|---|
| 1 | Why you should never sit in a running car with snow over the tailpipe | danger | "Never sit in a running car buried in snow." (frame 1: car half-buried in a snowdrift, engine running) |
| 2 | Does going out with wet hair give you a cold? | body | "Wet hair in the cold won't give you a cold." (frame 1: someone stepping into snow with dripping hair) |
| 3 | How fast a dry Christmas tree catches fire | danger | "A dry Christmas tree can burn in under a minute." (frame 1: living room, tree, lights) — payoff: water it daily |
| 4 | Never let your cat play with tinsel | pets | "Never let your cat play with tinsel." (frame 1: cat batting tinsel on the tree) |
| 5 | Why you feel so sleepy after Christmas dinner (it's not the turkey) | body | "That after-dinner nap isn't the turkey's fault." (frame 1: family dozing on the sofa) |
| 6 | Why every snowflake has six arms | world | "Every snowflake you've ever seen has six arms." (frame 1: snow landing on a dark glove) |
| 7 | Why you should wipe your dog's paws after a winter walk | pets/danger | "Never let your dog lick its paws after a winter walk." (frame 1: dog licking a paw by the door) |

Next in line: why you can't tickle yourself (body, participation), why snow makes the world go quiet (world), brain freeze (body), why your teeth chatter in the cold (body), never drop a frozen turkey into hot oil (danger).
Dropped: "what happens inside your mouth when you get a cavity" and "what a blood donation does inside your body" — both can only open inside the body (our weakest opening) and lean towards medical advice.

## 6. Next review should check
- Are Instagram and TikTok reconnected in Metricool? (Without them the review can only judge Facebook.)
- Did the daily task post every day at 20:00 Cairo, no misses?
- Does the snow-tailpipe / tree-fire "never" pair repeat windshield's Facebook result (≥ 1.5× median ≈ 315 views)?
- Does a pet video that opens on the animal acting (tinsel) beat mince-pie's 144?
- YouTube daily views: does the downward drift stop?

Sources: Metricool (brand 8475762); [Severe Weather Europe — Christmas 2026 forecast](https://www.severe-weather.eu/global-weather/white-christmas-2026-forecast-snow-odds-winter-storm-before-holidays-united-states-canada-europe-fa/); [ASPCA holiday pet hazards](https://www.aspca.org/news/dont-let-these-10-holiday-pet-hazards-ruin-your-holiday-spirit); [Parade/AOL — #1 holiday pet hazard](https://www.aol.com/articles/1-holiday-hazard-pet-parents-021000915.html); [LloydsPharmacy — most-searched UK health myths](https://onlinedoctor.lloydspharmacy.com/uk/lifestyle-advice/top-10-most-searched-health-myths-in-the-uk).
