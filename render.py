"""Front page for Saturday 5 December 2026, drawn with Pillow.

Every pixel comes from this file: a masthead, the lead story, a stylised
world map carrying the day's hotspots, eight briefs in two columns, and a
numbers band with a markets ticker. Running it twice writes identical PNG
bytes, so the entry is fully reproducible.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
PAD = 36
FAR = PAGE - PAD
FONT_FOLDER = "/usr/share/fonts/truetype/dejavu/"

PAPER = (248, 242, 228)
INK = (24, 24, 24)
RED = (160, 22, 30)
SEA = (212, 227, 237)
LAND = (236, 220, 180)
GREY = (88, 88, 88)

TITLE = "THE WORLD IN ONE PAGE"
DATE_LINE = "SATURDAY 5 DECEMBER 2026"
KICKER = "LEAD STORY  \u00b7  REKO DIQ, BALOCHISTAN"
HEADLINE = "HOSTAGE SIEGE AT REKO DIQ MINE: EIGHT KILLED"
DECK = (
    "Baloch separatists stormed the Reko Diq copper-gold camp in Pakistan "
    "and held dozens of workers hostage. Eight hostages died \u2014 one "
    "Australian, two South Africans, five Pakistanis \u2014 before troops "
    "killed all seven gunmen."
)
TICKER = (
    "Nasdaq \u22122.37%  \u00b7  US jobs \u22126,000 in Nov  \u00b7  "
    "FTSE 100 +0.46%  \u00b7  Yen past 160/$"
)
FOOTER = "All events reported on Saturday 5 December 2026  \u00b7  One page, one day."

# Briefs: (dateline, headline, body). First four go in the left column.
BRIEFS = [
    (
        "FORT HOOD",
        "Army executes Fort Hood shooter",
        "Nidal Hasan is executed by firing squad; he killed 13 at the base in "
        "2009. The Supreme Court denied his last appeal minutes before; the "
        "first US military execution in decades.",
    ),
    (
        "STRAIT OF HORMUZ",
        "Iran: F-16 hit by friendly fire",
        "A US F-16 went down near the Strait of Hormuz on Friday; a drone boat "
        "rescued the pilot. Iran first claimed the shootdown, then blamed "
        "friendly fire.",
    ),
    (
        "FUJAIRAH",
        "Five tankers hit by blasts",
        "Iran's Guards say five tankers moving oil ship to ship east of the "
        "strait were hit by explosions; an Indian tanker with 33 crew was "
        "targeted, all safe.",
    ),
    (
        "KYIV",
        "Russia hits Kyiv, dam; 12 killed",
        "Russian attacks kill at least 12 across Ukraine; a main target was the "
        "Kaniv hydroelectric dam. Drones hit a Christmas-tree crowd in "
        "Zaporizhzhia, injuring five.",
    ),
    (
        "RIYADH",
        "Houthis threaten Riyadh landmarks",
        "The Houthis threaten a Riyadh skyscraper and the Aramco headquarters; "
        "Saudi defences intercept drones. The Houthis report 91 Saudi attacks "
        "in 24 hours.",
    ),
    (
        "FUJIAN",
        "Tunnel truck fire kills 26",
        "A truck fire in a Fujian highway tunnel kills 26, many in a bus; "
        "police detain five including the driver. It is the deadliest road "
        "tunnel fire in years.",
    ),
    (
        "MADRID",
        "Conservatives win Spain election",
        "The PP and Vox together hold 186 of 350 seats, ending S\u00e1nchez's "
        "tenure. He led Spain since 2018.",
    ),
    (
        "SANTA CLARA",
        "Huang \u2018didn't recall\u2019 250 times",
        "Transcripts show Nvidia chief Jensen Huang said \u2018I don't recall\u2019 "
        "138 times in 12 hours of testimony; Nvidia delayed its quarterly "
        "filing.",
    ),
]

# Stylised continents, as offsets inside the map panel.
LAND_SHAPES = [
    [
        (26, 7),
        (114, -3),
        (176, 17),
        (156, 61),
        (106, 97),
        (46, 89),
        (20, 49),
    ],
    [
        (116, 99),
        (166, 101),
        (178, 117),
        (132, 117),
    ],
    [
        (432, -3),
        (504, -3),
        (510, 25),
        (466, 39),
        (428, 19),
    ],
    [
        (444, 41),
        (524, 37),
        (540, 81),
        (506, 117),
        (460, 105),
        (438, 71),
    ],
    [
        (524, -3),
        (862, -3),
        (914, 17),
        (896, 61),
        (816, 79),
        (664, 65),
        (584, 55),
        (544, 27),
    ],
    [
        (822, 87),
        (912, 87),
        (922, 111),
        (844, 117),
    ],
]

# Hotspots: x, y, label, caption, label anchor, label dx, label dy.
SPOTS = [
    (95, 68, "FORT HOOD", "execution by firing squad", "la", 12, 6),
    (469, 21, "KYIV", "dam hit, 12 killed", "ra", -12, 6),
    (576, 57, "HORMUZ", "F-16 down, tankers hit", "ra", -12, 6),
    (640, 52, "REKO DIQ", "siege, 8 hostages killed", "la", 12, 6),
    (812, 52, "FUJIAN", "tunnel fire, 26 killed", "ra", -12, -26),
    (262, 74, "GAMBIA", "Barrow seeks 3rd term", "la", 12, 6),
]

NUMBERS = [
    ("BITCOIN", "below $41,000"),
    ("S&P 500", "\u22121.47%"),
    ("BRENT CRUDE", "$91.63"),
    ("NIKKEI 225", "\u22122.70%"),
]


def load_font(name, size):
    return ImageFont.truetype(FONT_FOLDER + name, size)


def serif(size):
    return load_font("DejaVuSerif.ttf", size)


def serif_bold(size):
    return load_font("DejaVuSerif-Bold.ttf", size)


def sans(size):
    return load_font("DejaVuSans.ttf", size)


def sans_bold(size):
    return load_font("DejaVuSans-Bold.ttf", size)


def wrap(d, text, font, width):
    """Split text into lines that fit width, measured with the draw context."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if d.textlength(trial, font=font) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def rule(d, y, weight=2):
    d.line([(PAD, y), (FAR, y)], fill=INK, width=weight)


