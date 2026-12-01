"""Render the Tiny Robot Coffee Buddy entry picture locally with Pillow.

The submitted program (main.ts) is stdlib-only and copies the committed
entry.png to /output; this script is only the local art step.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 4                      # supersample factor
W = 1024 * S
img = Image.new("RGB", (W, W), (255, 243, 224))
d = ImageDraw.Draw(img, "RGBA")

def C(hexstr):
    return tuple(int(hexstr[i:i + 2], 16) for i in (0, 2, 4))

CREAM = C("fff3e0")
PEACH = C("ffd9b3")
INK = C("3a2e39")
TEAL = C("4fb3a9")
TEAL_D = C("35857e")
MINT = C("bfe8dd")
CORAL = C("ff8a7a")
PINK = C("ffb3a7")
COFFEE = C("7a4a2b")
COFFEE_D = C("5d3820")
WHITE = (255, 255, 255)

# soft radial glow behind the robot
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(430 * S, 0, -6 * S):
    a = int(70 * (1 - r / (430 * S)))
    gd.ellipse([512 * S - r, 500 * S - r, 512 * S + r, 500 * S + r],
               fill=(255, 214, 165, a))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img, "RGBA")

# scattered tiny stars / dots, kept sparse and tidy
for (x, y, r, col) in [
    (150, 170, 10, CORAL), (880, 150, 12, TEAL), (120, 760, 9, TEAL),
    (905, 800, 10, CORAL), (215, 880, 7, PEACH), (820, 300, 7, PEACH),
    (180, 430, 6, PINK), (860, 560, 6, PINK),
]:
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col + (200,))

# ground shadow
d.ellipse([300 * S, 828 * S, 724 * S, 884 * S], fill=(58, 46, 57, 46))

# ---- robot body: one round buddy ----
body = [312 * S, 330 * S, 712 * S, 830 * S]
d.rounded_rectangle(body, radius=190 * S, fill=TEAL, outline=INK, width=10 * S)
# belly panel
d.rounded_rectangle([392 * S, 560 * S, 632 * S, 760 * S], radius=90 * S,
                    fill=MINT, outline=INK, width=7 * S)
# belly heart light
hx, hy, hs = 512 * S, 640 * S, 34 * S
d.ellipse([hx - hs, hy - hs * 0.7, hx, hy + hs * 0.3], fill=CORAL)
d.ellipse([hx, hy - hs * 0.7, hx + hs, hy + hs * 0.3], fill=CORAL)
d.polygon([(hx - hs * 0.92, hy), (hx + hs * 0.92, hy), (hx, hy + hs * 1.15)], fill=CORAL)

# feet
for fx in (395, 575):
    d.rounded_rectangle([fx * S, 800 * S, (fx + 95) * S, 850 * S],
                        radius=24 * S, fill=TEAL_D, outline=INK, width=7 * S)

# antenna with a heart tip
d.line([512 * S, 330 * S, 512 * S, 245 * S], fill=INK, width=10 * S)
hx, hy, hs = 512 * S, 215 * S, 30 * S
d.ellipse([hx - hs, hy - hs * 0.7, hx, hy + hs * 0.3], fill=CORAL, outline=INK, width=5 * S)
d.ellipse([hx, hy - hs * 0.7, hx + hs, hy + hs * 0.3], fill=CORAL, outline=INK, width=5 * S)
d.polygon([(hx - hs * 0.92, hy), (hx + hs * 0.92, hy), (hx, hy + hs * 1.15)], fill=CORAL)

# ear caps
for ex in (296, 690):
    d.rounded_rectangle([ex * S, 470 * S, (ex + 38) * S, 545 * S],
                        radius=18 * S, fill=CORAL, outline=INK, width=7 * S)

# face screen
d.rounded_rectangle([362 * S, 375 * S, 662 * S, 545 * S], radius=80 * S,
                    fill=C("fff8ec"), outline=INK, width=8 * S)
# happy closed eyes (arcs)
for ex in (435, 560):
    d.arc([(ex - 32) * S, 425 * S, (ex + 32) * S, 485 * S], start=200, end=340,
          fill=INK, width=11 * S)
# little smile
d.arc([482 * S, 455 * S, 542 * S, 505 * S], start=15, end=165, fill=INK, width=9 * S)
# rosy cheeks
for cx in (400, 624):
    d.ellipse([(cx - 26) * S, 472 * S, (cx + 26) * S, 502 * S], fill=PINK + (220,))

# ---- arms reaching to the cup ----
d.line([345 * S, 640 * S, 430 * S, 690 * S], fill=TEAL_D, width=34 * S)
d.line([679 * S, 640 * S, 594 * S, 690 * S], fill=TEAL_D, width=34 * S)

# ---- coffee cup held in front ----
cup = [432 * S, 640 * S, 592 * S, 790 * S]
d.rounded_rectangle(cup, radius=36 * S, fill=WHITE, outline=INK, width=9 * S)
# coffee surface
d.rounded_rectangle([448 * S, 652 * S, 576 * S, 692 * S], radius=18 * S, fill=COFFEE)
d.ellipse([492 * S, 660 * S, 532 * S, 682 * S], fill=C("a9744f"))
# cup sleeve with a heart
d.rectangle([432 * S, 706 * S, 592 * S, 752 * S], fill=CORAL)
d.line([432 * S, 706 * S, 592 * S, 706 * S], fill=INK, width=6 * S)
d.line([432 * S, 752 * S, 592 * S, 752 * S], fill=INK, width=6 * S)
hx, hy, hs = 512 * S, 726 * S, 16 * S
d.ellipse([hx - hs, hy - hs * 0.7, hx, hy + hs * 0.3], fill=WHITE)
d.ellipse([hx, hy - hs * 0.7, hx + hs, hy + hs * 0.3], fill=WHITE)
d.polygon([(hx - hs * 0.92, hy), (hx + hs * 0.92, hy), (hx, hy + hs * 1.15)], fill=WHITE)
# handle
d.arc([575 * S, 675 * S, 640 * S, 745 * S], start=270, end=90, fill=INK, width=12 * S)
# hands over the cup rim
for hx2 in (440, 584):
    d.ellipse([(hx2 - 20) * S, 668 * S, (hx2 + 20) * S, 700 * S],
              fill=TEAL, outline=INK, width=6 * S)

# steam curls rising as two soft waves
for x0, phase in ((478, 0.0), (545, 1.6)):
    pts = []
    for t in range(0, 121, 4):
        y = 640 - t
        x = x0 + 14 * math.sin(t / 22.0 + phase)
        pts.append((x * S, y * S))
    d.line(pts, fill=(196, 216, 210, 240), width=13 * S)

out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")
