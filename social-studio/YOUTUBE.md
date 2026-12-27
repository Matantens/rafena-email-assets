# Rafena on YouTube — the YouTube expert's playbook (Matan, 16 Dec 2026)

Every finished Rafena video also goes to YouTube. The YouTube Expert prepares the YouTube version of each video post before it goes to Matan's panel. Matan approves it in Rafena Control like any other post; the publisher uploads it through Buffer (YouTube channel connected in Buffer). Nothing is published without his approval.

## THE WORD "CBD" NEVER APPEARS IN YOUTUBE TEXT (Matan, 27 Dec 2026) — THIS OVERRIDES THE WORDING RULE BELOW

Any Rafena video may be uploaded to YouTube, **including videos that show CBD products on screen**. Matan lifted the 22 Dec "no YouTube for the edu series" rule on 27 Dec. What is restricted is not the footage, it is the text we write around it.

**Never write "CBD", "סיבידי", "שמן CBD", "המפ" or "קנאביס" in anything we type into YouTube**: the title, the description, the tags, the hashtags, or a playlist name. Not even in an educational explainer. This is the opposite of the rule for Facebook, Instagram and the site, where שמן CBD is the correct wording — on YouTube the same video is described without naming the substance at all.

Write around it, the way the TikTok posts already do. Name the need, the routine, the question or the feature instead of the product: "שמן לשגרת ערב" → "שגרת ערב"; "כמה מ״ג בטיפה" → "איך קוראים נכון תווית של תוסף"; "מצפן CBD" → "איזה מוצר מתאים לכם". The video itself can show the bottle; the words around it do not name what is in it.

If a title or description cannot be written without naming the substance, the video does not get a YouTube post — say so instead of bending the rule.

Everything else in this file still applies. Content rules in full: no medical or therapeutic promises, no disease claims, no dosing advice; never imply Ministry of Health approval; approved facts only; "המידע אינו ייעוץ רפואי." in the description when health is touched. YouTube removes content that makes unproven health claims, so these rules matter even more here.

## 0. Format
- Our 15–40 s vertical (9:16) videos are published as **Shorts** (`type: "short"`). A landscape or > 3 min video is a regular video (`type: "regularVideo"`).
- The first 1–2 seconds must already show the hook (the funny situation, a face, motion). No logo intro, no slow fade-in. Shorts viewers decide to stay or swipe in the first seconds.
- Burned-in Hebrew captions (vstudio.py) stay on — most Shorts are watched without sound at first. Keep captions and the logo inside the Shorts safe area (not in the bottom ~20% where the title and buttons sit, not on the right-hand button column).
- A Short that loops cleanly (last frame flows into the first) gets replays — plan the last shot for it when the story allows.

