# Rafena ad studio — technology stack evaluation (14 Dec 2026)

Owner's proposal: Claude + Higgsfield Cinema Studio + fal.ai + Seedance/Kling/Veo/Runway + Higgsfield Soul + Nano Banana + ElevenLabs + DaVinci Resolve + FFmpeg + n8n + Supabase.

## Measured / verified facts (14 Dec 2026)

**1. Higgsfield (already connected through its connector, no API keys) currently exposes:**
- **Video:** Seedance 2.5 / 2.5 Flash / 2.0, Kling 4.0 / 3.0 / 3.0 Omni (frames, references, edit, motion control), Google Veo 3.1 and Veo 3.1 Lite, Wan 3.0 / 2.7, MiniMax H3, Grok Video, FLUX 3 Video and Video Edit, Cinema Studio Video 3.0 / 4.0, Genjutsu (motion transfer, object replacement), Sync Lipsync 3, dubbing, reframe, Topaz and other upscalers, background removal.
- **Image:** GPT Image 2.6, Nano Banana 2 / Pro / 3, Soul 2.0 / Soul Cinema / Soul Cast / Soul Location, Seedream 5.x, FLUX 3, Kling Image, Ideogram, Recraft.
- **Audio:** ElevenLabs v4 / v4 Turbo voices, ElevenLabs Music v2.5, Seed Audio, MiniMax and other text-to-speech engines, audio dubbing.
- **Hebrew voices:** Hebrew is supported by ElevenLabs v3 and v4 (ElevenLabs docs). Our Talia voice runs on v4 through Higgsfield.

**2. Higgsfield credit quotes for one shot** (this account; `estimate_video_cost`, vertical 9:16):

| Model | Credits | Credits per second |
|---|---|---|
| Seedance 2.5, 720p | 35 per 5 s | 7 |
| Seedance 2.5 Flash | 25 per 5 s | 5 |
| Seedance 480p draft | 15 per 5 s | 3 |
| Veo 3.1 | 32 per 8 s | 4 |
| Kling 4.0 | 18.75 per 5 s | 3.75 |
| Kling 3.0 | 10 per 5 s | 2 |
| MiniMax H3 | 10 per 5 s | 2 |
| Veo 3.1 Lite | 12 per 8 s | 1.5 |
| Wan 3.0 | 7.5 per 5 s | 1.5 |

