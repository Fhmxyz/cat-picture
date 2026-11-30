#!/usr/bin/env python3
"""Draw the entry picture: a tiny ginger kitten caught mid-yawn in a warm
sunbeam on a windowsill. One hero subject, soft warm palette, no text.

Rendered at 2048x2048 with PIL and downscaled to 1024x1024 for smooth
edges. Fully deterministic: no randomness, no clock, no network.
Run: python3 draw_cat.py  ->  entry_image.png
"""
from PIL import Image, ImageDraw, ImageFilter

S = 2048          # working size
OUT = "entry_image.png"

# ---- palette ------------------------------------------------------------
CREAM_TOP = (255, 244, 224)
CREAM_BOT = (255, 214, 170)
GINGER = (232, 146, 74)
GINGER_DK = (206, 116, 52)
GINGER_LT = (246, 178, 110)
CREAM_FUR = (255, 236, 205)
PINK = (244, 158, 160)
PINK_DK = (226, 120, 128)
WOOD = (176, 124, 74)
WOOD_DK = (146, 98, 56)
EYE_AMBER = (214, 138, 42)
MOUTH_DK = (122, 52, 52)
TONGUE = (238, 130, 138)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(size, top, bot):
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(size[1]):
        c = lerp(top, bot, y / max(1, size[1] - 1))
        for x in range(size[0]):
            px[x, y] = c
    return img


def ellipse(d, box, fill):
    d.ellipse(box, fill=fill)