def masthead(d):
    d.text((PAGE // 2, 20), TITLE, font=serif_bold(54), fill=INK, anchor="ma")
    d.line([(PAD, 90), (FAR, 90)], fill=RED, width=3)
    d.text((PAGE // 2, 98), DATE_LINE, font=serif_bold(28), fill=RED, anchor="ma")
    rule(d, 140)
    rule(d, 144, 1)
    return 154


def lead(d, y):
    # A solid red bar carries the kicker in white.
    d.rectangle([PAD, y, FAR, y + 26], fill=RED)
    d.text((PAD + 10, y + 4), KICKER, font=sans_bold(15), fill=PAPER)
    y += 36
    for line in wrap(d, HEADLINE, serif_bold(36), FAR - PAD):
        d.text((PAD, y), line, font=serif_bold(36), fill=INK)
        y += 44
    y += 4
    for line in wrap(d, DECK, serif(18), FAR - PAD):
        d.text((PAD, y), line, font=serif(18), fill=INK)
        y += 23
    rule(d, y + 8)
    return y + 18


def world_map(d, y):
    top = y
    height = 116
    d.rectangle([PAD, top, FAR, top + height], fill=SEA, outline=INK, width=2)
    for shape in LAND_SHAPES:
        pts = [(PAD + px, top + py) for px, py in shape]
        d.polygon(pts, fill=LAND)
    d.text((PAD + 10, top + 6), "THE DAY ON THE MAP", font=sans_bold(15), fill=RED)
    for x, yy, name, caption, side, dx, dy in SPOTS:
        cx, cy = PAD + x, top + yy
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=INK, width=1)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=PAPER)
        d.text((cx + dx, cy + dy), name, font=sans_bold(13), fill=RED, anchor=side)
        d.text((cx + dx, cy + dy + 15), caption, font=sans(12), fill=INK, anchor=side)
    return top + height + 10


def brief(d, x, y, width, item):
    place, head, body = item
    d.text((x, y), place, font=sans_bold(13), fill=RED)
    y = y + 16
    for line in wrap(d, head, serif_bold(19), width):
        d.text((x, y), line, font=serif_bold(19), fill=INK)
        y = y + 22
    for line in wrap(d, body, serif(14), width):
        d.text((x, y), line, font=serif(14), fill=INK)
        y = y + 17
    end = y
    return end


def briefs(d, y):
    rule(d, y)
    d.text((PAD, y + 8), "THE DAY IN BRIEF", font=serif_bold(18), fill=RED)
    top = y + 30
    col = 462
    left_y, right_y = top, top
    for index, item in enumerate(BRIEFS):
        if index <= 3:
            left_y = brief(d, PAD, left_y, col, item) + 4
        else:
            right_y = brief(d, PAD + col + 28, right_y, col, item) + 4
    return max(left_y, right_y) + 2


def numbers_band(d, y):
    box_w = 230
    box_h = 50
    gap = 8
    for index, (label, value) in enumerate(NUMBERS):
        x0 = PAD + index * (box_w + gap)
        d.rectangle([x0, y, x0 + box_w, y + box_h], outline=RED, width=2)
        d.text((x0 + box_w / 2, y + 5), label, font=sans_bold(14), fill=RED, anchor="ma")
        d.text((x0 + box_w / 2, y + 21), value, font=serif_bold(24), fill=INK, anchor="ma")
    y += box_h + 8
    d.text((PAGE // 2, y), TICKER, font=serif(15), fill=GREY, anchor="ma")
    y += 22
    rule(d, y)
    d.text((PAGE // 2, y + 8), FOOTER, font=serif(14), fill=GREY, anchor="ma")


def build_page():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    y = masthead(d)
    y = lead(d, y)
    y = world_map(d, y)
    y = briefs(d, y)
    numbers_band(d, y)
    return img


def save():
    img = build_page()
    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    save()
