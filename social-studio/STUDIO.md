# Rafena Social Studio — how every post image is made

**Read ART_DIRECTION.md first. It is the brand's art direction and it overrides anything below when they differ (energy, product size, logo on top, reference-based generation, three sign-offs).**

The daily content run (05:40 Israel, Sunday-Thursday, on Matan's computer) follows this file for every image.
It must have the morning set in the panel before 07:00, so it has about 80 minutes end to end.
It applies Matan's "RAFENA 3.0 — AI Creative Director & Social Media Image Studio" brief.

## NEVER DELAY THE POSTS — PRE-FLIGHT THE IMAGE PIPELINE FIRST (Matan, 23 Dec 2026)

Matan: *"please do not ever delay like this the posts."* On 23 Dec the run generated four good
scenes and then discovered it had no way to get them out of ChatGPT, because no folder on his
computer was connected. The posts landed hours late. That must not happen again.

**Run this pre-flight at STEP 0, before writing a single prompt:**
1. `get_device_info` → is there at least one entry in `connectedFolders`?
2. Is Chrome's download folder one of them? Chrome on this machine saves to
   `C:\Users\Admin\Downloads`, so **that** folder must be connected — `Desktop\Social Images`
   alone is NOT enough.
3. Prove it end to end: download any small image from a page, then `device_list_dir` the
   Downloads folder and confirm the file is there.

**If the pre-flight fails, notify Matan immediately** — in the first minutes of the run, not at
the end — saying exactly which folder to add with "Add folder". Then keep working on everything
that does not need the images (trend brief, captions, link checks) so that the moment he connects
it, only the download, render and save remain.

Known dead ends, do not spend the run rediscovering them: the run's network refuses OpenAI,
Higgsfield, Google storage and www.rafena.com (403); transferring image bytes through the browser
is blocked; `device_request_folder_access` for Downloads is refused by auto mode, so only Matan
can add it. Link checking also has to go through Chrome, not curl.

## FLOW FIXES FOUND ON 24 DEC 2026 — APPLY THESE EVERY RUN

The 24 Dec run proved the pipeline end to end once the Downloads folder was connected. Four
things cost time; none of them need to cost time again.

1. **Clear the ChatGPT composer before every prompt.** Matan leaves draft text in the box. On
   24 Dec an unrelated draft ("I would like to build an SEO backlinking agent…") was sent in
   front of a scene prompt and contaminated that chat. Always `triple_click` the composer and
   type over the selection. Do NOT use ctrl+a — ChatGPT's box takes it as the letter "a".
2. **Generate the scenes in parallel tabs, not one after another.** One `tabs_create_mcp` per
   scene, each on its own fresh `https://chatgpt.com/`, all four fb/ig prompts sent before
   downloading any of them. Seven scenes took minutes instead of an hour.
3. **Ask for 9:16 in its own sentence.** "Create an image, 9:16." is silently ignored about half
   the time and comes back 3:4. Write: "Create an image in a tall vertical 9:16 portrait aspect
   ratio (1080 by 1920 pixels). This ratio is required." Check `naturalWidth/naturalHeight`
   before downloading; regenerate if the ratio is wrong rather than letting `cover_crop` eat the
   composition.
4. **`tt-cover` collides with a top logo.** It centres the headline across the full width, so it
   runs into `logoPos:"tl"`. For tt use `layout:"hero-top"` with `textW` about 0.52–0.56; the
   headline sits right, the logo sits left, and the TikTok safe zones still apply. The same
   collision happens on 4:5 whenever a headline line is long — split it into more, shorter lines
   and drop `textW` rather than shrinking the type.

**Download recipe that works:** read the generated image's blob src from `main img` (naturalWidth
> 300), inject an `<a id="rafdl" download="rafena-<date>-<net>.png">` fixed at left 20 / top 120,
then click it with a real mouse click at (67, 149). Chrome saves to `C:\Users\Admin\Downloads`
with no Save-As dialog. Then `device_stage_files` that path.

**Verify the raw URLs from the container, not from the browser.** `raw.githubusercontent.com` is
reachable by `curl` in the run's container; fetching it from inside a chatgpt.com tab fails CORS.

## CAROUSELS (Matan, 24 Dec 2026)
A carousel is one post with several photo slides (first one: `social/2026-12-24-carousel/`, posts `2026-12-25-car-ig|fb`).
- Post fields: `isCarousel: true`, `kind: "קרוסלה"`, `carousel.slides[]` = {n, imageUrl, imageCdnUrl (jsDelivr @commit), imageAsset, imageRepoPath, headline}; `imageUrl`/`coverAsset` = slide 1 (the panel shows only the cover).
- Images: one ChatGPT chat for all slides, so the people and place stay the same; studio.py per slide; design gate on every slide.
- Publishing: both publisher tasks have section A4c. Instagram = one Buffer post with all slide assets in order; Facebook = Make scenario 8956603 `action:"carousel"` with `photos:[{type:"url",url}]` (route "Facebook carousel", CreatePostWithPhotos, added 24 Dec, first real run untested). A missing slide fails the post; never publish a partial carousel.

