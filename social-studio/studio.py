"""Rafena social studio renderer.
Usage: python3 studio.py specs.json OUT_DIR [--safe]
Each spec: {"id", "platform": ig|fb|li|pin|tt|story|sq, "layout": hero-top|band-bottom|word-behind|split|callouts|tt-cover|clean,
            "scene": path to a generated photo (no product, no text) or null, "bgColor": token when no scene,
            "products": [{"id": "<products.json id>", "part": "bottle|box|pack", "cx": .5, "bottom": .9, "h": .45,
                          "rotate": 0, "shadow": "floor|float|none", "light": "auto"|1.0}],
            "kicker","headline","sub","cta","bigword","callouts":[{"title","text","y","side","len"}],
            "textTone": "auto"|"ink"|"ivory", "logoPos": "bl|br|tl|tr", "note": "...", ...}
Real product packshots only (products.json). Hebrew text is typeset here, never generated inside a photo.
Writes OUT_DIR/<id>.jpg (JPEG q90).
"""
import asyncio, json, os, sys, pathlib
from PIL import Image, ImageStat
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).resolve().parent
PRODUCTS = {p["id"]: p for p in json.load(open(HERE / "products.json"))["products"]}
SIZES = {"ig": (1080, 1350), "fb": (1080, 1350), "li": (1080, 1350), "pin": (1000, 1500), "tt": (1080, 1920), "story": (1080, 1920), "sq": (1080, 1080)}

def chrome():
    for p in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(p):
            return p
    return None

def cover_crop(img, W, H):
    r = max(W / img.width, H / img.height)
    im = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def lum(img, box):
    W, H = img.size
    x0, y0, x1, y1 = [int(v) for v in (box[0] * W, box[1] * H, box[2] * W, box[3] * H)]
    return ImageStat.Stat(img.crop((x0, y0, x1, y1)).convert("L")).mean[0]

def prepare(spec, work):
    W, H = SIZES.get(spec.get("platform", "ig"), SIZES["ig"])
    o = dict(spec)
    scene_img = None
    if o.get("scene"):
        scene_img = cover_crop(Image.open(o["scene"]).convert("RGB"), W, H)
        p = work / f'{o["id"]}-scene.jpg'; scene_img.save(p, quality=95); o["scene"] = p.as_uri()
    # text tone from the scene's brightness where the text sits
    if o.get("textTone", "auto") == "auto":
        if scene_img is not None and o.get("layout") not in ("band-bottom", "split"):
            region = (0.1, 0.03, 0.97, 0.3) if o.get("layout") != "tt-cover" else (0.1, 0.08, 0.9, 0.32)
            o["textTone"] = "ivory" if lum(scene_img, region) < 135 else "ink"
        else:
            o["textTone"] = "ivory" if o.get("bgColor") in ("ink", "plum") else "ink"
    prods = []
    for p in o.get("products", []):
        meta = PRODUCTS[p["id"]]; part = p.get("part", "bottle")
        f = HERE / meta["files"][part]; im = Image.open(f)
        q = dict(p); q["src"] = f.as_uri(); q["ar"] = im.width / im.height
        if q.get("light", "auto") == "auto":
            if scene_img is not None:
                L = lum(scene_img, (max(0, p["cx"] - .15), max(0, p["bottom"] - p["h"]), min(1, p["cx"] + .15), p["bottom"]))
                q["light"] = round(min(1.06, max(0.82, 0.8 + L / 255 * 0.3)), 3)
            else:
                q["light"] = 1
        prods.append(q)
    o["products"] = prods
    return o

async def main(src, out, safe=False):
    specs = json.load(open(src))
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    work = out / "_work"; work.mkdir(exist_ok=True)
    async with async_playwright() as pw:
        exe = chrome()
        b = await (pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch())
        pg = await b.new_page(viewport={"width": 1100, "height": 1950}, device_scale_factor=1)
        await pg.goto((HERE / "studio.html").as_uri())
        if not await pg.evaluate("window.fontsOk()"):
            raise SystemExit("Brand fonts failed to load - not rendering")
        for spec in specs:
            o = prepare(spec, work)
            w, h = await pg.evaluate("(o) => window.renderStudio(o)", o)
            if safe:
                await pg.evaluate("""(p)=>{const S={ig:[60,60,70,60],fb:[60,60,70,60],li:[60,60,70,60],pin:[70,60,90,60],sq:[60,60,60,60],tt:[170,150,430,60],story:[220,70,330,70]}[p]||[60,60,60,60];
                  const cv=document.querySelector('.cv');const d=document.createElement('div');Object.assign(d.style,{position:'absolute',top:S[0]+'px',right:S[1]+'px',bottom:S[2]+'px',left:S[3]+'px',outline:'3px dashed rgba(255,0,0,.7)'});cv.appendChild(d);}""", o.get("platform", "ig"))
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(350)
            name = f'{spec["id"]}.jpg'
            await pg.locator("#out > div").screenshot(path=str(out / name), type="jpeg", quality=90)
            print(name, w, h)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], "--safe" in sys.argv))