## 1. Title & Description
**Title** (`youtube.title`)
- Hebrew, 20–50 characters, 4–7 words. It is the line people read under the video, so it carries the joke or the curiosity, not the brand.
- One searchable phrase people actually type (from the day's SEO brief), written naturally — e.g. "שגרת ערב", "כלב לא נרדם", "לחץ בעבודה".
- No ALL-CAPS, no clickbait that the video doesn't deliver, no emoji spam (at most one). **Never "CBD", "סיבידי", "המפ" or a product name in the title — no exception for explainers** (see the rule at the top of this file).
- Never a medical promise ("מרפא", "נגד חרדה", "עוזר לשינה" etc.).

**Description** (`youtube.description`)
- Line 1 (shown in search and above the fold): one natural sentence that expands the title with the same searchable phrase. Not a copy of the title.
- Line 2: the link to the relevant rafena.com information-hub article (education, not a shop page) — "לקריאה נוספת: <url>".
- Line 3: one short invitation to comment or subscribe ("איזה ערב אתם הייתם שורדים? כתבו בתגובות").
- Line 4: the disclaimer when health is touched: "המידע אינו ייעוץ רפואי."
- Last line: 3 hashtags at most — one broad, one niche, and #Shorts (e.g. `#שגרתערב #ראפנא #Shorts`). More hashtags reduce reach.
- Under ~300 characters in total. No keyword stuffing, no list of tags in the text, no phone numbers, no coupon codes, no prices.

**Tags** (`youtube.tags`, for our records and for Studio if added later): 5–8 Hebrew + English phrases (topic, situation, "ראפנא", "Rafena"). Tags are a minor signal; never misleading ones.

## 2. Thumbnail
- For Shorts, YouTube shows a frame from the video (Buffer cannot upload a custom image for a Short). So the thumbnail is **designed into the video**: the frame at `youtube.thumbnailMs` (default 0 ms) must be a strong still on its own — the peak of the funny situation, a clear face with a big expression, Rafena colours, the logo small on top, and at most 3–4 big Hebrew words of the punchline inside the safe area.
- The editor exports this frame as `social/<date>/video-<slug>-thumb.jpg` and the Video Editor checks it at phone size (does it make sense in 1 second? Is the text readable at 20% size? No AI artefacts?).
- Store `youtube.thumbnailMs` (milliseconds into the video) — the publisher passes it as `thumbnailOffset`.
- For a regular (long) video: a custom 1280×720 JPG under 2 MB, same rules, plus title and thumbnail must say different things (they work together, not repeat each other). Upload it in YouTube Studio by hand until a tool can do it; say so in `waiting`.
- Never a misleading thumbnail, never a product label that isn't the real packshot.

## 3. Audience & Compliance
- **Made for kids: No** (`youtube.madeForKids: false`) — always. Rafena content is for adults. Nothing aimed at children: no cartoon/toy styles that look like kids' content, no children as the focus of a scene.
- **Altered or synthetic content / AI use:** set `youtube.isAiGenerated: true` whenever the video contains realistic AI-generated people, places, voices or footage (almost every Rafena video — any AI clip, AI voice or AI scene). YouTube requires this for realistic AI content and says the label does not limit reach. Set false only for fully filmed, non-AI videos.
- **Paid promotion:** No (Rafena's own channel, no paid partner). If a video ever includes a paid partner, Matan decides and it is ticked in Studio by hand.
- **Age restriction:** none needed — no adult content.
- **Category:** `categoryId: "26"` (Howto & Style) for routines, wellness and lifestyle; `"22"` (People & Blogs) for pure comedy/story videos; `"27"` (Education) for explainers.
- **License:** standard YouTube licence. **Embeddable:** yes.
- **Music & sound:** only sound we generated or have the right to use (Higgsfield audio, our voice). Never commercial songs or trending audio copied from TikTok/Instagram — YouTube Content ID will claim or block them.
- **Health and regulated-goods policy:** no medical claims, no "buy now" for CBD in the video or description, no prices or coupons, no shop links — link only to information-hub articles. The video teaches, entertains and builds the brand; selling happens on the site.
- **Comments:** on, so people can react; Matan or the team answer by hand (we never auto-reply).

## 4. Organization & Visibility
- **Visibility:** `privacy: "public"` when Matan approves. Never "unlisted"/"private" uploads as drafts — the approval happens in Rafena Control before upload.
- **Notify subscribers:** yes.
- **Timing:** YouTube posts follow the same slots as the other videos (07:30–08:30 or 13:00–14:00 Israel time) and the 3-hour spacing rule per network.
- **Playlists** (`youtube.playlist`, created once in YouTube Studio by Matan, then added by hand until a tool supports it): "ערבים רגועים" (evening routines), "חיים עם כלבים וחתולים" (pets), "שגרה בעבודה" (work and stress humour), "מדריכים והסברים" (education — renamed 27 Dec; the old name "מה זה המפ – הסברים" breaks the no-CBD/no-המפ text rule above and must be renamed in Studio), "הצוות של ראפנא" (advisers and trust), "מדריך לאתר" (site and service explainers — the edu series). Every video names its playlist.
- **Series:** recurring situations (e.g. "ארוחת שישי", "03:00 עם הכלב") get a fixed title prefix so they read as a series and build returning viewers.
- **Related video:** for Shorts, Studio can link a related video; once there are longer explainers, link the matching one (by hand in Studio).
- **Channel basics (one-time, Matan in Studio):** channel name "Rafena ראפנא", handle close to @rafena_advisers, Hebrew channel description with the brand line and the site link, banner and profile picture from the brand kit, channel audience = Not made for kids, default upload settings: Hebrew language, category 26, comments on.

## 5. YouTube expert check (before the post goes to the panel)
Score each line pass/fail; any fail → fix before saving:
1. Hook visible in the first 2 s; length 15–40 s; vertical; captions and logo in the safe area.
2. Title 20–50 chars, Hebrew, funny/curious, one natural search phrase, no claim, no product name.
2b. **No "CBD", "סיבידי", "שמן CBD", "המפ" or "קנאביס" anywhere in the title, description, tags, hashtags or playlist name.** Search the finished text for each of those five strings before saving; one hit is a fail.
3. Description: line 1 sentence with the phrase, article link, comment invite, disclaimer if needed, ≤ 3 hashtags incl. #Shorts.
4. Thumbnail frame chosen and checked at phone size; thumbnailMs stored.
5. madeForKids false; isAiGenerated correct; category set; no copyrighted music; no prices/coupons/shop links.
6. Playlist named; slot within 07:30–08:30 or 13:00–14:00.

## 6. Learning
The publisher's PART C reads YouTube views, likes and comments through Buffer. Every week, note which titles, thumbnail frames and situations got the most views and the best like ratio, and keep using what works. Never invent numbers.
