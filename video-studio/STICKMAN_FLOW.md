# Stickman animation flow — learned from Matan's reference (27 Dec 2026)

Source: "How to Create Stickman Animation with AI 100% FREE NO CODE" (YouTube `6fbO6X0K-Ug`,
21:29). Matan sent it on 27 Dec 2026 as the reference for Rafena's new animated educational
Shorts, coming out of the information hub. This file records the flow as the tutorial teaches it,
then how we run the same flow on our own tools.

## 1. The source flow, step by step

1. **A master prompt drives a chatbot.** The author pastes a "Stickman Story Engine" prompt into
   ChatGPT. The engine then interviews him: niche → sub-niche → story idea → aspect ratio →
   duration. He picks finance → everyday spending → "the other half of buy one get one free" →
   9:16 → 30 seconds.
2. **The engine outputs the whole production package in one go**: a voice-over script, plus one
   animation prompt per 10-second clip. A 30-second video is three prompts. Each prompt states what
   the stickman does, how the camera moves, and how the scene progresses.
3. **Each prompt is generated separately as video.** He pastes prompt 1 into Google Flow (video
   mode, 9:16, 10 s, 720p), generates, repeats for prompts 2 and 3.
4. **Character consistency is held by the end frame.** Before generating clip 2 he saves the last
   frame of clip 1 and uploads it as a reference, so the hoodie, face and proportions carry over.
   He calls this optional — the master prompt already carries consistency instructions — but more
   reliable with it.
5. **Narration** comes from the script already written in step 2, read by ElevenLabs.
6. **Assembly in CapCut**: three clips in generation order, voice-over underneath, timing nudged by
   adjusting clip speed where the narration runs short or long, auto-captions styled and moved
   down, export.
7. **Thumbnail from the same conversation**: he types "give me a thumbnail prompt", pastes the
   result into Google Flow in *image* mode at 9:16. Title, description and hashtags can come from
   the same conversation.

## 2. The look

Frames checked at 01:52, 02:05, 09:05, 10:56, 12:10, 17:56, 21:10.

- A **minimal black stickman** — round white head, dot eyes, stick limbs — inside a **richly
  illustrated environment**. The contrast between the crude character and the detailed world is the
  whole visual idea.
- Warm, **paper-grain texture** over everything; muted palette; a soft **vignette** at the edges.
- Scenes are ordinary and domestic: a desk with a calendar and an envelope, a lunchbox of rice, a
  supermarket aisle with stocked shelves.
- One small costume marker makes the character recognisable across clips (in the demo, a tan
  beanie).
- Captions sit low in frame, small enough not to crowd the animation.
- Occasional words live **inside** the scene as objects rather than as overlay.

The format's real advantage: the protagonist is a stickman, so character consistency — the thing
that breaks photoreal AI video — is close to free.

## 3. How we run the same flow

| Tutorial step | Their tool | Ours |
|---|---|---|
| Story engine | ChatGPT + pasted master prompt | We are the engine — the interview collapses into one planning step |
| Animation clips | Google Flow / Omni Flash 1.1 | `generate_video`, model `seedance_2_6`, 9:16, 10 s, 720p |
| Character consistency | upload previous end frame | same: extract the last frame, pass it as `start_image` in `omni_reference` mode |
| Narration | ElevenLabs | `generate_audio` |
| Assembly + captions | CapCut auto-captions | `vstudio.py` |
| Thumbnail | Google Flow image mode | `generate_image`, or the cover frame `vstudio.py` already exports |

**Do not use CapCut auto-captions for Hebrew.** `vstudio.py` renders Hebrew right-to-left correctly
including the bidi handling for a highlighted brand word inside a Hebrew line (fixed and verified
21 Dec 2026). Auto-captions would mangle it.

### Cost — checked 27 Dec 2026
`seedance_2_6` at 720p, 9:16, 10 s quotes **70 credits** metered, but **0 credits** with
`use_unlim: true`. The free-trial unlimited allowance covers `seedance_2_6` and
`seedance_2_6_flash` at 720p and 1080p up to 30 s, and runs until **20 December 2027**. Always pass
`use_unlim: true` for these clips. Re-check before any large batch — an allowance can change, and a
metered run of this series would cost about 210 credits a video.

`animation_studio_video` is also on the unlimited list (480p, up to 45 s) and is worth testing
against seedance for this style.

## 4. What changes for Rafena

- **Hebrew, right to left**, gender-neutral plural address.
- **The YouTube text rule overrides everything**: no CBD, סיבידי, שמן CBD, המפ or קנאביס in the
  title, description, tags or playlist name. See `social-studio/YOUTUBE.md`. The animation itself
  may show product; the words around it never name it.
- **Source material is the information hub**, not invented stories. One article, one 30-second
  Short, three beats.
- **The claims rules still bind**: no medical or therapeutic promises, no dosing, approved facts
  only, disclaimer where health is touched.
- **Brand world instead of the tutorial's palette**: ivory ground, lime, lavender and coral
  accents, ink line work — the Rafena 3.0 colours, applied to the illustrated environment while the
  stickman stays ink-black on white.
- Length stays **15–40 seconds** (Matan, 14 Dec 2026). 30 s = three 10 s clips fits exactly.

## 5. Open, to settle with Matan

- Does the stickman become a recurring Rafena character with a fixed costume marker, or stay
  anonymous and change per story?
- Narration voice, or captions only? The existing edu series is captions-only; the tutorial's
  format leans on narration.
- Whether the product ever appears in frame, given it may not be named in the text.