## DESIGN QA GATE — nothing reaches Matan before this passes (Matan, 9 Dec 2026)
Matan rejected the same Pinterest post three times because text overlapped the graph and the "fix" only shortened words without anyone looking at the result. From now on:
1. Every post gets a finished image before it is saved to the panel — studio image or the template renderer (`social-tools/render.py`). No post is saved without an `imageUrl`.
2. `render.py` runs an automatic design check on every image (text outside the canvas, text on text, text on graphics, no bottom margin). A failed check writes no image and exits with code 2. Never save or publish a post whose image failed.
3. The automatic check is not enough. The Designer then opens every image at full size and checks: nothing overlaps or touches, nothing is cut off, Hebrew reads right to left with numbers and Latin in the right place, the headline is the biggest thing, generous margins, on-brand colours, the logo on top. For studio images also: the product label is true to the real packshot.
4. A design fix request is redone and re-checked the same way (automatic check + looking at the new image), and the fix result line says what was checked. Shortening text without re-rendering and looking at the result is not a fix.
5. A post that can't pass is not saved; the summary says which post failed and why.

## REFERENCE STYLES ROTATE WITH STORY SCENES (Matan, 20 Dec 2026)
Matan: "use the images on the main folder as reference to the different styles you need to create for the brand". The eight Rafena styles drawn from his reference folder are defined in `IMAGE_STYLES.md` (samples in `stylebook/`). Every image uses a different product, and the product is drawn into the scene from the attached real packshot, then the real label is laid over it (`IMAGE_STYLES.md`, v2 method). On Facebook and Instagram they **rotate with the story scenes below**: alternate days, or one of each when a platform has two posts. For these styles only, the product may be the hero again (real packshot, composited). Never the same style on the same platform twice in 7 days; store the style id in `studio.family`.

## FACEBOOK & INSTAGRAM = STORY SCENES + BLACK HUMOUR (Matan, 14 Dec 2026)
For fb/ig follow "STORY DIRECTION" in ART_DIRECTION.md: a scene with characters, a place and a funny situation is the hook; product optional and natural; one punchline or no text; copy in black humour. The "Rafena signature" items 3–5 (petals, bottle hero, still-life surprise) no longer apply to fb/ig. Layouts for fb/ig: `hero-top` with a one-line punchline, or `clean`. When asking ChatGPT for fb/ig copy, ask for "very funny, black-humour, Israeli, a story with escalation and a twist" and give it the scene.

## LINKS = THE NEW SITE IS LIVE (Matan, 21 Dec 2026)
The new Rafena site launched on 21 Dec 2026 and www.rafena.com now serves it. Deep links work again: /personal-cbd-guide/, /advisors/, /transparency/, /adviser-program/, /cbd-products/humans/, /cbd-products/pets/, /faq/, /about-us/ and the information-hub articles were all checked live on 21 Dec and answer 200 with their real pages.
1. **Link to the page that actually answers the post.** A post about sleep links to the sleep article, a pets post to the pets article, a guidance post to /adviser-program/ or /advisors/. `https://www.rafena.com/information-hub/` is the fallback when no single page fits, not the default for everything.
2. **Never link to staging2.rafena.com**, and never treat "it exists on staging2" as proof a link works. Customers cannot reach staging2.
3. **Still check every link before using it**, with `check_links.js` — paste it into `javascript_tool` on a tab already on www.rafena.com and edit its `PATHS`. A link is usable only when the status is 200 AND the page's `<title>` is not the "העמוד לא נמצא" title. This check stays — it is what caught the 404s on 20 Dec.
   - **Judge the page by its `<title>`, never by searching the body for "העמוד לא נמצא".** That string ships inside the site's JS bundle on *every* page, live ones included, so a body search marks the whole site dead. On 27 Dec 2026 that false positive flagged all 10 links — including `/adviser-program/` and `/personal-cbd-guide/`, which were live — and nearly cost the run its links.
   - **Always probe a control path that cannot exist** (`check_links.js` generates one) in the same batch. If the control does not come back dead, the check cannot tell live from dead: treat its whole output as meaningless, fix the check, and do not use any link it passed.
   - www.rafena.com redirects to rafena.com; that is a normal redirect, not a failure.
4. YouTube descriptions link to information-hub articles only, never to a shop or product page (YOUTUBE.md §3).

## IMAGES = A CHATGPT PHOTO OF REAL PEOPLE, EVERY NETWORK (Matan, 20 and 22 Dec 2026)
ChatGPT is the image generator for every post on every network. Higgsfield (gpt_image_2_6) is the only fallback generator.

