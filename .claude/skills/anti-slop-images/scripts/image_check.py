"""Evidence for an image review: numbers, and a side-by-side sheet. Needs numpy and Pillow.

  python image_check.py numbers IMG [IMG ...] [--refs REF ...] [--key RRGGBB] [--region x0 y0 x1 y1]
  python image_check.py sheet   IMG --refs REF [REF ...] --out review.png

numbers  All scales run 0-100. With --refs, every value outside the references' own range is marked.
         --key drops a flat cut-out colour (e.g. FF00FF). --region measures part of IMG, as 0-1 fractions.
sheet    Each picture in a column: same height, 64 px thumbnail (shown at 2x), blurred, greyscale. OURS comes first.
Numbers are evidence, never a verdict.
"""
import argparse
import glob
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HELP = {
    "saturation": "average colour strength",
    "vivid%": "strong and bright pixels",
    "brightness": "average brightness",
    "near_black%": "almost black pixels",
    "dark_neon%": "dark but very saturated pixels",
    "hue_peaks": "main colour families",
    "detail%": "pixels on an edge",
    "calm%": "blocks with almost no detail",
}


def expand(paths):
    """Windows shells don't expand *.png, so do it here."""
    out = []
    for p in paths:
        out += (sorted(glob.glob(p)) or [p]) if any(c in p for c in "*?") else [p]
    return out


def load(path):
    try:
        return Image.open(path).convert("RGBA")
    except OSError as e:
        sys.exit(f"cannot open {path}: {e}")


def measure(path, key=None, region=None):
    im = load(path)
    if region:
        w, h = im.size
        x0, y0, x1, y1 = region
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    if im.width > 960:
        im = im.resize((960, max(1, round(im.height * 960 / im.width))), Image.LANCZOS)
    a = np.asarray(im).astype(float)
    mask = a[..., 3] > 200
    if key:
        k = np.array([int(key[i:i + 2], 16) for i in (0, 2, 4)], float)
        mask &= np.abs(a[..., :3] - k).sum(-1) > 90
    # leave out the picture's own cut-out edge
    inner = np.asarray(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.MinFilter(5))) > 0
    inner[[0, -1], :] = False
    inner[:, [0, -1]] = False
    if not inner.any():
        sys.exit(f"nothing to measure in {path}")
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    H, S, V = hsv[..., 0][mask] * 360 / 255, hsv[..., 1][mask] / 2.55, hsv[..., 2][mask] / 2.55
    coloured = (S > 25) & (V > 25)
    peaks = 0
    if coloured.mean() > .01:
        p = np.histogram(H[coloured], bins=36, range=(0, 360))[0].astype(float)
        p /= p.sum()
        sm = (np.roll(p, 1) + 2 * p + np.roll(p, -1)) / 4
        peaks = int(((sm >= .03) & (sm >= np.roll(sm, 1)) & (sm > np.roll(sm, -1))).sum())
    edge = np.asarray(im.convert("L").filter(ImageFilter.FIND_EDGES)).astype(float) > 40
    b, blocks = 16, []
    for y in range(0, edge.shape[0] - b + 1, b):
        for x in range(0, edge.shape[1] - b + 1, b):
            if inner[y:y + b, x:x + b].all():
                blocks.append(edge[y:y + b, x:x + b].mean() < .03)
    return {
        "saturation": S.mean(), "vivid%": ((S > 70) & (V > 50)).mean() * 100, "brightness": V.mean(),
        "near_black%": (V < 15).mean() * 100, "dark_neon%": ((S > 60) & (V < 40)).mean() * 100,
        "hue_peaks": peaks, "detail%": edge[inner].mean() * 100,
        "calm%": np.mean(blocks) * 100 if blocks else float("nan"),
    }


def numbers(a):
    refs = [measure(r, a.key) for r in expand(a.refs)]
    for path in expand(a.images):
        m = measure(path, a.key, a.region)
        print(f"\n{path}")
        for k, v in m.items():
            line = f"  {k:<12}{v:7.1f}  {HELP[k]}"
            if refs:
                vals = [r[k] for r in refs if r[k] == r[k]]
                if vals:
                    lo, hi = min(vals), max(vals)
                    # small margin so rounding is not reported as a difference
                    pad = .5 if k == "hue_peaks" else max(2, (hi - lo) * .1)
                    flag = "  << ABOVE refs" if v > hi + pad else "  << BELOW refs" if v < lo - pad else ""
                    line += f"  | refs {lo:.1f}-{hi:.1f}{flag}"
            print(line)
    if refs and len(refs) < 3:
        print("\nnote: fewer than 3 references, so the range means little")


def sheet(a):
    if len(a.images) != 1 or not a.refs:
        sys.exit("sheet needs one image and at least one --refs picture")
    H, pad, head, bg = 420, 16, 24, (58, 58, 62)
    cols = []
    for i, p in enumerate(expand(a.images) + expand(a.refs)):
        im = load(p)
        flat = Image.new("RGBA", im.size, bg + (255,))
        flat.alpha_composite(im)
        im = flat.convert("RGB")
        big = im.resize((max(1, round(im.width * H / im.height)), H), Image.LANCZOS)
        thumb = im.resize((max(1, round(im.width * 64 / im.height)), 64), Image.LANCZOS)
        thumb = thumb.resize((thumb.width * 2, 128), Image.NEAREST)
        half = big.resize((max(1, big.width // 2), H // 2), Image.LANCZOS)
        cols.append(("OURS" if i == 0 else f"REF {i}", [big, thumb, half.filter(ImageFilter.GaussianBlur(7)), half.convert("L").convert("RGB")]))
    W = sum(max(r.width for r in rows) + pad for _, rows in cols) + pad
    T = head + sum(r.height + pad for r in cols[0][1]) + pad
    out = Image.new("RGB", (W, T), bg)
    d, x = ImageDraw.Draw(out), pad
    for name, rows in cols:
        d.text((x, 6), name, fill="white")
        y = head
        for r in rows:
            out.paste(r, (x, y))
            y += r.height + pad
        x += max(r.width for r in rows) + pad
    out.save(a.out)
    print("saved", a.out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["numbers", "sheet"])
    ap.add_argument("images", nargs="+")
    ap.add_argument("--refs", nargs="+", default=[])
    ap.add_argument("--key")
    ap.add_argument("--region", nargs=4, type=float)
    ap.add_argument("--out", default="review.png")
    a = ap.parse_args()
    if a.key:
        a.key = a.key.lstrip("#")
        if len(a.key) != 6 or any(c not in "0123456789abcdefABCDEF" for c in a.key):
            sys.exit("--key must be six hex digits, e.g. FF00FF")
    numbers(a) if a.mode == "numbers" else sheet(a)
