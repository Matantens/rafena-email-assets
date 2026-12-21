# Rafena image styles (v1, Matan, 20 Dec 2026)

Source: the 19 reference ads in Matan's folder `C:\Users\Admin\Desktop\Social Images` (analysed in `creative_dna.json`). Matan, 20 Dec: "use the images on the main folder as reference to the different styles you need to create for the brand". He chose:
- **Rotation:** Facebook and Instagram rotate these product-led styles with the story scenes in ART_DIRECTION.md. The 14 Dec ban on product images for fb/ig is lifted **for these styles only**. Plain packshots on plain backgrounds and podium sets without an idea stay banned.
- **Style book:** one finished Rafena sample per style, in `social-studio/stylebook/` (page: https://claude.ai/artifact/Xa58dc5QcmznKj8T7at7jz).
- **Approved (Matan, 20 Dec 2026): "Keep all of them"**, confirmed again with the v2 notes below — S1 to S8 are all in the rotation. Known weak points to fix when a style is used: S1 needs people in front of the bottle's base and a real contact shadow to feel giant; S2's sand print should read clearly as wings; S7's dog should curl around the bottle.

## What every style keeps (the Rafena signature)
- The idea is understood in one second without text, and **the product is the idea**: swap the logo for another brand and the picture breaks. Otherwise it is not a Rafena image.
- Rafena palette only: lavender #CDBFEA, citrus lime #DDF29A, coral #FF684F, ink #24223C, ivory #FFF8F0. One dominant field and one contrast hit.
- Warm hard sun from the upper right, crisp shadows to the lower left, real materials, real-looking people.
- **Real packshot only** (`products/`), composited by `studio.py`. Scenes are generated with an empty, evenly lit spot for it. No generated bottles or labels.
- Hebrew is typeset by `studio.py` in Fredoka, at most one short line or two. Logo on top.
- No cannabis leaves, no medical promises. Write שמן CBD / CBD — never שמן המפ and never קנאביס. TikTok never shows the product.
- Learn the principle from the reference, never copy its execution or reuse its image.

## The eight styles
| # | Style | Reference ads | The Rafena idea | Product | Layout |
|---|---|---|---|---|---|
| S1 | **Giant bottle in a real Israeli place** | Snickers on a skyscraper, giant serum | A three-storey Rafena bottle stands in the middle of Rothschild Boulevard; Tel Avivians stop, film it and point. | edge-30-8cbg | hero-top |
| S2 | **The bottle plays a familiar object or mechanism** | snow angel, claw machine, ribbons, sugar dial | The bottle has made a "sand angel" on a Tel Aviv beach: Israeli winter, top-down. | cbd-30, lying flat | hero-top |
| S3 | **A hand breaks the frame** | Medicube lunge, hand out of a phone | A woman lunges at the camera for the last bottle; forced-perspective hand, comic urgency. | relief-24-3cbc | hero-top |
| S4 | **Giant word behind the bottle** | FRESH, FUEL YOUR NATURE | One huge Hebrew word above the real bottle on a juicy lemon-and-lime set (the bottle never covers a letter). | guard-14-6cbg | word-behind |
| S5 | **Tear-through reveal** | can through torn coral paper | Dark ink paper (the loaded day) tears open onto a lavender sky; the bottle stands in the opening. | dream-10-8cbn | hero-top |
| S6 | **Israeli everyday ritual carries the product** | two posts handing a product down | The Tel Aviv "basket on a rope" between neighbours' balconies, carrying the bottle down. | cbd-20 in the basket | hero-top |
| S7 | **Pet + giant bottle, top-down** | woman beside a giant bottle, top-down | The old boxer (cast from the Old Dog reel) sleeps hugging a giant SeniorSpirit bottle (the senior-pet formula). | seniorspirit-18-3cbga | hero-top |
| S8 | **What's inside (call-outs)** | k89 ingredient call-outs | Bottle on a Jerusalem-stone windowsill in morning sun, glass of water, olive shadow; thin call-outs to approved facts only (v1's studio plinth was rejected as unnatural). | clarity-18-6cbga | callouts |

**Series format (from the "MORE ___" grid):** any style can run as a 3–9 post series with one fixed line structure and a new visual joke each time (e.g. "עוד ___"). A series is planned for a week, not one day.

## Matan's notes on v1 (20 Dec 2026) and the v2 method
- "S8 looks very non natural" -> S8 now lives in a real place (stone windowsill), never a studio plinth.
- "All of them are for one product" -> **every image uses a different product.** Rotate through all 12 products in `products.json`; never the same product twice in a day's posts, and pet products in pet scenes.
- "Make them less look like AI work" -> the v2 method, now the standard for every style:
  1. ChatGPT gets the **real packshot attached** (`products/<id>-bottle.png` on white) and draws the bottle inside the scene, so light, shadows, reflections and contact are one photograph.
  2. The prompt asks for a real photo: 35mm, natural daylight, Kodak Portra 400, fine grain, muted true colours, real imperfections; no gloss, plastic, over-smoothing or CGI (`stylebook/prompts_v2.json`, "realism").
  3. `find_bottle.py` locates the drawn bottle; `label_overlay.py` lays the **real packshot** exactly over it, transfers the scene's light onto it, and adds the film finish (slight desaturation, lifted blacks, grain). Use `--clip` where a paw, hand or basket covers part of the bottle.
  4. Check the overlay at 100% next to the drawn bottle: aligned, no double edges. Then `studio.py` adds only type and logo (no `products`).

## How a style is chosen each day
- fb/ig: alternate. One day story scene, next day a style from this list (or one of each when there are two posts). Never the same style on the same platform twice in 7 days (read `posts.studio.family`).
- li / pin: any style; S8 suits LinkedIn and Pinterest best.
- tt: never a product, so only story scenes or S5/S2-style images without the bottle.
- Store the style id in `posts.studio.family` (e.g. `S4-word`).

## Prompt pattern (ChatGPT, new chat per image)
"Create an image, vertical 4:5." + the scene for the style + where the EMPTY, evenly lit product spot is (in % of the frame) + the light direction + the palette + "Keep the top 22% calm for a headline. No text, no letters, no numbers, no logos, no products, no bottles, no packaging anywhere in the image." The exact prompts used for the samples are in `stylebook/prompts.json`.