**render.py is not an image route.** It places the logo and headline on top of a photograph; it never produces the picture. A plain colour card with text on it is not an acceptable post image on Facebook, Instagram, LinkedIn or TikTok — Matan has rejected these repeatedly, most recently on 22 Dec. There is no "last resort" exception any more.

If neither generator can produce a scene, the post is NOT saved: report it in the first line of the run summary and notify Matan, so he knows the slot is empty and why.

The scene prompt formula, the people, the per-network rules and the banned list are in ART_DIRECTION.md, section "EVERY POST IMAGE IS A CHATGPT PHOTO OF REAL PEOPLE". Follow that skeleton literally — fill its slots, keep its wording, and record the prompt you used in the post's `studio.scenePrompt` so a failure can be traced.

## COPY = ChatGPT (Matan, 10 Dec 2026, after rating the post copy "very low quality")
Captions and image text are written in ChatGPT, not by our team alone. In Matan's Chrome, in your own tab, start a NEW chat for the day's copy and give it: each post's platform, goal, the trend it rides, the linked article's main points, the CTA, the content rules and the approved facts. Ask for 3 caption options per post in spoken, everyday Israeli Hebrew (gender-neutral plural; a strong first line; one idea; at most one proof point — no stacked company-fact lists; no brochure words), plus the image text (headline ≤ 3 lines of < 14 chars). Pick the best, ask for one sharpening pass if needed, and use its words. Change ChatGPT's wording only where a rule forces it (שמן CBD / CBD — never שמן המפ, never קנאביס, no medical promises, approved facts only, TikTok never CBD/oil/product, "המידע אינו ייעוץ רפואי." when health is touched), and note in `why` that the copy came from ChatGPT and what was changed. If ChatGPT can't be reached, write the copy yourself to the same standard and say so in `why` and in the summary.

## Sources
- Brand: Rafena 3.0 (staging2.rafena.com + `RAFENA_BRAND_IDENTITY_MASTER.md`). Colours: ink #24223C, ivory #FFF8F0, lavender #E9E2F6 / #CDBFEA, citrus #DDF29A, coral #FF684F (surface/accent only), plum #3B2F66. Fonts: Fredoka (headlines), Rubik (text).
- Products: `products.json` + `products/<id>-bottle|box|pack.png` — authentic Nature-Pharm packshots only. Never generate, redraw, recolour or relabel a product. Use them as-is (scale, light, shadow only). If a needed product is missing (30% for pets), pick another or make an image without a product.
- References: Matan's folder `C:\Users\Admin\Desktop\Social Images` (other brands' ads + Rafena's own). `creative_dna.json` holds the analysis. At the start of every run, list the folder; any image whose file name is not in `creative_dna.json` → stage it, look at it, add an entry (file, families, one-line idea; new family if needed) and commit. Learn principles, never copy an execution, never put a reference image in a post.

## Rafena signature — every image must be recognisable as Rafena
When two Rafena images sit side by side, people must see they come from the same brand. Every image carries ALL of these:
1. **Colour world:** vivid, saturated sets built only from the Rafena palette — lavender, citrus-lime, coral, ink, ivory (pushed rich, never washed-out pastel). One dominant colour + one contrast colour per image.
2. **Rafena light:** warm, hard, sunny key light from the upper right with crisp long shadows to the lower left. Glossy or tactile real materials (ceramic, velvet, glass, water drops, fruit, linen). Realistic photography, never flat or CGI.
3. **The petal mark:** the coral petals from the Rafena logo appear in every image as a physical object or its shadow — sculptural ceramic petals, a petal-shaped shadow, petal cut-out paper, petals of light. Size and role change; it is always there.
4. **Hero = the real bottle** (except TikTok): low camera, product sharp and clean, glossy contact reflection where the floor allows.
5. **One playful surprise** (from `creative_dna.json`): scale, a hand breaking the frame, an object behaving unexpectedly. Never a plain packshot on a plain background.
6. **Same type system:** Fredoka headline in ink or ivory, top-right, max 3 short lines; the logo bottom corner; no other fonts.
Inspiration: search Pinterest (Matan's Chrome, read only) for trending product photography (set design, surreal product, bold colour still life) and add any strong principle to `creative_dna.json` — never copy an image.

## Concept range
Any concept is allowed as long as it connects clearly to CBD, Rafena's products, or the lifestyle and wellness around them (sleep, calm evenings, morning routines, movement, seasons and holidays, pets' good years, self-care, trust and transparency). Product posts, lifestyle posts and pure brand-world posts should all look like the same brand.
Scene prompts must say where the headline goes and keep that area free of faces and important objects; place the product where the scene left an empty, lit spot. Render options: `reflect` (0–0.4) on glossy floors, `textPos: "left"` when the right side is busy, `headSize`/`textW` to keep text off faces.

