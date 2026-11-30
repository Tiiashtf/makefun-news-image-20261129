#!/usr/bin/env python3
"""draw.py — news-image-20261129: draws the newspaper front page summing up
the world news of Sunday 29 November 2026 and writes it to /output/entry.png.

Run locally to regenerate entry.png (needs Pillow and the DejaVu fonts).
The entry program itself is main.py, which only copies entry.png: the grader
runs main.py in a minimal Python image with no Pillow and no system fonts.

Fully deterministic: no network, no randomness, no external assets.
Every story below was reported on 29 November 2026 (events that happened
or were first reported that day, in any time zone).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (18, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
GREY = (90, 88, 84)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, color, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def tag(draw, x, y, label, color):
    f = SANS_B(15)
    w = draw.textlength(label, font=f) + 16
    draw.rounded_rectangle([x, y, x + w, y + 24], radius=4, fill=color)
    draw.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- scenes
def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 12, 48))  # Spanish red
    d.rectangle([x, y, x + w, y + h // 2], fill=(255, 196, 0))  # yellow band
    # ballot box
    bx, by, bw, bh = x + w // 2 - 70, y + h - 95, 140, 78
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([bx - 12, by - 14, bx + bw + 12, by], fill=(30, 30, 34))
    d.rectangle([bx + 45, by - 8, bx + bw - 45, by - 2], fill=(247, 243, 234))
    # ballot paper going in
    d.polygon([(bx + 55, by - 62), (bx + 105, by - 62), (bx + 95, by - 10), (bx + 65, by - 10)],
              fill=(255, 255, 255), outline=INK)
    d.text((bx + 66, by - 52), "✓", font=SANS_B(22), fill=RED)
    # raised hands / voters
    for i, cx in enumerate((x + 40, x + 105, x + w - 105, x + w - 40)):
        d.ellipse([cx - 12, y + h - 42, cx + 12, y + h - 18], fill=(30, 30, 34))
        d.rectangle([cx - 4, y + h - 66, cx + 4, y + h - 40], fill=(30, 30, 34))


def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 42, 84))  # night sky
    # city skyline
    for i, (sx, sw, sh) in enumerate(((0, 60, 46), (62, 44, 66), (110, 70, 38), (184, 52, 58),
                                      (240, 58, 44), (302, 66, 62), (372, 54, 40), (430, 50, 52))):
        d.rectangle([x + sx, y + h - sh, x + sx + sw, y + h], fill=(12, 18, 38))
        for wy in range(y + h - sh + 8, y + h - 6, 14):
            d.rectangle([x + sx + 8, wy, x + sx + 16, wy + 7], fill=(255, 196, 0))
    # explosions
    for ex, ey, r in ((120, 40, 26), (300, 28, 32), (420, 52, 22)):
        for rr, col in ((r, (255, 120, 0)), (int(r * 0.6), (255, 200, 40)), (int(r * 0.3), (255, 240, 160))):
            d.ellipse([x + ex - rr, y + ey - rr, x + ex + rr, y + ey + rr], fill=col)
    # drones
    for dx, dy in ((80, 70), (210, 90), (360, 60), (450, 96)):
        d.ellipse([x + dx - 5, y + dy - 5, x + dx + 5, y + dy + 5], fill=(220, 220, 220))
        d.line([x + dx - 14, y + dy, x + dx + 14, y + dy], fill=(220, 220, 220), width=3)
        d.line([x + dx, y + dy - 10, x + dx, y + dy + 10], fill=(220, 220, 220), width=2)


def scene_gulf(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 138))  # desert dusk
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(176, 120, 60))
    # sea / port silhouette
    d.rectangle([x, y + h - 52, x + w, y + h - 34], fill=(38, 84, 124))
    # missile arcs
    for sx, ex, apex in ((30, 200, 30), (150, 330, 22), (280, 430, 34)):
        pts = []
        for t in range(0, 21):
            u = t / 20
            px = x + sx + (ex - sx) * u
            py = y + h - 52 - apex * 4 * u * (1 - u) - 4
            pts.append((px, py))
        d.line(pts, fill=(178, 34, 34), width=4)
        d.ellipse([x + ex - 6, y + h - 62, x + ex + 6, y + h - 50], fill=(255, 120, 0))
    # interceptor burst
    d.ellipse([x + 240 - 18, y + 26, x + 240 + 18, y + 62], fill=(255, 240, 160))
    d.ellipse([x + 240 - 9, y + 35, x + 240 + 9, y + 53], fill=(255, 255, 255))


def scene_afghan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 132, 150))  # grey sky
    # school building
    d.rectangle([x + 60, y + 70, x + w - 60, y + h], fill=(214, 196, 160))
    d.rectangle([x + 60, y + 58, x + w - 60, y + 70], fill=(140, 60, 40))
    for wx in range(x + 84, x + w - 100, 56):
        d.rectangle([wx, y + 92, wx + 34, y + 128], fill=(60, 70, 90))
    d.rectangle([x + w // 2 - 22, y + h - 52, x + w // 2 + 22, y + h], fill=(80, 50, 40))
    # blast cloud
    for cx, cy, r, col in ((x + 120, y + 52, 30, (90, 90, 90)), (x + 170, y + 36, 38, (70, 70, 70)),
                           (x + 220, y + 56, 26, (110, 110, 110))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([x + 160, y + 22, x + 200, y + 62], fill=(255, 150, 30))


def scene_falklands(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 90, 130))  # sea
    for wy in (y + h - 26, y + h - 52):
        for wx in range(x, x + w, 44):
            d.arc([wx, wy, wx + 40, wy + 14], 180, 360, fill=(180, 220, 240), width=3)
    # oil rig
    rx = x + w // 2
    d.polygon([(rx - 90, y + h - 30), (rx - 60, y + 26), (rx + 60, y + 26), (rx + 90, y + h - 30)],
              outline=(240, 240, 240), width=4)
    d.line([rx - 75, y + 60, rx + 75, y + 60], fill=(240, 240, 240), width=3)
    d.line([rx - 60, y + 95, rx + 60, y + 95], fill=(240, 240, 240), width=3)
    d.rectangle([rx - 70, y + 14, rx + 70, y + 28], fill=(240, 240, 240))
    d.rectangle([rx - 8, y - 6, rx + 8, y + 16], fill=(255, 120, 0))  # flare stack
    d.ellipse([rx - 16, y - 16, rx + 16, y + 8], fill=(255, 170, 40))
    # gavel of the court: small scales
    d.line([x + 36, y + 34, x + 36, y + 78], fill=(255, 255, 255), width=3)
    d.line([x + 14, y + 40, x + 58, y + 40], fill=(255, 255, 255), width=3)
    d.arc([x + 8, y + 40, x + 30, y + 66], 0, 180, fill=(255, 255, 255), width=3)
    d.arc([x + 42, y + 40, x + 64, y + 66], 0, 180, fill=(255, 255, 255), width=3)


def scene_cop(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 208, 190))  # pale green
    # globe
    cx, cy, r = x + w // 2, y + h // 2 + 4, 58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 130, 200))
    d.ellipse([cx - r + 14, cy - r + 10, cx - r + 52, cy - r + 40], fill=(80, 170, 90))
    d.ellipse([cx + 6, cy + 8, cx + 44, cy + 44], fill=(80, 170, 90))
    d.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=INK, width=3)
    # thermometer
    tx = x + w - 56
    d.rounded_rectangle([tx, y + 18, tx + 18, y + h - 30], radius=9, fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([tx - 6, y + h - 48, tx + 24, y + h - 18], fill=RED, outline=INK, width=2)
    d.rectangle([tx + 6, y + 34, tx + 12, y + h - 34], fill=RED)
    # sun
    d.ellipse([x + 26, y + 20, x + 62, y + 56], fill=(255, 196, 0))


def scene_crete(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 110, 160))  # sea
    for wy in (y + 30, y + h - 20):
        for wx in range(x, x + w, 40):
            d.arc([wx, wy, wx + 36, wy + 12], 180, 360, fill=(170, 215, 240), width=3)
    # boat
    bx, by = x + w // 2 - 110, y + h - 40
    d.polygon([(bx, by), (bx + 220, by), (bx + 190, by + 34), (bx + 30, by + 34)], fill=(150, 70, 40))
    d.rectangle([bx + 60, by - 26, bx + 160, by], fill=(214, 196, 160))
    for px in range(bx + 30, bx + 200, 28):
        d.ellipse([px, by - 40, px + 14, by - 28], fill=(30, 30, 34))
    # lifebuoy
    d.ellipse([x + 26, y + h - 46, x + 62, y + h - 10], outline=(255, 255, 255), width=7)
    d.ellipse([x + 38, y + h - 34, x + 50, y + h - 22], outline=RED, width=4)


# ---------------------------------------------------------------- build
def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((W // 2, 10), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 66), "SUNDAY  29  NOVEMBER  2026", font=SANS_B(30), fill=GOLD, anchor="ma")
    d.text((W // 2, 100), "One day's news — every region, every field", font=SERIF(15),
           fill=(200, 205, 220), anchor="ma")
    d.line([24, 122, W - 24, 122], fill=INK, width=2)

    # ---- lead story: Spain election
    lx, ly, lw, lh = 24, 130, 976, 182
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=(255, 255, 255), outline=INK, width=2)
    scene_spain(d, lx + 2, ly + 2, 330, lh - 4)
    tx = lx + 352
    tag(d, tx, ly + 14, "EUROPE · POLITICS", RED)
    y = text_block(d, tx, ly + 44,
                   wrap(d, "SPAIN VOTES IN SNAP ELECTION", SERIF_B(31), lw - 372), SERIF_B(31), INK)
    text_block(d, tx, y + 6,
               wrap(d, "Record turnout as Sánchez's future hangs in the balance — "
                       "the far right eyes its strongest result yet. Turnout highest in 40 years.",
                    SANS(20), lw - 372), SANS(20), (50, 50, 54))

    # ---- grid panels
    panels = [
        ("UKRAINE · WAR", (28, 42, 84), scene_ukraine,
         "RECORD DRONE BATTLE OVER UKRAINE",
         "Russia says it downed 1,200+ drones in a night; at least 10 civilians killed as strikes hit cities."),
        ("GULF · ESCALATION", (140, 60, 40), scene_gulf,
         "GULF WAR SPILLS TOWARD RIYADH",
         "Houthi missiles rain on Saudi Arabia; Riyadh's coalition intercepts them and Pakistan sends troops."),
        ("ASIA · TRAGEDY", (90, 90, 90), scene_afghan,
         "SCHOOL BLAST KILLS 10 CHILDREN",
         "An explosion near a school in Kunar, Afghanistan, kills 10 pupils and wounds more than 110."),
        ("SOUTH ATLANTIC · LAW", (24, 90, 130), scene_falklands,
         "COURT BACKS FALKLANDS OIL DRILLING",
         "Tribunal votes 18–3 against Argentina's bid to halt UK-licensed drilling at the Sea Lion field."),
        ("CLIMATE · COP31", (40, 120, 80), scene_cop,
         "CLIMATE TALKS END WITHOUT A WORD ON FOSSIL FUELS",
         "COP31's final text never mentions fossil fuels — Denmark, Vanuatu and Tuvalu launch their own exits."),
        ("EUROPE · MIGRATION", (36, 110, 160), scene_crete,
         "2,000 MIGRANTS REACH CRETE IN TWO DAYS",
         "Greek rescuers save over 1,000 people at sea as boats keep arriving on the island's shores."),
    ]
    pw, ph, gap = 482, 196, 10
    for i, (label, col, scene, head, cap) in enumerate(panels):
        px = 24 + (i % 2) * (pw + gap)
        py = 322 + (i // 2) * (ph + gap)
        d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255), outline=INK, width=2)
        scene(d, px + 2, py + 2, pw - 4, 80)
        tag(d, px + 12, py + 88, label, col)
        y = text_block(d, px + 12, py + 116,
                       wrap(d, head, SERIF_B(19), pw - 24), SERIF_B(19), INK, leading=22)
        text_block(d, px + 12, y + 2,
                   wrap(d, cap, SANS(15), pw - 24), SANS(15), (50, 50, 54), leading=17)

    # ---- footer: also today
    fy = 940
    d.rectangle([24, fy, W - 24, 1010], fill=NAVY)
    d.text((40, fy + 8), "ALSO TODAY", font=SANS_B(17), fill=GOLD)
    text_block(d, 40, fy + 30,
               wrap(d, "Taiwan votes in local elections as China watches  •  Myanmar airstrikes kill at least 70  •  "
                       "Sudan drone attacks kill 14  •  Italy reach the Davis Cup final  •  Netanyahu offers a "
                       "rotation premiership deal  •  5.0 quake shakes Los Angeles",
                    SANS(15), W - 80), SANS(15), (235, 238, 245), leading=19)

    img.save(path, "PNG", optimize=True)
    return img


def main():
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    for name in os.listdir(outdir):
        p = os.path.join(outdir, name)
        if os.path.isfile(p):
            os.remove(p)
    build(os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
