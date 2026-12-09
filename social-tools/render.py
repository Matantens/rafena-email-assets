"""Render Rafena social posts to JPEG.
Usage: python3 render.py posts.json OUT_DIR
posts.json = list of {"id": "...", "design": {...}} as stored in Rafena Control.
Design QA runs on every post: text outside the canvas, text on text, text on graphics, or no bottom margin = no image is written,
the post is listed in OUT_DIR/qa-failed.json and the script exits with code 2.
Writes OUT_DIR/<id>-v<version>.jpg (Instagram needs JPEG, max 1440 wide, ratio 4:5..1.91:1).
"""
import asyncio, json, os, sys, pathlib
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).resolve().parent

def chrome():
    for p in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(p):
            return p
    return None

async def main(src, out):
    posts = json.load(open(src))
    os.makedirs(out, exist_ok=True)
    failed = []
    async with async_playwright() as p:
        exe = chrome()
        b = await (p.chromium.launch(executable_path=exe) if exe else p.chromium.launch())
        pg = await b.new_page(viewport={"width": 1100, "height": 1950}, device_scale_factor=1)
        await pg.goto((HERE / "render.html").as_uri())
        if not await pg.evaluate("window.fontsOk()"):
            raise SystemExit("Brand fonts failed to load - not rendering")
        for post in posts:
            w, h = await pg.evaluate("(d) => window.renderPost(d)", post["design"])
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            name = f'{post["id"]}-v{post.get("version", 1)}.jpg'
            issues = await pg.evaluate("window.qaPost()")
            if issues:
                failed.append({"id": post["id"], "issues": issues})
                print("QA FAIL", post["id"], "; ".join(issues))
                continue
            await pg.locator("#out > div").screenshot(path=os.path.join(out, name), type="jpeg", quality=90)
            print(name, w, h, "QA ok")
        await b.close()
    json.dump(failed, open(os.path.join(out, "qa-failed.json"), "w"), ensure_ascii=False, indent=1)
    if failed:
        sys.exit(2)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