**3. Credit prices** ([pctechmag, Dec 2026](https://pctechmag.com/2026/12/higgsfield-ai-pricing-in-2026-what-a-video-clip-really-costs/)):

| Plan | Price | Credits | Price per credit |
|---|---|---|---|
| Plus | $59/month | 1,200 | ≈ $0.049 |
| Ultra | $129/month | 3,000 | ≈ $0.043 |

So on Plus, 1 s of footage costs ≈ $0.07 (Wan or Veo Lite) to ≈ $0.34 (Seedance 2.5, 720p).

**4. fal.ai official per-second API rates** ([invideo, Aug 2026](https://invideo.io/blog/ai-video-model-pricing)):

| Model | Price per second |
|---|---|
| Veo 3.1 | $0.40 |
| Veo 3.1 Fast | $0.10–0.12 |
| Veo 3.1 Lite | $0.05–0.08 |
| Kling 3.0 Turbo | ≈ $0.11 |

Seedance is billed per token. **Veo 3.1 through Higgsfield (≈ $0.20/s) is cheaper than the official Veo API ($0.40/s).**

**5. n8n Cloud** ([dupple](https://dupple.com/learn/n8n-pricing)):
- Starter: $20/month (2,500 runs).
- Pro: $50/month.
- Self-hosting: free software plus about $12/month for a server.

**6. Supabase** ([supabase.com/pricing](https://supabase.com/pricing)):
- Free: 1 GB storage; paused after a week of inactivity.
- Pro: $25/month, 100 GB storage.

**7. DaVinci Resolve scripting** ([Resolve API readme](https://resolvedevdoc.readthedocs.io/en/latest/readme_resolveapi.html)): Resolve must be running on a machine with the app installed. A no-interface mode exists, but it means a desktop or GPU workstation, not our cloud workspace. External scripting is gated by Resolve's own settings.

Not verified yet: current Runway API pricing, direct ElevenLabs plan prices, and each model's commercial-use terms. Check these before any adoption decision.

## Recommendation per platform

| Platform | Verdict | Why |
|---|---|---|
| **Claude** | **Adopt** (already in use) | Creative lead, orchestrator, QC and learning. Runs as scheduled tasks with connectors, without extra infrastructure. |
| **Higgsfield** (Cinema Studio, Soul, all hosted models) | **Adopt as the primary production hub** | It already hosts nearly every proposed model (Seedance, Kling, Veo, Wan, MiniMax, Nano Banana, Soul, Seedream, ElevenLabs, lip-sync, video edit, upscaling) behind one connector with no API keys. Its prices are equal to or lower than direct APIs (Veo is half price). Cinema Studio 4.0 and Soul are reachable from the connector. Still test which Cinema Studio camera and lens controls the API exposes compared with the website. |
| **fal.ai** | **Backup only** | It would duplicate Higgsfield's model catalogue, add API keys and a second billing account, and its listed prices are not lower. Use it only when a needed model or feature is missing on Higgsfield. |
| **Seedance** | **Adopt** (via Higgsfield) | Proven on our shots: references, first and last frames, physical action. The premium tier at 7 credits/s. Use the 480p draft (3 credits/s) for previews. |
| **Kling 4.0 / 3.0** | **Test before adopting** | 2–3.75 credits/s. Candidate for performances, first-to-last-frame shots and supporting shots. Run a controlled test against Seedance on one of our own shots. |
| **Google Veo 3.1 / Lite** | **Test before adopting** | 4 or 1.5 credits/s, with native audio. Candidate for environments, realism and possibly Hebrew speech. Test that. |
| **Wan 3.0, MiniMax H3** | **Test** as low-cost supporting-shot models | 1.5–2 credits/s. |
| **Runway** | **Test only if a repair need appears** | Higgsfield already offers Kling video edit, FLUX video edit, Genjutsu replacement, reframe and upscalers. A Runway subscription isn't justified until those fail at a repair. |
| **Higgsfield Soul / Soul Cast / Soul Location** | **Adopt for character and location locking** (test first) | Directly serves Matan's character-consistency requirement. Build each recurring character once and reuse it by id. |
| **Nano Banana / Seedream / GPT Image** | **Adopt** (via Higgsfield; ChatGPT for exploration) | Character sheets (Seedream), edits that keep a supplied image unchanged, storyboards and animatic frames. |
| **ElevenLabs** | **Adopt via Higgsfield; test a direct account later** | v4 speaks Hebrew and Talia is approved. Go direct only if we need things Higgsfield doesn't expose (voice design, pronunciation dictionaries, custom voice cloning). |
| **Hebrew lip-sync** (missing from the proposal) | **Test** Sync Lipsync 3 (Higgsfield) and Veo native audio | The highest technical risk for dialogue ads. Until one test passes, write narration- and reaction-driven ads. |
| **FFmpeg** (our `vstudio.py`) | **Adopt** (already in use) | Animatics, assembly, Hebrew captions (libass + fribidi), mixing, compositing (the real-packshot pipeline), exports and technical checks. |
| **DaVinci Resolve** | **Don't use for automation now; optional for human finishing** | Automation needs Resolve running on a workstation. Our compositing, grading and mixing already run in FFmpeg and Python. If a flagship ad needs a human colourist or editor, Resolve (free version) is the right tool for that person. |
| **n8n** | **Don't adopt now** | Scheduled Claude tasks plus connectors already run the workflows, and Make (already paid) covers webhooks and publishing. A third automation layer would add keys and maintenance without new capability. Revisit if we need event-driven pipelines Make can't do. |
| **Supabase** | **Not yet; revisit at Phase C** | Studio memory now lives in the Git repo (versioned assets, JSON/JSONL logs, character bibles) plus the Rafena Control database. That's enough for the first ~10 ads. When we need cross-ad SQL queries (model performance by shot type), Supabase Pro ($25/month) is the right next step. |

## Architecture (now)
- **Brain:** Claude scheduled tasks (the daily ad studio, hourly fixes, the publisher) plus live sessions with Matan.
- **Memory:** GitHub repo `rafena-email-assets`.
  - `social-studio/`: playbook, owner directives, reference library, products
  - `video-studio/knowledge/`: failures, render log, characters
  - `video/<id>/`: every ad's brief, concepts, script, animatic, plan, render log, recipe, QC and learning
- **Live state:** the Rafena Control database (`posts`, `videoPipeline`, `videoResearch`).
- **Production:** Higgsfield connector for images, video, voice, music, lip-sync and upscaling. ChatGPT in Matan's Chrome for idea and image exploration.
- **Transfers:** GitHub raw URL into `media_import_url`; results come back through the Chrome popup-and-tar route into the Downloads folder, then staging.
- **Post:** FFmpeg + Python (`vstudio.py`, compositing), faster-whisper for transcripts.
- **Approval and publishing:** Rafena Control gates, then the publisher task (Buffer for Instagram and TikTok, Make for Facebook).
- **Analytics:** Buffer post metrics and the Make metrics scenario, written back to `posts`.
- **IDs:**
  - ad: `<date>-<slug>`
  - shot: `<ad>-s<n>`
  - attempt: `<shot>-a<n>`
  - asset: `char-<name>-v<n>`, `loc-<name>-v<n>`, `prod-<id>`

## Rendering decision engine (applied at Stage 4/6)
For every shot:
1. **Classify** it.
   - **A, hero:** the hook, the reveal, the payoff, any product shot.
   - **B, story:** carries meaning and needs motion.
   - **C, support:** atmosphere, transitions, inserts.
2. **Can it be done without generation?** Check in this order: reuse an approved asset or shot, a still with camera motion, compositing, an edit or ellipsis, a reaction instead of the event, sound instead of picture, motion transfer.
3. **If generation is needed:**
   - Pick the cheapest model that has passed (or is likely to pass) this shot type's acceptance criteria. Use `knowledge/model_performance.json`; until it has data, use the test plan.
   - **Tier A:** Seedance 2.5 or Veo 3.1 (or Kling 4.0 once validated).
   - **Tier B:** Kling 3.0/4.0, Veo Lite or Seedance Flash.
   - **Tier C:** Wan 3.0, MiniMax H3 or Veo Lite.
4. **Preview cheaply** when the shot is uncertain: a Seedance 480p draft (3 credits/s), finalised only if accepted.
5. Quote, check the budget, render, inspect, then accept, repair, reject or escalate (retry protocol), and log.
6. **Economic metric:** cost per accepted second, not cost per generation.

## Cost model (Higgsfield Plus, $0.049 per credit)
A standard 30 s ad:

| Item | Credits |
|---|---|
| Animatic (≈10 stills + temp voice) | ≈ 20–25 |
| Footage (≈10 s tier A, ≈20 s tier B/C), before retries | ≈ 70–110 |
| Footage with a 1.5× retry factor | ≈ 105–165 |
| Voice, music, SFX | ≈ 10 |
| **Total** | **≈ 135–200 credits ≈ $7–10** |

- A **simple ad** (narration + stills with camera motion + 2–3 clips) comes to ≈ 60–90 credits ≈ $3–5.
- Matan's **$20–30 target** (≈ 400–600 credits) is already reachable *if* acceptance rates hold. The real constraint is the monthly credit pool: Plus gives 1,200 credits a month, ≈ 5–8 standard ads.
- **For reference:** wolves v1 cost 145.5 credits (≈ $7.10) and v2 154 credits (≈ $7.50).
- **Fixed monthly tools:** Higgsfield Plus $59, plus the existing Claude and ChatGPT subscriptions. **No new subscriptions recommended now.**

## Human tasks that remain
- Gate A and Gate B decisions and the final approval (Matan).
- Taste feedback.
- Allowing network domains and connectors.
- Any human colourist or editor for flagship ads (optional).
- The Instagram/Meta ad-account policy for paid CBD ads.

## Phased plan
- **A, pilot (now):** the first flagship ad through the v4 flow on Higgsfield only. Model tests run inside it (one shot type each: Kling 4 vs Seedance, Veo Lite vs Wan, a Sync Lipsync Hebrew test). Set the baselines: cost per accepted second, first-attempt acceptance, quality score.
- **B, core logging (in the repo):** `model_performance.json`, `costs.jsonl`, and the `videoPipeline` status in the app.
- **C, model selection:** the rules above become data-driven after about 10 ads. Consider Supabase if querying the repo becomes painful.
- **D, automated post and QC:** a compositing helper library, automated technical checks (duration, safe zone, loudness, transcript diff).
- **E, performance:** metrics at 24 h, 72 h, 7 d and 30 d into `posts`, plus a learning report per ad.
- **F, optimisation:** more autonomy only with Matan's approval.
