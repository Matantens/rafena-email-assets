"""Find where an image model drew a Rafena bottle, so label_overlay.py can lay the real packshot on it.
Usage: python3 find_bottle.py scene.png product-id [--hint x0 y0 x1 y1] [--size 1080x1350]
Prints the best box "x0 y0 x1 y1" (pixels of the --size frame) and its match score.
Multi-scale template match of the packshot (with its alpha as mask) on edge maps, restricted to the hint area.
"""
import argparse, pathlib
import cv2, numpy as np

HERE = pathlib.Path(__file__).resolve().parent

ap = argparse.ArgumentParser()
ap.add_argument("scene"); ap.add_argument("product")
ap.add_argument("--hint", nargs=4, type=int)
ap.add_argument("--size", default="1080x1350")
ap.add_argument("--stretch", type=float, nargs=2, default=[0.92, 1.08], help="aspect stretch range")
a = ap.parse_args()
W, H = map(int, a.size.split("x"))
img = cv2.imread(a.scene); img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
pk = cv2.imread(str(HERE / "products" / f"{a.product}-bottle.png"), cv2.IMREAD_UNCHANGED)
ys, xs = np.where(pk[..., 3] > 10); pk = pk[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (3, 3), 0)
x0, y0, x1, y1 = a.hint or (0, 0, W, H)
region = g[y0:y1, x0:x1]
best = (-1, None)
for h in range(int((y1 - y0) * 0.35), int((y1 - y0) * 1.0), 3):
    for st in np.linspace(a.stretch[0], a.stretch[1], 5):
        w = int(round(h * pk.shape[1] / pk.shape[0] * st))
        if w >= region.shape[1] or h >= region.shape[0] or w < 10: continue
        t = cv2.resize(pk, (w, h), interpolation=cv2.INTER_AREA)
        tg = cv2.cvtColor(t[..., :3], cv2.COLOR_BGR2GRAY)
        m = (t[..., 3] > 128).astype(np.uint8) * 255
        r = cv2.matchTemplate(region, tg, cv2.TM_CCORR_NORMED, mask=m)
        r = np.nan_to_num(r, nan=-1, posinf=-1, neginf=-1)
        _, v, _, loc = cv2.minMaxLoc(r)
        # prefer real correlation of structure: also check zero-mean score
        tz = tg.astype(np.float32) - tg[m > 0].mean()
        patch = region[loc[1]:loc[1] + h, loc[0]:loc[0] + w].astype(np.float32)
        pz = patch - patch[m > 0].mean()
        s = float((tz * pz)[m > 0].sum() / (np.sqrt((tz[m > 0] ** 2).sum() * (pz[m > 0] ** 2).sum()) + 1e-6))
        if s > best[0]:
            best = (s, (x0 + loc[0], y0 + loc[1], x0 + loc[0] + w, y0 + loc[1] + h))
print(*best[1], round(best[0], 3))
