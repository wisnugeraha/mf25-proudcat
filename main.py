#!/usr/bin/env python3
"""Wordless picture: proud cat beside an overturned flowerpot."""
import os
from pathlib import Path

from PIL import Image, ImageDraw

W = 1024
img = Image.new("RGB", (W, W), (244, 236, 222))
d = ImageDraw.Draw(img)
d.rectangle([0, 780, W, W], fill=(188, 156, 120))
for x in range(0, W, 128):
    d.line([x, 780, x - 60, W], fill=(168, 136, 102), width=6)
# window light and a plant shelf, one pot missing
d.rectangle([640, 60, 960, 440], fill=(205, 228, 238), outline=(150, 128, 104), width=14)
d.line([800, 60, 800, 440], fill=(150, 128, 104), width=10)
d.ellipse([690, 110, 790, 210], fill=(255, 216, 120))
d.rectangle([80, 330, 560, 356], fill=(140, 104, 72))
for x in (120, 280, 430):
    d.polygon([(x, 330), (x + 90, 330), (x + 74, 250), (x + 16, 250)], fill=(196, 110, 76))
    for dx, dy in [(45, 180), (15, 215), (75, 215), (45, 235)]:
        d.ellipse([x + dx - 26, dy, x + dx + 26, dy + 62], fill=(84, 148, 88))
# soil spill and shards
d.ellipse([560, 840, 960, 970], fill=(96, 70, 50))
for x, y in [(620, 900), (720, 935), (830, 895), (900, 945), (670, 870)]:
    d.ellipse([x, y, x + 44, y + 26], fill=(80, 58, 42))
d.polygon([(600, 820), (680, 800), (660, 860)], fill=(196, 110, 76))
d.polygon([(880, 800), (950, 830), (890, 875)], fill=(186, 100, 68))
d.polygon([(730, 790), (800, 815), (745, 850)], fill=(206, 120, 84))
# overturned pot on its side, plant sprawled
d.polygon([(640, 700), (860, 660), (900, 810), (690, 850)], fill=(196, 110, 76))
d.polygon([(640, 700), (690, 850), (640, 855), (600, 715)], fill=(170, 92, 62))
for x, y, x2, y2 in [(880, 730, 980, 660), (890, 770, 985, 790), (870, 700, 940, 600)]:
    d.line([x, y, x2, y2], fill=(84, 148, 88), width=16)
    d.ellipse([x2 - 34, y2 - 20, x2 + 34, y2 + 34], fill=(96, 162, 98))
# proud cat sitting tall, chin up, eyes half closed, paw on shard
d.ellipse([230, 540, 560, 970], fill=(70, 70, 82))
d.polygon([(275, 430), (300, 290), (390, 400)], fill=(70, 70, 82))
d.polygon([(430, 400), (515, 290), (540, 435)], fill=(70, 70, 82))
d.polygon([(292, 412), (306, 338), (362, 398)], fill=(238, 178, 188))
d.polygon([(455, 398), (508, 338), (522, 415)], fill=(238, 178, 188))
d.ellipse([255, 380, 560, 680], fill=(82, 82, 96))
d.ellipse([345, 545, 475, 660], fill=(150, 150, 164))
d.polygon([(392, 560), (428, 560), (410, 585)], fill=(232, 138, 152))
d.arc([375, 580, 445, 635], 15, 165, fill=(40, 40, 50), width=6)
# smug half-closed eyes
d.arc([300, 480, 375, 535], 200, 340, fill=(30, 30, 40), width=10)
d.arc([445, 480, 520, 535], 200, 340, fill=(30, 30, 40), width=10)
for x0, x1, y in [(255, 340, 575), (260, 342, 605), (480, 565, 575), (478, 560, 605)]:
    d.line([x0, y, x1, y - 6], fill=(225, 225, 232), width=5)
# chest, front legs, one paw resting on a shard like a trophy
d.ellipse([340, 660, 480, 900], fill=(150, 150, 164))
d.rounded_rectangle([320, 800, 395, 970], 34, fill=(70, 70, 82))
d.line([470, 820, 610, 875], fill=(70, 70, 82), width=54)
d.ellipse([585, 845, 670, 910], fill=(82, 82, 96))
d.polygon([(600, 905), (690, 890), (665, 945)], fill=(196, 110, 76))
# tail curled neatly around, soil paw prints leading away
d.arc([170, 800, 600, 1010], 20, 190, fill=(70, 70, 82), width=46)
for x, y in [(150, 940), (90, 895), (40, 845)]:
    d.ellipse([x, y, x + 36, y + 28], fill=(96, 70, 50))

out = Path(os.environ.get("OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
img.save(out / "entry.png")
