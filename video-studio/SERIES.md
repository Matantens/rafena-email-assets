# Rafena animated show — CURRENT BRIEF (Matan, 28 Dec 2026, third round)
This file overrides WORLD.md, the narrator section of CHARACTERS.md and STICKMAN_FLOW.md
wherever they conflict. Format model: FORMAT_REFERENCE.md (two hosts telling stories).

## Decisions
1. The first idea (30 s Shorts, two a day) is replaced. Each video is **2–5 minutes**, because
   a message has to get across.
2. Output: **2 videos a week.**
3. **Two Hebrew voices, one per host. No subtitles.** Audio can be produced with NotebookLM
   (Hebrew two-host conversation generated from the source article).
4. Two main characters sharing stories in a funny, interactive way; educational on CBD,
   sourced from information-hub articles. Not customer questions.
5. **Two pilots first**, to decide the setting: pilot A in a new strange planet with the
   carried object, pilot B in an ordinary world.

6. **The two hosts are a man and a woman**, so the show speaks to the whole audience.
   Sheet (awaiting approval): `social/characters/rafena-hosts.png` — he: tall, lavender,
   the anxious exaggerator; she: lime, hair in a bun, the calm dry one who corrects him.
   NotebookLM / Gemini Notebook is signed in on Matan's Chrome (Pro) — checked 28 Dec.

## Dropped
The separate narrator character (concepts 1–8), the silent pair, English voice, Hebrew
subtitles, the 30-second length.

## Production line (audio first, like the reference)
1. Pick the information-hub article. Write the episode brief: 3–5 stories, the fact each one
   carries, the running joke, the closing callback.
2. Audio: NotebookLM audio overview in Hebrew from the article + the brief. Transcribe it
   (faster-whisper) and check every claim against the article and the content rules
   (no medical claims, no dosing, CBD wording). Regenerate or cut anything that fails.
3. Cut the audio to 2–5 minutes. Mark who speaks when.
4. Storyboard: desk shots for reactions, cutaway drawings for the stories, a new picture
   every 2–4 seconds.
5. Draw the pictures (ChatGPT, character sheet as reference), assemble in vstudio.py with
   mouth-flap and pose changes timed to the speaker.
6. YouTube text follows social-studio/YOUTUBE.md (the banned words never appear in title,
   description, tags, hashtags, playlist). 16:9 long-form, not a Short.

## Open
- Spoken Hebrew audio will say CBD. YouTube text will not. (Assumed OK; confirm with Matan.)
- The earlier plan of two YouTube posts a day for three months has no supply now; the show
  gives two a week. Ask Matan whether the daily slots stay (reused clips) or go.
