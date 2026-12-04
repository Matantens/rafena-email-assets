# Rafena — Art Direction "On the Rise" (v1, Dec 2026)

Owner: Matan Shamir. Every social image is directed by this file. Three roles sign off on every image, in order.
No image reaches Matan's panel unless all three have passed it.

## CREATIVE DIRECTION CARD
- **ONE ACTION:** stop the scroll → want it → tap through (follow / link / quiz).
- **AUDIENCE MOMENT:** Israelis 25–65 scrolling fast; curious about natural wellness, tired of clinical or cheap-looking CBD.
- **CORE IDEA:** *A fresh brand on the rise — CBD as a bright, joyful upgrade to everyday life.* Every image must make the viewer think: **"I need this." "I want this." "This would make my life better."**
- **FEEL:** sunny, alive, confident, playful, premium. Energy of a fashion/beauty campaign, warmth of a person you trust.
- **VOICE (image + headline):** bold · warm · witty. **Never** clinical, never sleepy, never apologetic.
- **WHAT WE ARE NOT:** beige spa stills, bottle on a towel/stone/leaf, pale pastel emptiness, stock-photo smiles, dark "medical" moods, cannabis leaves, anything that looks pasted in or AI-plastic.
- **SUCCESS METRIC:** views, shares and saves per post (primary); follows/link clicks (guardrail: comments stay positive).

## THE LOOK (the stylist's rules)
1. **Colour:** saturated Rafena palette only — lavender #CDBFEA (deep, rich), citrus-lime #DDF29A (pushed bright), coral #FF684F, ink #24223C, ivory #FFF8F0. One dominant colour field + one hit of contrast. No beige, no grey, no washed pastels.
2. **Light:** bright, warm, hard sunshine (upper right), crisp shadows, glints and rim-light on the glass. Never flat, never moody-dark (night concepts still glow).
3. **Energy:** motion or tension in every frame — a lunge, a reach, a splash, a drop falling, things flying, a tear opening, a big laugh. Dynamic angles (low, wide 24–35 mm, forced perspective, top-down).
4. **Casting:** real-looking Israelis 20–70, diverse, natural skin, genuine expression (laughing, delighted, relieved) — never posed stock. Pets: expressive, healthy, mid-action or adoring.
5. **Wardrobe:** clean modern basics in coral, lavender, lime, ivory or ink; linen, knit, denim; white sneakers. No logos, no busy prints.
6. **Props & set:** bold graphic sets (colour blocks, stripes radiating like rays, torn paper, podiums, giant objects), fresh fruit/citrus, water/oil drops, clouds, sun. Coral petal shapes from the logo appear when they fit naturally — never forced.
7. **The product is the hero:** BIG (35–60% of frame height), sharp, lit like a jewel, label facing camera and readable, golden oil visible when the dropper is out. It must look physically there (correct shadow, reflection, perspective, hands touching it naturally).
8. **Typography:** Fredoka headline that *finishes the picture's joke or promise* (the headline and image say one thing together), 2–6 words, ink or ivory, top area. Logo **top** (top-left when the headline is top-right). Nothing else on the image unless the idea needs it.

## ISRAELI CONTEXT (every concept is rooted in what Israel is talking about this week)
Take the day's trend brief (`trends/<date>`) and put the idea inside a moment Israelis recognise right now: holidays and their rituals (Hanukkah lights, candles in windows, trendy sufganiyot; Pesach cleaning; summer at the beach), the weather (first rain, heatwave, cold nights), local places and textures (Jerusalem stone, Tel Aviv balconies and rooftops, the Kinneret, the desert, the shuk), viral Israeli memes, shows, songs and nostalgia trends, school holidays and Festigal season. The trend is the hook; Rafena's look and the real product make it ours. Keep it light and inclusive — no politics, war, tragedy or religious mockery.

## PRODUCTION (how images are made)
- Concept from the reference library (`creative_dna.json`, Matan's Social Images folder, his Pinterest board/search) → adapted to Rafena, tied to CBD / the product / the lifestyle around it.
- Generate in ChatGPT with **two attachments**: (1) the concept reference image, (2) the real product photo from `products/` (bottle or pack on white). Prompt = concept + this look + exact product description + "reproduce the product exactly, do not change the label". Higgsfield `gpt_image_2_6` (with the same references) is the second engine.
- **Product truth check (mandatory):** compare the generated bottle with the real packshot: cap, glass colour, label layout, colours, product name, "FULL SPECTRUM CBD OIL". If anything differs → place the real packshot exactly over the generated bottle (`studio.py`, matched size/angle/light) or regenerate. Never publish an invented or altered label.
- Type + logo are added by `studio.py`, never inside the generated picture.

## THE THREE SIGN-OFFS (each writes its verdict into the post's `studio.review`)
1. **Creative Director — the idea.** Is there ONE clear, surprising idea a stranger gets in 1 second? Does it make you want the product? Would it fit any other brand (= reject)? Does the headline complete the image? Score creativity /10 (pass ≥ 9).
2. **Stylist / Art Director — the look.** Palette, light, energy, casting, wardrobe, props, composition, product size and placement, logo top, type — all per THE LOOK. Does it sit next to yesterday's images as one brand? Score /10 (pass ≥ 9).
3. **Photo & Brand QA — the truth.** Real-looking (skin, hands, materials, shadows, no AI artefacts), product exactly real, Hebrew correct, compliance (המפ not קנאביס, no health claims, no invented people/testimonials, no cannabis leaves). Pass/fail.
If any role fails: fix and re-run that step (max 2 rounds), else drop the post's image and say why.
