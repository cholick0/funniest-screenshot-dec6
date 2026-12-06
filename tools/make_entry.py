#!/usr/bin/env python3
"""Draw the entry: a phone Alarm-app screenshot captured at 06.07,
after seven escalating alarms all failed."""
from PIL import Image, ImageDraw, ImageFont

W, H = 768, 1024
FD = "/usr/share/fonts/truetype/noto/"
def f(name, size): return ImageFont.truetype(FD + name, size)

img = Image.new("RGB", (W, H), (0, 0, 0))
d = ImageDraw.Draw(img, "RGBA")
WHITE = (255, 255, 255); GRAY = (152, 152, 157); DGRAY = (88, 88, 92)
ORANGE = (255, 159, 10); GREEN = (48, 209, 88); RED = (255, 69, 58)
LINE = (44, 44, 46)

# status bar
d.text((30, 16), "06.07", font=f("NotoSans-Bold.ttf", 23), fill=WHITE)
bx = 560
for i, bh in enumerate([7, 11, 15, 19]):
    d.rounded_rectangle([bx + i * 9, 38 - bh, bx + i * 9 + 6, 38], 2, fill=WHITE)
for r in (7, 12, 17):
    d.arc([612 - r, 30 - r, 612 + r, 30 + r], 215, 325, fill=WHITE, width=3)
d.ellipse([609, 33, 615, 39], fill=WHITE)
d.text((636, 15), "1%", font=f("NotoSans-Bold.ttf", 22), fill=RED)
d.rounded_rectangle([676, 18, 724, 40], 6, outline=(120, 120, 125), width=2)
d.rounded_rectangle([678, 20, 684, 38], 3, fill=RED)
d.rounded_rectangle([726, 24, 731, 34], 2, fill=(120, 120, 125))

# notification banner (just dropped in)
d.rounded_rectangle([14, 52, W - 14, 156], 26, fill=(38, 38, 41, 245))
d.rounded_rectangle([32, 72, 84, 124], 13, fill=(37, 211, 102))
d.text((58, 98), "WA", font=f("NotoSans-Bold.ttf", 24), fill=WHITE, anchor="mm")
d.text((100, 70), "MAMA", font=f("NotoSans-Bold.ttf", 20), fill=(210, 210, 215))
d.text((W - 36, 70), "sekarang", font=f("NotoSans-Regular.ttf", 18), fill=GRAY, anchor="ra")
d.text((100, 102), "Udah bangun belum? Ini Mama, bukan alarm.", font=f("NotoSans-Regular.ttf", 23), fill=WHITE)

# nav row + header
d.text((30, 168), "Ubah", font=f("NotoSans-Regular.ttf", 21), fill=ORANGE)
d.text((W - 34, 160), "+", font=f("NotoSans-Light.ttf", 44), fill=ORANGE, anchor="ra")
d.text((30, 200), "Alarm", font=f("NotoSans-Bold.ttf", 46), fill=WHITE)
d.text((30, 258), "Alarm berikutnya: 05.00 besok", font=f("NotoSans-Regular.ttf", 20), fill=GRAY)
d.line([0, 292, W, 292], fill=LINE, width=1)

alarms = [
    ("05.00", "Bangun", GRAY, False),
    ("05.05", "Bangun. Beneran.", GRAY, False),
    ("05.10", "Tunda = gagal", GRAY, False),
    ("05.15", "Alarm terakhir (bohong)", GRAY, False),
    ("05.30", "KAMU TELAT", ORANGE, True),
    ("05.45", "Bos telepon 2x. Angkat.", GRAY, False),
    ("06.00", "Ya sudah. Ngopi dulu.", WHITE, True),
]
y = 292
for t, label, lc, bold in alarms:
    d.text((30, y + 8), t, font=f("NotoSans-Light.ttf", 44), fill=WHITE)
    lf = f("NotoSans-Bold.ttf" if bold else "NotoSans-Regular.ttf", 23)
    d.text((32, y + 58), label, font=lf, fill=lc)
    lw = d.textlength(label, font=lf)
    d.text((32 + lw + 1, y + 61), ", Setiap hari", font=f("NotoSans-Regular.ttf", 19), fill=DGRAY)
    tx, ty = W - 104, y + 24
    d.rounded_rectangle([tx, ty, tx + 72, ty + 42], 21, fill=GREEN)
    d.ellipse([tx + 32, ty + 3, tx + 68, ty + 39], fill=WHITE)
    y += 90
    d.line([30, y, W, y], fill=LINE, width=1)

# bottom tab bar
d.line([0, 956, W, 956], fill=LINE, width=1)
tabs = [("Jam Dunia", GRAY), ("Alarm", ORANGE), ("Stopwatch", GRAY), ("Timer", GRAY)]
for i, (name, c) in enumerate(tabs):
    cx = 96 + i * 192
    d.ellipse([cx - 13, 968, cx + 13, 994], outline=c, width=3)
    d.line([cx, 981, cx, 972], fill=c, width=3)
    d.line([cx, 981, cx + 7, 981], fill=c, width=3)
    d.text((cx, 998), name, font=f("NotoSans-Regular.ttf", 17), fill=c, anchor="ma")

img.save("/home/hatch/workspace/makefun/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/repo/assets/entry.png", optimize=True)
print("saved")
