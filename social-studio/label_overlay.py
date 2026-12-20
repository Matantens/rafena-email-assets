"""Put the REAL Rafena packshot over a bottle that an image model drew into a scene.

The model draws the bottle with the scene's own light, shadow and reflections, but its label text is
never exact. This script lays the real packshot (products/<id>-bottle.png) exactly over the drawn
bottle and transfers the drawn bottle's low-frequency light onto it, so the label is 100% real while
the lighting still belongs to the photo. Then it adds a light film finish to the whole frame.

Usage: python3 label_overlay.py scene.png out.png --product cbd-10 --box x0 y0 x1 y1 [--rotate DEG]
       [--light 0.8] [--grain 5] [--size 1080x1350]
  --box     the drawn bottle's bounding box in pixels of the --size frame (cap top to glass bottom)
  --rotate  rotate the packshot (e.g. 180 for a bottle lying with the cap at the bottom)
  --light   how strongly the scene's light is transferred (0 = flat packshot, 1 = full)
"""
import argparse, pathlib
import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent


def trim(im):
    a = im.getchannel("A")
    return im.crop(a.getbbox())


def blur(arr, r):
    im = Image.fromarray(np.clip(arr, 0, 255).astype("uint8"))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype("float32")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene"); ap.add_argument("out")
    ap.add_argument("--product", required=True)
    ap.add_argument("--box", nargs=4, type=int, required=True)
    ap.add_argument("--rotate", type=float, default=0)
    ap.add_argument("--light", type=float, default=0.8)
    ap.add_argument("--grain", type=float, default=5)
    ap.add_argument("--size", default="1080x1350")
    ap.add_argument("--clip", nargs=2, type=int, help="only paste rows y0..y1 (frame pixels), e.g. below a paw or above a basket rim")
    a = ap.parse_args()
    W, H = map(int, a.size.split("x"))
    scene = Image.open(a.scene).convert("RGB")
    r = max(W / scene.width, H / scene.height)
    scene = scene.resize((round(scene.width * r), round(scene.height * r)), Image.LANCZOS)
    x = (scene.width - W) // 2; y = (scene.height - H) // 2
    scene = scene.crop((x, y, x + W, y + H))

    pack = trim(Image.open(HERE / "products" / f"{a.product}-bottle.png").convert("RGBA"))
    if a.rotate:
        pack = trim(pack.rotate(a.rotate, expand=True, resample=Image.BICUBIC))
    x0, y0, x1, y1 = a.box
    bw, bh = x1 - x0, y1 - y0
    pack = pack.resize((bw, bh), Image.LANCZOS)
    p = np.asarray(pack).astype("float32")
    rgb, alpha = p[..., :3], p[..., 3:] / 255.0
    drawn = np.asarray(scene.crop((x0, y0, x1, y1))).astype("float32")

    # low-frequency light transfer (keeps the real label crisp)
    rad = max(3, bw / 9)
    lum = lambda c: c[..., 0] * .299 + c[..., 1] * .587 + c[..., 2] * .114
    gl = blur(lum(drawn), rad); pl = blur(lum(rgb), rad)
    ratio = np.clip((gl + 8) / (pl + 8), 0.45, 1.6)
    ratio = 1 + (ratio - 1) * a.light
    out = rgb * ratio[..., None]
    # colour cast of the scene's light (half strength)
    m = alpha[..., 0] > .5
    if m.any():
        gc = drawn[m].mean(0); pc = out[m].mean(0)
        cast = (gc / gc.mean()) / (pc / pc.mean())
        out = out * (1 + (cast - 1) * 0.5)
    # soften the cut edge by one pixel
    al = Image.fromarray((alpha[..., 0] * 255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    if a.clip:
        c = np.asarray(al).astype("float32"); rows = np.arange(bh)[:, None] + y0
        c[((rows < a.clip[0]) | (rows > a.clip[1]))[:, 0], :] = 0
        al = Image.fromarray(c.astype("uint8")).filter(ImageFilter.GaussianBlur(1.5))
    piece = Image.fromarray(np.clip(out, 0, 255).astype("uint8"))
    scene.paste(piece, (x0, y0), al)

    # film finish over the whole frame: tiny desaturation, lifted blacks, grain
    f = np.asarray(scene).astype("float32")
    g = lum(f)[..., None]
    f = g + (f - g) * 0.94
    f = 6 + f * (249 / 255)
    rng = np.random.default_rng(7)
    f += rng.normal(0, a.grain, f.shape[:2])[..., None]
    Image.fromarray(np.clip(f, 0, 255).astype("uint8")).save(a.out, quality=95)
    print(a.out, W, H)


if __name__ == "__main__":
    main()
