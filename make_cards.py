from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
PAD = 96
BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

def wrap(draw, text, font, max_w):
    lines = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w in words:
            test = (line + " " + w).strip()
            if draw.textlength(test, font=font) <= max_w:
                line = test
            else:
                lines.append(line)
                line = w
        lines.append(line)
    return lines

def card(path, label, body, bg, fg, accent, handle=None):
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    lab = ImageFont.truetype(SEMI, 34)
    foot = ImageFont.truetype(SEMI, 30)

    # label
    d.text((PAD, PAD), label.upper(), font=lab, fill=accent)
    d.rectangle([PAD, PAD + 58, PAD + 80, PAD + 64], fill=accent)

    # body: shrink until it fits
    size = 96
    while True:
        f = ImageFont.truetype(BOLD, size)
        lines = wrap(d, body, f, W - 2 * PAD)
        lh = int(size * 1.18)
        if lh * len(lines) < H - 2 * PAD - 260 or size < 50:
            break
        size -= 4
    y = (H - lh * len(lines)) // 2
    for ln in lines:
        d.text((PAD, y), ln, font=f, fill=fg)
        y += lh

    if handle:
        hf = ImageFont.truetype(BOLD, 64)
        d.text((PAD, y + 40), handle, font=hf, fill=accent)

    # footer
    d.text((PAD, H - PAD - 30), "JOE'S STAGEHAND GEAR", font=foot, fill=accent)
    img.save(path)
    return img

DARK=("#14171c","#ffffff","#f5c518")
YELLOW=("#f5c518","#14171c","#14171c")
WHITE=("#ffffff","#14171c","#d0342c")

posts = [
    ("01_loadin", "Load-In", "Call time: 6\u00a0AM.\nTruck arrives: 9\u00a0AM.\nNobody knows why.", DARK, None),
    ("02_clicker", "Presenter Clicker", "Six-month battery\u00a0life.\nDies on the CEO's slide.", YELLOW, None),
    ("03_subreddit", "New subreddit", "The show is 2 hours. The load-out is forever.", WHITE, "r/TalesFromTheLoadOut"),
    ("04_wireless", "Wireless Mics", "Worked perfectly at soundcheck.\nThat was the last time.", DARK, None),
    ("05_client", "The Client", "\"Can we move the stage two feet to the left?\"\nDoors open in 5\u00a0minutes.", YELLOW, None),
    ("06_sharpie", "Sharpies", "Lend someone your Sharpie.\nNever see it again.", WHITE, None),
    ("07_cable", "Cable Wrap", "Over-under.\nNot elbow-to-hand.\nWe've talked about this.", DARK, None),
    ("08_stageleft", "Stage Directions", "Stage left.\nNo, the OTHER stage left.", YELLOW, None),
    ("09_crewmeal", "Crew Meal", "Cold pizza at 2\u00a0AM counts as a food group.", WHITE, None),
    ("10_hdmi", "Laptop Check", "\"It worked in the office.\"", DARK, None),
    ("11_strike", "Strike", "Three days of setup.\nGone in 45\u00a0minutes.", YELLOW, None),
]

cards = [card(f"card_{n}.png", lab, body, *col, handle=h) for n, lab, body, col, h in posts]

cols, gap = 4, 40
rows = (len(cards) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W + (cols + 1) * gap, rows * H + (rows + 1) * gap), "#cfcfcf")
for i, c in enumerate(cards):
    r, k = divmod(i, cols)
    sheet.paste(c, (gap + k * (W + gap), gap + r * (H + gap)))
sheet.thumbnail((2000, 2000))
sheet.save("preview.png")
