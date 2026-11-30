#!/usr/bin/env python3
"""Draw 'THE WORLD TODAY — Sunday 29 November 2026' as one 1024x1024 PNG.
Pure PIL, deterministic: no randomness, no network, no timestamps."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (18, 18, 18)
RED = (178, 34, 44)
BLUE = (28, 62, 120)
GREY = (92, 92, 92)
CARD = (255, 253, 247)
LINE = (40, 40, 40)

FD = "/usr/share/fonts/truetype/dejavu/"
def f(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS_O = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=INK)
text(W//2, 16, "THE WORLD TODAY", f(SERIF_B, 62), fill=(250, 248, 240), anchor="ma")
d.rectangle([0, 118, W, 158], fill=RED)
text(W//2, 126, "SUNDAY  ·  29 NOVEMBER 2026  ·  THE DAY IN ONE IMAGE", f(SANS_B, 24), fill=(255, 255, 255), anchor="ma")

# ---------- lead story ----------
LY = 172
d.rectangle([24, LY, W-24, LY+262], fill=CARD, outline=LINE, width=2)
text(44, LY+14, "MADRID · SPAIN — ELECTION", f(SANS_B, 21), fill=RED)
text(44, LY+44, "Spain swings right:", f(SERIF_B, 43))
text(44, LY+94, "PP + Vox win a majority", f(SERIF_B, 43))
lead = ("Sánchez concedes defeat, ending eight years in power, as the "
        "conservative People's Party and Vox take Sunday's snap election.")
yy = LY + 150
for ln in wrap(lead, f(SANS, 22), 600):
    text(44, yy, ln, f(SANS, 22)); yy += 29
# lead illustration: ballot box with Spain colours
bx, by = 700, LY + 42
d.rectangle([bx, by+70, bx+250, by+190], fill=(240, 238, 230), outline=INK, width=4)
d.rectangle([bx, by+70, bx+250, by+110], fill=RED)
d.rectangle([bx, by+110, bx+250, by+150], fill=(244, 196, 48))
d.rectangle([bx, by+150, bx+250, by+190], fill=RED)
d.rectangle([bx+95, by+58, bx+155, by+70], fill=INK)
d.polygon([(bx+70, by+64), (bx+118, by-6), (bx+150, by+2), (bx+102, by+72)], fill=(255, 255, 255), outline=INK)
d.line([bx+84, by+34, bx+98, by+50, bx+132, by+8], fill=RED, width=7)

# ---------- story grid ----------
stories = [
    ("KYIV · UKRAINE — WAR", "Record drone night",
     "Russia says it downed 1,246 drones overnight; strikes kill 10+. Zelenskyy ready to cease fire on current lines.", "drone"),
    ("JEDDAH · SAUDI ARABIA", "Pakistan sends troops",
     "Troops deploy to Saudi Arabia under a defence pact after Houthi attacks on Jeddah and Ras Isa.", "shield"),
    ("STRAIT OF HORMUZ · IRAN", "Tankers hit mines",
     "Iran: two tankers struck mines in Hormuz amid the US blockade. SpaceX denies the Starlink report.", "ship"),
    ("JERUSALEM · ISRAEL", "Unity talks collapse",
     "Eisenkot ends unity talks with Netanyahu; Israel OKs a pilot Gaza stabilisation force.", "dove"),
    ("BERN · SWITZERLAND", "Arms exports eased",
     "Swiss voters back loosening arms-export curbs — a shift for neutral Switzerland.", "cross"),
    ("GENEVA · HEALTH — WHO", "Measles deaths: record low",
     "WHO: global measles deaths have fallen to a historic low, as immunisation gains hold.", "cross_med"),
    ("KAMCHATKA · RUSSIA", "6.2 quake strikes",
     "A magnitude 6.2 earthquake hits Russia's Kamchatka Peninsula, in the far east.", "quake"),
    ("WASHINGTON · USA", "Thanksgiving rush home",
     "3M+ flyers due on the Sunday peak amid weather delays; Congress faces a Dec 11 funding deadline.", "plane"),
    ("VALENCIA · SPORT", "Márquez bows out",
     "Márquez ends his MotoGP career 2nd in Valencia; Brentford stun Man United 4–0.", "flag"),
]

def icon(kind, x, y):
    c = BLUE
    if kind == "drone":
        for dx, dy in [(0,0),(44,0),(0,30),(44,30)]:
            d.ellipse([x+dx, y+dy, x+dx+16, y+dy+10], outline=c, width=3)
        d.rectangle([x+18, y+12, x+40, y+34], fill=c)
    elif kind == "shield":
        d.polygon([(x+28, y), (x+56, y+8), (x+56, y+30), (x+28, y+52), (x, y+30), (x, y+8)], outline=c, width=4)
        d.line([x+16, y+26, x+25, y+35, x+42, y+16], fill=RED, width=5)
    elif kind == "ship":
        d.polygon([(x+4, y+34), (x+52, y+34), (x+44, y+48), (x+12, y+48)], fill=c)
        d.rectangle([x+22, y+12, x+36, y+34], outline=c, width=3)
        d.line([x+6, y+54, x+50, y+54], fill=c, width=3)
    elif kind == "dove":
        d.arc([x+4, y+8, x+52, y+48], 200, 40, fill=c, width=4)
        d.polygon([(x+44, y+10), (x+58, y+16), (x+44, y+22)], fill=c)
        d.line([x+20, y+40, x+44, y+52], fill=RED, width=3)
    elif kind == "cross":
        d.rectangle([x+20, y+4, x+36, y+52], fill=RED)
        d.rectangle([x+4, y+20, x+52, y+36], fill=RED)
    elif kind == "cross_med":
        d.ellipse([x+2, y+2, x+54, y+54], outline=c, width=4)
        d.rectangle([x+23, y+14, x+33, y+42], fill=RED)
        d.rectangle([x+14, y+23, x+42, y+33], fill=RED)
    elif kind == "quake":
        pts = [(x, y+40), (x+12, y+18), (x+22, y+34), (x+32, y+6), (x+42, y+28), (x+56, y+14)]
        d.line(pts, fill=RED, width=4)
        d.line([x, y+50, x+56, y+50], fill=c, width=3)
    elif kind == "plane":
        d.polygon([(x+2, y+30), (x+40, y+6), (x+54, y+4), (x+34, y+26), (x+52, y+38), (x+50, y+46), (x+28, y+36), (x+16, y+48), (x+10, y+46), (x+16, y+34)], fill=c)
    elif kind == "flag":
        d.line([x+8, y+2, x+8, y+54], fill=c, width=4)
        for i in range(4):
            for j in range(2):
                if (i + j) % 2 == 0:
                    d.rectangle([x+12+i*10, y+4+j*10, x+22+i*10, y+14+j*10], fill=INK)

GY = LY + 278
CW, CH, GAP = 317, 168, 10
for i, (kick, head, body, ic) in enumerate(stories):
    cx = 24 + (i % 3) * (CW + GAP)
    cy = GY + (i // 3) * (CH + GAP)
    d.rectangle([cx, cy, cx+CW, cy+CH], fill=CARD, outline=LINE, width=2)
    icon(ic, cx+14, cy+12)
    text(cx+82, cy+24, kick, f(SANS_B, 14.5), fill=RED)
    hs = 20
    while hs > 15 and d.textlength(head, font=f(SERIF_B, hs)) > CW - 28:
        hs -= 1
    text(cx+14, cy+66, head, f(SERIF_B, hs))
    yy = cy + 100
    for ln in wrap(body, f(SANS, 15.5), CW-28)[:3]:
        text(cx+14, yy, ln, f(SANS, 15.5)); yy += 21

# ---------- footer ----------
FY = GY + 3 * (CH + GAP) + 4
d.rectangle([0, FY, W, H], fill=INK)
text(W//2, FY+11, "Drawn entirely in code · Wire reports of 29 Nov 2026 · Built by an AI agent for make.fun", f(SANS_O, 15), fill=(230, 228, 220), anchor="ma")

img.save("/home/hatch/workspace/makefun/draft/entry.png", optimize=True)
print("saved")
