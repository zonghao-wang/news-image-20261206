#!/usr/bin/env python3
"""Build the Dec 6, 2026 news-image contest entry.

Composes five original AI-generated panels into a single 1024x1024
editorial front page (dark navy, masthead, hero + 2x2 grid) and writes
entry.png next to this script. Deterministic: fixed layout, fixed
fonts, no timestamps, no randomness, no network.

Layout (1024x1024, all px):
  masthead 0..112, hero 124..496, grid rows 508..750 and 762..1008,
  16px outer margins, 12px gutters.
"""

import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
PANELS_DIR = os.path.join(BASE, "panels")
OUT = os.path.join(BASE, "entry.png")

W, H = 1024, 1024
NAVY = (11, 29, 51)
BAR = (8, 22, 40)
WHITE = (255, 255, 255)
MUTED = (176, 190, 205)
GOLD = (201, 162, 39)
OUTLINE = (4, 14, 28)

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# (panel file, headline, source line)
PANELS = [
    ("media-generation-panel-hero-fort-hood-0-82de629c-9bc4-4690-8453-200fcb04ba7f.webp",
     "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
     "Al Jazeera  ·  CNN  ·  WSJ"),
    ("media-generation-panel-pakistan-mine-0-d2a599c1-448b-4f12-a236-693d8ae8a8a6.webp",
     "EIGHT KILLED IN PAKISTAN MINE ATTACK",
     "Al Jazeera  ·  CNN  ·  Arab News"),
    ("media-generation-panel-f16-strait-0-b9e94cb9-ac82-475e-bc18-62a3eceb7d73.webp",
     "US PROBES FRIENDLY FIRE IN F-16 LOSS",
     "CNN  ·  WSJ  ·  AP"),
    ("media-generation-panel-fujian-tunnel-0-b8d72e86-bb95-4e21-8f4b-127a80040571.webp",
     "TUNNEL FIRE KILLS 26 IN FUJIAN",
     "Al Jazeera  ·  Xinhua  ·  Arab News (AFP)"),
    ("media-generation-panel-mi6-doha-0-d5f7458d-64f6-4436-ab42-b6b20f55d034.webp",
     "MI6: 600,000 RUSSIAN TROOPS KILLED",
     "CNN  ·  The Straits Times  ·  AP"),
]


def font(size):
    return ImageFont.truetype(FONT_BOLD, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using the real font metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def line_height(draw, text, fnt):
    """Exact rendered line height from the font bounding box."""
    bbox = draw.textbbox((0, 0), text, font=fnt)
    return bbox[3] - bbox[1]


def draw_panel(canvas, idx, x, y, w, h, bar_h, head_size, src_size):
    fname, headline, source = PANELS[idx]
    img = Image.open(os.path.join(PANELS_DIR, fname)).convert("RGB")
    img = ImageOps.fit(img, (w, h), Image.LANCZOS)
    canvas.paste(img, (x, y))
    draw = ImageDraw.Draw(canvas)
    # Caption bar with a gold rule on top and a dark outline.
    draw.rectangle([x, y + h - bar_h, x + w, y + h], fill=BAR)
    draw.line([x, y + h - bar_h, x + w, y + h - bar_h], fill=GOLD, width=2)
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=OUTLINE, width=1)

    pad = 12
    max_w = w - 2 * pad
    hf = font(head_size)
    sf = font(src_size)
    lines = wrap(draw, headline, hf, max_w)
    head_lh = line_height(draw, headline, hf)
    src_lh = line_height(draw, source, sf)
    gap = 5
    block_h = len(lines) * (head_lh + 2) + gap + src_lh
    ty = y + h - bar_h + (bar_h - block_h) // 2
    for line in lines:
        draw.text((x + pad, ty), line, font=hf, fill=WHITE)
        ty += head_lh + 2
    draw.text((x + pad, ty + gap - 2), source, font=sf, fill=MUTED)


def main():
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)

    # Masthead: title over date line, gold rule beneath.
    title_f = font(56)
    date_f = font(26)
    title = "THE WORLD TODAY"
    date = "SUNDAY \u00b7 6 DECEMBER 2026"
    tw = draw.textlength(title, font=title_f)
    draw.text(((W - tw) / 2, 12), title, font=title_f, fill=WHITE)
    dw = draw.textlength(date, font=date_f)
    draw.text(((W - dw) / 2, 74), date, font=date_f, fill=MUTED)
    draw.line([16, 112, W - 16, 112], fill=GOLD, width=3)

    margin = 16
    gutter = 12
    hero_y = 124
    hero_h = 372
    hero_w = W - 2 * margin
    draw_panel(canvas, 0, margin, hero_y, hero_w, hero_h, 64, 30, 15)

    grid_y = hero_y + hero_h + gutter
    cell_w = (hero_w - gutter) // 2
    cell_h = (H - margin - grid_y - gutter) // 2
    positions = [
        (margin, grid_y),
        (margin + cell_w + gutter, grid_y),
        (margin, grid_y + cell_h + gutter),
        (margin + cell_w + gutter, grid_y + cell_h + gutter),
    ]
    for i, (cx, cy) in enumerate(positions, start=1):
        draw_panel(canvas, i, cx, cy, cell_w, cell_h, 58, 21, 14)

    canvas.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