## Trends first
Images are made only AFTER the trend brief exists for the day (collection `trends`, document `<date>` in Rafena Control): the Social Media Director lists what is trending today on each platform (formats, hooks, sounds, memes, hashtags, visual styles) and the SEO team lists rising Israeli searches (Google Trends IL, People Also Ask) in Rafena's world. Each post's concept must "ride" one named trend from that brief, in Rafena's signature style, and store which trend in `studio.trend`.

## Success = engagement
Every post is judged by views, likes, comments, shares and saves (PART C of the publisher writes them on the post). Before choosing today's concept, read the last 14 days' published posts with metrics: repeat the principles (family, trend type, colour world, hook) of the top performers and drop what got the least engagement. Write one line about this in `studio.learning`.

## Daily flow
0. **Trend brief** (see "Trends first").
1. **One daily concept** for all five posts (a central idea that suits today's topics). Each platform gets its own execution of it: different composition, focal point and creative family. Do not use the same family two days in a row on the same platform (read the last 7 days' `posts.studio`).
2. **Per image, decide:** creative family (from `creative_dna.json`), layout, platform size, product (or none), and the scene.
3. **Scene generation (ChatGPT, Matan's Chrome):** open chatgpt.com in your own new tab, start a NEW chat per image, send a prompt that:
   - says "Create an image", gives the exact ratio (4:5 for ig/fb/li, 2:3 for pin, 9:16 for tt),
   - describes a premium real-looking commercial photograph (natural skin, real materials, correct hands, physically correct light, 35–85mm lens),
   - uses the Rafena colour world for backgrounds/props,
   - leaves an EMPTY, evenly lit spot where the real product will be composited (say where, in % of the frame) and states the light direction,
   - keeps the headline area calm (top ~25% for hero-top; none for clean),
   - ends with: "No text, no letters, no logos, no products, no bottles anywhere in the image."
   Wait for the image (up to 3 min). Download it with ChatGPT's own Download button (open the image, click "Download") or by fetching the image blob and clicking an `a download` link named `rafena-<date>-<net>.png`. Chrome saves it to `C:\Users\Admin\Desktop\Social Images\New image created`; stage it from there. If the file does not appear within 30 s, Chrome is probably showing a "Save As" window — stop and tell Matan to turn off "Ask where to save each file".
   Higgsfield (`gpt_image_2_6`, quality high, resolution 2k, aspect 4:5 / 2:3 / 9:16) is the second option for a scene; open its result URL in your Chrome tab and download it the same way.
   If ChatGPT refuses, rate-limits, or the result shows text/products/bad hands/AI look → try ONE new prompt; if still bad, use a scene-free layout (`bgColor` + `word-behind`/`callouts`) for that post.
   Never generate cannabis leaves or flowers. Never generate people presented as real customers or named advisers.
4. **Render** with `python3 studio.py specs.json OUT` (see the header of `studio.py` for the spec). Place the product exactly on the empty spot you asked for; scale it so it reads at phone size (bottle 35–60% of the frame height unless the idea needs giant/tiny scale). Layouts:
   - `hero-top` — scene + headline top-right (default for ig/fb)
   - `band-bottom` — full scene + ivory/ink band with headline + CTA (good for fb/li)
   - `word-behind` — one giant Hebrew word behind the real bottle (pin/ig, no scene needed)
   - `split` — scene left, ink/ivory text panel right (li)
   - `callouts` — product with thin call-out lines to approved facts (transparency)
   - `tt-cover` — 9:16 with TikTok safe zones; NEVER a product, never CBD/oil/המפ words
   - `clean` — no text, logo only (when the picture says it all)
   Hebrew is always typeset by the renderer — never inside the generated photo.
5. **Review board (look at every rendered JPEG):** score 0–100 — creativity 35, execution 20, brand 15, scroll-stop 15, message 10, type/layout 5. Pass = ≥ 90 overall and creativity ≥ 9/10, plus mandatory: real product untouched and correctly scaled/lit, no AI artefacts, Hebrew correct, compliance (no health claims, שמן CBD / CBD — not שמן המפ and not קנאביס, no MoH approval, no invented people/testimonials, no cannabis leaves). Fix and re-render once if it fails; if it still fails, mark the post's `checks.brand=false` and say why in `why`.
6. **Save:** commit the JPEGs to `social/<date>/<post id>-v<version>.jpg` in this repo, push, wait for the raw URL to answer 200, and store on the post: `imageUrl`, and `studio` = {family, layout, concept, scenePrompt, product, score:{total,creativity}, ref: [reference files used]}.

## Sizes and safe zones (px)
ig/fb/li 1080×1350 · pin 1000×1500 · tt 1080×1920 (keep text out of top 170, right 150, bottom 430) · story 1080×1920 · sq 1080×1080.