def main():
    img = vgrad((S, S), CREAM_TOP, CREAM_BOT)
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    # warm halo behind the kitten
    gd.ellipse([S * 0.18, S * 0.10, S * 0.82, S * 0.78], fill=(255, 226, 160, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img = Image.alpha_composite(img.convert("RGBA"), glow)

    d = ImageDraw.Draw(img, "RGBA")

    # ---- sunbeam: soft diagonal shaft from upper left -------------------
    beam = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(S * 0.02, 0), (S * 0.42, 0), (S * 0.78, S), (S * 0.30, S)],
               fill=(255, 250, 205, 70))
    beam = beam.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img, beam)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- dust motes in the beam -----------------------------------------
    for (x, y, r, a) in [(0.30, 0.22, 10, 150), (0.38, 0.34, 7, 130),
                         (0.26, 0.48, 8, 120), (0.44, 0.16, 6, 140),
                         (0.52, 0.30, 5, 110), (0.34, 0.62, 6, 100)]:
        cx, cy = int(x * S), int(y * S)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 240, a))

    # ---- windowsill ------------------------------------------------------
    d.rectangle([0, S * 0.82, S, S], fill=WOOD + (255,))
    d.rectangle([0, S * 0.82, S, S * 0.835], fill=(214, 164, 104, 255))
    for fx in (0.25, 0.55, 0.82):
        x = int(fx * S)
        d.line([x, S * 0.835, x, S], fill=WOOD_DK + (255,), width=5)

    # ---- tail: smooth curl up the right side (overlapping discs) ---------
    tail = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    td = ImageDraw.Draw(tail)
    import math
    pts = []
    for i in range(41):
        t = i / 40
        # gentle S-curve from body up to a curled tip
        x = S * (0.70 + 0.16 * math.sin(t * 1.9) + 0.02 * t)
        y = S * (0.86 - 0.34 * t)
        pts.append((x, y))
    for (x, y) in pts:
        r = 52 - 18 * (pts.index((x, y)) / 40)
        td.ellipse([x - r, y - r, x + r, y + r], fill=GINGER + (255,))
    for (x, y) in pts:
        r = 30 - 10 * (pts.index((x, y)) / 40)
        td.ellipse([x - r, y - r, x + r, y + r], fill=GINGER_LT + (255,))
    for f in (0.45, 0.75):
        x, y = pts[int(f * 40)]
        td.ellipse([x - 30, y - 14, x + 30, y + 14], fill=GINGER_DK + (255,))
    tail = tail.filter(ImageFilter.GaussianBlur(3))
    img = Image.alpha_composite(img, tail)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- body: sitting kitten, big and centred ---------------------------
    # soft ground shadow
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse([S * 0.28, S * 0.84, S * 0.72, S * 0.93], fill=(120, 70, 30, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    img = Image.alpha_composite(img, sh)
    d = ImageDraw.Draw(img, "RGBA")

    # body
    ellipse(d, [S * 0.30, S * 0.60, S * 0.70, S * 0.92], fill=GINGER + (255,))
    # cream chest + belly
    ellipse(d, [S * 0.38, S * 0.66, S * 0.62, S * 0.92], fill=CREAM_FUR + (255,))

    # front paws, tucked together at the sill
    ellipse(d, [S * 0.38, S * 0.84, S * 0.49, S * 0.93], fill=GINGER_LT + (255,))
    ellipse(d, [S * 0.51, S * 0.84, S * 0.62, S * 0.93], fill=GINGER_LT + (255,))
    for x in (0.435, 0.565):
        d.line([S * x, S * 0.885, S * x, S * 0.925], fill=GINGER_DK + (255,), width=6)
    # tiny toe beans
    for x in (0.425, 0.455, 0.545, 0.575):
        d.ellipse([S * x - 9, S * 0.905, S * x + 9, S * 0.925],
                  fill=PINK_DK + (255,))

    # ---- head: big, round, the whole point of the picture ----------------
    cx, cy = S * 0.50, S * 0.44
    hr = S * 0.235
    # ears (behind head)
    d.polygon([(cx - hr * 0.78, cy - hr * 0.55), (cx - hr * 0.95, cy - hr * 1.28),
               (cx - hr * 0.18, cy - hr * 0.92)], fill=GINGER + (255,))
    d.polygon([(cx + hr * 0.78, cy - hr * 0.55), (cx + hr * 0.95, cy - hr * 1.28),
               (cx + hr * 0.18, cy - hr * 0.92)], fill=GINGER + (255,))
    d.polygon([(cx - hr * 0.68, cy - hr * 0.62), (cx - hr * 0.80, cy - hr * 1.08),
               (cx - hr * 0.30, cy - hr * 0.86)], fill=PINK + (255,))
    d.polygon([(cx + hr * 0.68, cy - hr * 0.62), (cx + hr * 0.80, cy - hr * 1.08),
               (cx + hr * 0.30, cy - hr * 0.86)], fill=PINK + (255,))
    # head
    ellipse(d, [cx - hr, cy - hr * 0.92, cx + hr, cy + hr * 0.95], fill=GINGER + (255,))
    # forehead stripes
    for (x0, y0, x1, y1, a0, a1) in [
            (0.44, 0.235, 0.48, 0.30, 250, 290),
            (0.52, 0.235, 0.56, 0.30, 250, 290),
            (0.405, 0.27, 0.44, 0.325, 210, 250),
            (0.56, 0.27, 0.595, 0.325, 290, 330)]:
        d.arc([S * x0, S * y0, S * x1, S * y1], a0, a1,
              fill=GINGER_DK + (255,), width=13)
    # cream muzzle + chin
    ellipse(d, [cx - hr * 0.52, cy + hr * 0.18, cx + hr * 0.52, cy + hr * 0.88],
            fill=CREAM_FUR + (255,))

    # blush (soft, blurred)
    bl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bld = ImageDraw.Draw(bl)
    bld.ellipse([cx - hr * 0.92, cy + hr * 0.28, cx - hr * 0.48, cy + hr * 0.58],
                fill=(244, 150, 150, 110))
    bld.ellipse([cx + hr * 0.48, cy + hr * 0.28, cx + hr * 0.92, cy + hr * 0.58],
                fill=(244, 150, 150, 110))
    bl = bl.filter(ImageFilter.GaussianBlur(22))
    img = Image.alpha_composite(img, bl)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- eyes: left wide open, right half-closed in the yawn ------------
    ex, ey, er = S * 0.135, S * 0.02, S * 0.062
    # left eye (viewer's left)
    lx, ly = cx - ex, cy - ey
    ellipse(d, [lx - er, ly - er, lx + er, ly + er], fill=(255, 255, 255, 255))
    ellipse(d, [lx - er * 0.72, ly - er * 0.72, lx + er * 0.72, ly + er * 0.72],
            fill=EYE_AMBER + (255,))
    ellipse(d, [lx - er * 0.38, ly - er * 0.38, lx + er * 0.38, ly + er * 0.38],
            fill=(40, 26, 18, 255))
    ellipse(d, [lx - er * 0.30, ly - er * 0.52, lx + er * 0.08, ly - er * 0.14],
            fill=(255, 255, 255, 255))
    # right eye: happy half-closed arc (yawn squint)
    rx, ry = cx + ex, cy - ey
    d.arc([rx - er, ry - er * 0.9, rx + er, ry + er * 0.9], 200, 340,
          fill=(90, 55, 30, 255), width=16)
    # tiny lashes on the squint
    for dx in (-0.5, 0.0, 0.5):
        d.line([rx + dx * er, ry + er * 0.28, rx + dx * er * 1.15, ry + er * 0.55],
               fill=(90, 55, 30, 255), width=7)

    # ---- nose + wide yawning mouth ---------------------------------------
    nx, ny = cx, cy + hr * 0.30
    d.polygon([(nx - 34, ny - 12), (nx + 34, ny - 12), (nx, ny + 30)],
              fill=PINK_DK + (255,))
    d.ellipse([nx - 12, ny - 16, nx + 12, ny - 2], fill=(255, 255, 255, 90))
    # open mouth: dark oval, tongue inside
    ellipse(d, [nx - 92, ny + 30, nx + 92, ny + 158], fill=MOUTH_DK + (255,))
    ellipse(d, [nx - 54, ny + 88, nx + 54, ny + 152], fill=TONGUE + (255,))
    d.arc([nx - 92, ny + 30, nx + 92, ny + 158], 180, 360,
          fill=(90, 38, 38, 255), width=8)

    # ---- whiskers ---------------------------------------------------------
    for side in (-1, 1):
        for (dy, tilt) in ((-6, -26), (14, 0), (34, 26)):
            x0 = cx + side * hr * 0.30
            y0 = cy + hr * 0.34 + dy
            d.line([x0, y0, cx + side * hr * 1.02, y0 + tilt],
                   fill=(255, 250, 240, 220), width=6)

    # ---- a small butterfly floating in the sunbeam, upper right ---------
    bx, by = S * 0.80, S * 0.30
    sc = 1.5
    d.ellipse([bx - 52 * sc, by - 46 * sc, bx - 6 * sc, by + 6 * sc],
              fill=(150, 200, 240, 255))
    d.ellipse([bx + 6 * sc, by - 46 * sc, bx + 52 * sc, by + 6 * sc],
              fill=(150, 200, 240, 255))
    d.ellipse([bx - 40 * sc, by + 4 * sc, bx - 6 * sc, by + 40 * sc],
              fill=(120, 180, 230, 255))
    d.ellipse([bx + 6 * sc, by + 4 * sc, bx + 40 * sc, by + 40 * sc],
              fill=(120, 180, 230, 255))
    d.ellipse([bx - 7, by - 34 * sc, bx + 7, by + 34 * sc],
              fill=(70, 60, 60, 255))

    # ---- finish: downscale, save -----------------------------------------
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
