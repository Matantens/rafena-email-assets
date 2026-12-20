# AI UGC workflow — Maxximalist, "How To Create Ultra-Realistic AI Videos (Full Workflow)" (studied 20 Dec 2026)
Source: https://www.youtube.com/watch?v=siSbmD15Imc (9:58, ~131K views). Full auto-caption transcript in `maxximalist-ugc-transcript.txt`; frames checked at 3:10, 5:38, 6:12. He uses MaxFusion (a reseller); everything below works on Higgsfield, which has Seedance 2.5 with video references and Nano Banana Pro.

## What gives AI UGC away (his checklist, 1:30)
- Skin too smooth, no texture variation; eyes fixed, "staring through the camera"; mouth follows words but the rest of the face doesn't react.
- Voice: flat pacing, no pauses or emphasis; a voice that doesn't belong to the room.
- Sound must fit the space: bathroom = echo; outside = cars and wind.
- Lighting: a normal kitchen lit like a beauty campaign feels staged.
- Hair that looks plastic; desaturated colour.
- Caveat (2:15): perfect realism isn't needed to sell; it matters when the format pretends to be a real TikToker.

## The workflow (3:00-9:30)
Inputs per video: (1) a prompt, (2) a reference image = the first frame, (3) a product image, (4) a reference video = a real TikTok whose style, emotion and movement we copy.
1. **Reference video:** a real UGC clip from TikTok (Pinterest is now full of AI clips — avoid). It carries performance, gesture and rhythm.
2. **First frame = ~80% of the result.** Spend half the time on it. Three ways:
   - a) Face swap in GPT onto a screenshot of a real TikToker — his weakest result (plastic eyes) — **and not allowed for us** (real person's likeness).
   - b) Screenshot the reference's first frame -> GPT "give me a detailed JSON prompt for this image" -> generate in **Nano Banana Pro**, not GPT Image 2: per him GPT Image 2 is trained on new-iPhone photos and looks over-polished, Nano Banana Pro looks like older phones (iPhone 8-11) = TikTok-real. The JSON includes a long avoid-list (overly symmetrical features, frozen eyes, glamour/studio lighting, cinematic rim light, orange-teal grade, heavy background blur, fisheye, overly crisp commercial look, extra limbs, malformed hands, floating jewellery, heavy film grain, perfectly staged bedroom).
   - c) Same JSON prompt into **Seedance 2.5** (references, 9:16, 4 s, 1080p) and screenshot a frame — "even more realistic". Trick: prefix "rapid still-motion photo slideshow of different people per your reference, hard cuts every fraction of a second" to get several candidate faces in 4 s, then pick one.
3. **Prompt template** (pasted into GPT with the 3 references; GPT writes the final prompt). Sections:
   1. format & visual references — length (15-20 s), "@Image1 is the exact first frame and visual reference for woman, outfit, setting, lighting, framing", "@Video1 for physical performance, voice and accent"
   2. body language & movements — posture, expressions, gestures, matched to the reference
   3. dialogue — exact words in brackets
   4. voice, emotions & reactions — pace, lively varied delivery, a spontaneous laugh, beats
   5. product interaction — how and from where the product enters (e.g. reaches past the camera and grabs it)
   6. timing & realism, camera, restrictions
4. **Generate:** Seedance 2.5, references mode, 9:16, 720p is enough. Review as moving video with sound.
5. **Models:** Seedance 2.5 = first choice for realism (not the cheapest). Wan 3.0 = cheaper, sometimes preferable, worth testing on the same settings. Image-only models (Flux) can't take a video reference, so the method fails there.

## Rafena adaptation (rules in VIDEO_STUDIO.md §1b and §5)
- Use the reference video for movement, framing and rhythm only; **always a new invented person**, never the TikToker's face, voice, room or exact performance; no face swaps.
- First frames for people: try Nano Banana Pro via Higgsfield (JSON-style prompt) against ChatGPT; record which looks more real in `render_log.jsonl`.
- Note the conflict with our still-image film finish: his avoid-list includes "heavy film grain". Keep grain light (label_overlay.py --grain 5 is light); for UGC video add no extra grain.
- Hebrew to-camera dialogue still needs a passing lip-sync test; until then English + Hebrew subtitles, or voice-over/reaction UGC.
- His example script shape is good for us: an honest, funny confession ("spent the last of my money on this… was that responsible? Absolutely not") rather than a claim. Rafena version: a recurring character, self-aware humour, product enters naturally from beside the camera.
