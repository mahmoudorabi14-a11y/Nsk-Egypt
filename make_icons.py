#!/usr/bin/env python3
"""Generate the NSK Bearings launcher icons and splash image.

Usage: python scripts/make_icons.py android/app/src/main/res

Run in CI right after `npx cap add android`, so no binary image files need
to be committed to the repository. Requires Pillow.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

BG = (15, 76, 154)        # #0f4c9a  main brand blue
GAP = (10, 58, 122)       # #0a3a7a  darker blue between the rings
WHITE = (255, 255, 255)
BALL = (190, 220, 255)
SS = 1024                 # master canvas size


def bearing(size, bg=None, scale=1.0, gap=GAP):
    """Draw a top-view ball bearing on a transparent (or solid) canvas."""
    big = SS * 2
    img = Image.new("RGBA", (big, big), bg + (255,) if bg else (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = big / 2
    k = big / SS * scale

    def circle(r, fill):
        d.ellipse([c - r * k, c - r * k, c + r * k, c + r * k], fill=fill)

    circle(300, WHITE)    # outer ring
    circle(238, gap)      # raceway
    for i in range(8):    # balls
        a = math.radians(i * 45)
        bx, by = c + 199 * k * math.cos(a), c + 199 * k * math.sin(a)
        r = 40 * k
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=BALL)
    circle(160, WHITE)    # inner ring
    circle(92, gap)       # shaft hole
    return img.resize((size, size), Image.LANCZOS)


def rounded_mask(size, radius_ratio):
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [0, 0, size * 4 - 1, size * 4 - 1], radius=int(size * 4 * radius_ratio), fill=255
    )
    return m.resize((size, size), Image.LANCZOS)


def legacy_icon(size, round_shape):
    img = bearing(size, bg=BG, scale=1.12)
    mask = rounded_mask(size, 0.5 if round_shape else 0.22)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def main(res):
    res = Path(res)
    if not res.is_dir():
        sys.exit(f"res directory not found: {res}")

    densities = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
    for name, f in densities.items():
        d = res / f"mipmap-{name}"
        d.mkdir(parents=True, exist_ok=True)
        legacy_icon(int(48 * f), False).save(d / "ic_launcher.png")
        legacy_icon(int(48 * f), True).save(d / "ic_launcher_round.png")
        # adaptive foreground: 108dp canvas, artwork inside the 66% safe zone
        bearing(int(108 * f), scale=0.95).save(d / "ic_launcher_foreground.png")

    (res / "values").mkdir(parents=True, exist_ok=True)
    (res / "values" / "ic_launcher_background.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        '    <color name="ic_launcher_background">#0F4C9A</color>\n</resources>\n'
    )
    adaptive = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
        '    <background android:drawable="@color/ic_launcher_background"/>\n'
        '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
        '</adaptive-icon>\n'
    )
    v26 = res / "mipmap-anydpi-v26"
    v26.mkdir(parents=True, exist_ok=True)
    (v26 / "ic_launcher.xml").write_text(adaptive)
    (v26 / "ic_launcher_round.xml").write_text(adaptive)

    # Splash: transparent bearing; background colour comes from capacitor.config.json
    splash = bearing(640, scale=1.0, gap=BG)
    replaced = 0
    for p in res.rglob("splash.png"):
        splash.save(p)
        replaced += 1
    print(f"icons written, {replaced} splash image(s) replaced")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "android/app/src/main/res")
