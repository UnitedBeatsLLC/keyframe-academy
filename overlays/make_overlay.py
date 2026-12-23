#!/usr/bin/env python3
"""Keyframe Academy overlay renderer — Obsidian Prism templates.

Renders one overlay PNG per call from a named template plus slot text.
Style law (Obsidian Prism): black glossy glass panels, rainbow edges
(bright neon sweep), white text with a hard legibility constraint,
brass/gold house accent, MONOSPACE for stamps and labels.

Usage:
  python3 make_overlay.py title-card -o out.png --title "Fix the Thing" \
      --subtitle "A Keyframe Academy lesson" --stamp "2026-12-23"
  python3 make_overlay.py lower-third -o out.png --speaker "BOBBI" \
      --topic "Reading the error message"
  python3 make_overlay.py callout -o out.png --heading "Look here" \
      --line "First line" --line "Second line"
  python3 make_overlay.py chapter-marker -o out.png --chapter "CHAPTER 2" \
      --title "The fix"
  python3 make_overlay.py end-card -o out.png --next "Next: Wiring it up" \
      --stamp "2026-12-23"

title-card / chapter-marker / end-card are full frames (1920x1080) on
the Prism backdrop; lower-third and callout are transparent PNGs meant
to be composited over keyframes. Slot geometry lives in
overlay-manifest.json.
"""

import argparse
import colorsys
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
GLASS = (10, 10, 18, 235)
GLASS_SOFT = (10, 10, 18, 205)
WHITE = (245, 245, 250, 255)
MUTED = (178, 182, 196, 255)
BRASS = (212, 175, 55, 255)
BACKDROP = (4, 4, 8, 255)

FONT_CANDIDATES = {
    "sans-bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ],
    "mono": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "C:/Windows/Fonts/consola.ttf",
    ],
    "mono-bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "C:/Windows/Fonts/consolab.ttf",
    ],
}


def font(role, size):
    for path in FONT_CANDIDATES[role]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def rainbow(size):
    """Diagonal hue sweep, built small and upscaled (fast, smooth)."""
    small = Image.new("RGB", (256, 256))
    px = small.load()
    for y in range(256):
        for x in range(256):
            hue = ((x + y) / 512.0) % 1.0
            r, g, b = colorsys.hsv_to_rgb(hue, 0.85, 1.0)
            px[x, y] = (int(r * 255), int(g * 255), int(b * 255))
    return small.resize(size, Image.BICUBIC).convert("RGBA")


def rounded_mask(size, box, radius):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle(box, radius=radius, fill=255)
    return m


def glass_panel(img, box, radius=36, border=5, fill=GLASS):
    """Composite a glass panel with a rainbow edge ring onto img."""
    x0, y0, x1, y1 = box
    outer = rounded_mask(img.size, box, radius)
    panel = Image.new("RGBA", img.size, (0, 0, 0, 0))
    panel.paste(Image.new("RGBA", img.size, fill), (0, 0), outer)
    img.alpha_composite(panel)
    inner_box = (x0 + border, y0 + border, x1 - border, y1 - border)
    inner = rounded_mask(img.size, inner_box, max(radius - border, 1))
    ring = outer.copy()
    ring.paste(0, (0, 0), inner)
    grad_full = Image.new("RGBA", img.size, (0, 0, 0, 0))
    grad_full.paste(rainbow((x1 - x0, y1 - y0)), (x0, y0))
    ring_img = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ring_img.paste(grad_full, (0, 0), ring)
    img.alpha_composite(ring_img)
    return img


def backdrop():
    img = Image.new("RGBA", (W, H), BACKDROP)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 700, H // 2 - 420, W // 2 + 700, H // 2 + 420],
               fill=(38, 30, 70, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(180))
    img.alpha_composite(glow)
    return img


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def title_card(a):
    img = backdrop()
    glass_panel(img, (260, 220, 1660, 860))
    d = ImageDraw.Draw(img)
    centered(d, W // 2, 296, "KEYFRAME ACADEMY", font("mono-bold", 40), BRASS)
    y = 412
    for line in wrap(d, a.title, font("sans-bold", 92), 1240)[:2]:
        y = centered(d, W // 2, y, line, font("sans-bold", 92), WHITE) + 10
    if a.subtitle:
        centered(d, W // 2, y + 24, a.subtitle, font("sans", 44), MUTED)
    if a.stamp:
        centered(d, W // 2, 772, a.stamp, font("mono", 34), MUTED)
    return img


def lower_third(a):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glass_panel(img, (70, 820, 1250, 1010), radius=28, fill=GLASS_SOFT)
    d = ImageDraw.Draw(img)
    d.text((120, 848), a.speaker, font=font("sans-bold", 54), fill=WHITE)
    if a.topic:
        d.text((122, 922), a.topic, font=font("sans", 38), fill=MUTED)
    d.rectangle([70, 820, 82, 1010], fill=BRASS)
    return img


def callout(a):
    cw, ch = 880, 520
    img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    glass_panel(img, (6, 6, cw - 6, ch - 6), radius=30, fill=GLASS)
    d = ImageDraw.Draw(img)
    d.text((48, 40), a.heading.upper(), font=font("mono-bold", 36), fill=BRASS)
    y = 108
    lines = a.line if a.line else ["Callout body line"]
    for raw in lines[:6]:
        for line in wrap(d, raw, font("sans", 40), cw - 110):
            d.text((48, y), line, font=font("sans", 40), fill=WHITE)
            y += 56
        y += 8
    return img


def chapter_marker(a):
    img = backdrop()
    d = ImageDraw.Draw(img)
    centered(d, W // 2, 400, a.chapter.upper(), font("mono-bold", 44), BRASS)
    y = 500
    for line in wrap(d, a.title, font("sans-bold", 96), 1400)[:2]:
        y = centered(d, W // 2, y, line, font("sans-bold", 96), WHITE) + 10
    return img


def end_card(a):
    img = backdrop()
    glass_panel(img, (310, 240, 1610, 840))
    d = ImageDraw.Draw(img)
    centered(d, W // 2, 330, "KEYFRAME ACADEMY", font("mono-bold", 40), BRASS)
    if a.next:
        y = 470
        for line in wrap(d, a.next, font("sans-bold", 64), 1180)[:2]:
            y = centered(d, W // 2, y, line, font("sans-bold", 64), WHITE) + 8
    centered(d, W // 2, 690, "Made by Bobbi", font("sans", 40), MUTED)
    if a.stamp:
        centered(d, W // 2, 756, a.stamp, font("mono", 32), MUTED)
    return img


def main():
    p = argparse.ArgumentParser(description="Keyframe Academy overlay renderer")
    p.add_argument("template", choices=[
        "title-card", "lower-third", "callout", "chapter-marker", "end-card"])
    p.add_argument("-o", "--out", required=True)
    p.add_argument("--title", default="LESSON TITLE")
    p.add_argument("--subtitle", default="")
    p.add_argument("--stamp", default="")
    p.add_argument("--speaker", default="BOBBI")
    p.add_argument("--topic", default="")
    p.add_argument("--heading", default="NOTE")
    p.add_argument("--line", action="append", default=[])
    p.add_argument("--chapter", default="CHAPTER 1")
    p.add_argument("--next", default="")
    a = p.parse_args()

    builders = {
        "title-card": title_card,
        "lower-third": lower_third,
        "callout": callout,
        "chapter-marker": chapter_marker,
        "end-card": end_card,
    }
    img = builders[a.template](a)
    img.save(a.out)
    print(f"wrote {a.out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
