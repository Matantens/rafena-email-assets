# Rafena style book v1 (20 Dec 2026)
One sample per style in IMAGE_STYLES.md, for Matan to approve or reject per style.
- Scenes: ChatGPT (Matan's Chrome), one new chat per image, prompts in prompts.json and in the chats; downloaded to C:\Users\Admin\Downloads\rafena-style-*.png. S6 used ChatGPT's A/B "option 2".
- Product: real packshots only, composited by studio.py (specs1.json, specs2.json). S6: the basket's front wall was pasted back over the bottle (ellipse mask, cx 591, cy 805, rx 89, ry 33 at 1080x1350) so the bottle sits inside.
- Copy: headlines written by the team for the samples, not by ChatGPT (STUDIO.md asks for ChatGPT copy in daily posts).
- Lesson: ChatGPT keeps an unsent draft across tabs; when several tabs are open, clear the composer (selectAll + delete) and verify its text before sending, or prompts get merged (the first S5-S8 run came back as four lime still-lifes).
- Lesson: in word-behind, the bottle must never hide a letter (S4 first render read "רע" instead of "רגע").
- studio.html: call-out line gap 12 -> 26 px (lines touched the text).

Matan, 20 Dec 2026: kept all eight styles.

## v2 (20 Dec 2026, after Matan: "S8 looks very non natural", "all of them are for one product", "make them less look like AI work")
- One product per style: S1 edge, S2 cbd-30, S3 relief, S4 guard, S5 dream, S6 cbd-20, S7 seniorspirit, S8 clarity.
- ChatGPT drew each bottle into the scene from the attached real packshot (prompts_v2.json); find_bottle.py + label_overlay.py laid the real packshot over it with the scene's light and a film finish; studio.py added type only (specs_v2.json). Scenes in v2/, overlays in v2/comp/, finals in v2/final/.
- S6 box set by hand (526 716 590 941, clip 716-878): the auto match was off on such a small bottle. S7 clipped below the paws (600-1145).
- ChatGPT's page CSP blocked eval() in some tabs: inline the send code instead.
