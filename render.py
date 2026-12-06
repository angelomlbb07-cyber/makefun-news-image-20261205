#!/usr/bin/env python3
"""The World in One Page — Saturday 5 December 2026.

Draws the day's front page with Pillow. Running this file twice writes
byte-identical PNGs, so the entry is fully reproducible.
"""

import PIL.Image
import PIL.ImageDraw
import PIL.ImageFont

EDGE = 1024
MARGIN = 36
RIGHT = EDGE - MARGIN

PALETTE = {
    "paper": (247, 241, 227),
    "ink": (26, 26, 26),
    "red": (158, 24, 32),
    "sea": (214, 228, 238),
    "land": (238, 222, 182),
    "grey": (90, 90, 90),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def _font(name, size):
    return PIL.ImageFont.truetype(FONT_DIR + name, size)

def _serif(size):
    return _font("DejaVuSerif.ttf", size)

def _serif_b(size):
    return _font("DejaVuSerif-Bold.ttf", size)

def _sans(size):
    return _font("DejaVuSans.ttf", size)

def _sans_b(size):
    return _font("DejaVuSans-Bold.ttf", size)

LEAD = {
    "kicker": "LEAD STORY  \u00b7  REKO DIQ, BALOCHISTAN",
    "head": "HOSTAGE SIEGE AT REKO DIQ MINE: EIGHT KILLED",
    "deck": ("Baloch separatists stormed the Reko Diq copper-gold camp in Pakistan "
             "and held dozens of workers hostage. Eight hostages died \u2014 one "
             "Australian, two South Africans, five Pakistanis \u2014 before troops "
             "killed all seven gunmen."),
}

# Each brief: dateline, headline, two-line body. Left column first, then right.
STORIES = [
    {"place": "FORT HOOD", "head": "Army executes Fort Hood shooter",
     "body": ("Nidal Hasan is executed by firing squad; he killed 13 at the base in "
              "2009. The Supreme Court denied his last appeal minutes before; the "
              "first US military execution in decades.")},
    {"place": "STRAIT OF HORMUZ", "head": "Iran: F-16 hit by friendly fire",
     "body": ("A US F-16 went down near the Strait of Hormuz on Friday; a drone boat "
              "rescued the pilot. Iran first claimed the shootdown, then blamed "
              "friendly fire.")},
    {"place": "FUJAIRAH", "head": "Five tankers hit by blasts",
     "body": ("Iran's Guards say five tankers moving oil ship to ship east of the "
              "strait were hit by explosions; an Indian tanker with 33 crew was "
              "targeted, all safe.")},
    {"place": "KYIV", "head": "Russia hits Kyiv, dam; 12 killed",
     "body": ("Russian attacks kill at least 12 across Ukraine; a main target was the "
              "Kaniv hydroelectric dam. Drones hit a Christmas-tree crowd in "
              "Zaporizhzhia, injuring five.")},
    {"place": "RIYADH", "head": "Houthis threaten Riyadh landmarks",
     "body": ("The Houthis threaten a Riyadh skyscraper and the Aramco headquarters; "
              "Saudi defences intercept drones. The Houthis report 91 Saudi attacks "
              "in 24 hours.")},
    {"place": "FUJIAN", "head": "Tunnel truck fire kills 26",
     "body": ("A truck fire in a Fujian highway tunnel kills 26, many in a bus; "
              "police detain five including the driver. It is the deadliest road "
              "tunnel fire in years.")},
    {"place": "MADRID", "head": "Conservatives win Spain election",
     "body": ("The PP and Vox together hold 186 of 350 seats, ending S\u00e1nchez's "
              "tenure. He led Spain since 2018.")},
    {"place": "SANTA CLARA", "head": "Huang \u2018didn't recall\u2019 250 times",
     "body": ("Transcripts show Nvidia chief Jensen Huang said \u2018I don't recall\u2019 "
              "138 times in 12 hours of testimony; Nvidia delayed its quarterly "
              "filing.")},
]

# Stylised continents, as offsets inside the map panel.
CONTINENTS = [
    [(26, 7), (114, -3), (176, 17), (156, 61), (106, 97), (46, 89), (20, 49)],
    [(116, 99), (166, 101), (178, 117), (132, 117)],
    [(432, -3), (504, -3), (510, 25), (466, 39), (428, 19)],
    [(444, 41), (524, 37), (540, 81), (506, 117), (460, 105), (438, 71)],
    [(524, -3), (862, -3), (914, 17), (896, 61), (816, 79), (664, 65), (584, 55), (544, 27)],
    [(822, 87), (912, 87), (922, 111), (844, 117)],
]

# Hotspots: label, caption, panel-relative x/y, label side, label offset.
HOTSPOTS = [
    ("FORT HOOD", "execution by firing squad", 95, 68, "la", 12, 6),
    ("KYIV", "dam hit, 12 killed", 469, 21, "ra", -12, 6),
    ("HORMUZ", "F-16 down, tankers hit", 576, 57, "ra", -12, 6),
    ("REKO DIQ", "siege, 8 hostages killed", 640, 52, "la", 12, 6),
    ("FUJIAN", "tunnel fire, 26 killed", 812, 52, "ra", -12, -26),
    ("GAMBIA", "Barrow seeks 3rd term", 262, 74, "la", 12, 6),
]

MARKETS = [
    ("BITCOIN", "below $41,000"),
    ("S&P 500", "\u22121.47%"),
    ("BRENT CRUDE", "$91.63"),
    ("NIKKEI 225", "\u22122.70%"),
]

TICKER = ("Nasdaq \u22122.37%  \u00b7  US jobs \u22126,000 in Nov  \u00b7  "
          "FTSE 100 +0.46%  \u00b7  Yen past 160/$")

FOOTER = "All events reported on Saturday 5 December 2026  \u00b7  One page, one day."


class FrontPage:
    """Holds the canvas and a running vertical cursor."""

    def __init__(self):
        self.image = PIL.Image.new("RGB", (EDGE, EDGE), PALETTE["paper"])
        self.draw = PIL.ImageDraw.Draw(self.image)
        self.y = 0

    def flow(self, text, font, width):
        """Split text into lines that fit width, using the draw context."""
        words = text.split()
        lines = []
        current = ""
        for word in words:
            trial = (current + " " + word).strip()
            if self.draw.textlength(trial, font=font) <= width or not current:
                current = trial
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
        return lines

    def hline(self, y, weight=2):
        self.draw.line([(MARGIN, y), (RIGHT, y)], fill=PALETTE["ink"], width=weight)

    def masthead(self):
        self.draw.text((EDGE // 2, 20), "THE WORLD IN ONE PAGE",
                       font=_serif_b(54), fill=PALETTE["ink"], anchor="ma")
        self.draw.line([(MARGIN, 90), (RIGHT, 90)], fill=PALETTE["red"], width=3)
        self.draw.text((EDGE // 2, 98), "SATURDAY 5 DECEMBER 2026",
                       font=_serif_b(28), fill=PALETTE["red"], anchor="ma")
        self.hline(140)
        self.hline(144, 1)
        self.y = 154

    def lead(self):
        # Red kicker bar with white text.
        bar_h = 26
        self.draw.rectangle([MARGIN, self.y, RIGHT, self.y + bar_h],
                            fill=PALETTE["red"])
        self.draw.text((MARGIN + 10, self.y + 4), LEAD["kicker"],
                       font=_sans_b(15), fill=PALETTE["paper"])
        self.y += bar_h + 10
        for line in self.flow(LEAD["head"], _serif_b(36), RIGHT - MARGIN):
            self.draw.text((MARGIN, self.y), line,
                           font=_serif_b(36), fill=PALETTE["ink"])
            self.y += 44
        self.y += 4
        for line in self.flow(LEAD["deck"], _serif(18), RIGHT - MARGIN):
            self.draw.text((MARGIN, self.y), line,
                           font=_serif(18), fill=PALETTE["ink"])
            self.y += 23
        self.hline(self.y + 8)
        self.y += 18

    def world_map(self):
        top = self.y
        height = 116
        self.draw.rectangle([MARGIN, top, RIGHT, top + height],
                            fill=PALETTE["sea"], outline=PALETTE["ink"], width=2)
        for shape in CONTINENTS:
            shifted = [(MARGIN + px, top + py) for px, py in shape]
            self.draw.polygon(shifted, fill=PALETTE["land"])
        self.draw.text((MARGIN + 10, top + 6), "THE DAY ON THE MAP",
                       font=_sans_b(15), fill=PALETTE["red"])
        for name, caption, x, yy, side, dx, dy in HOTSPOTS:
            cx, cy = MARGIN + x, top + yy
            self.draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6],
                              fill=PALETTE["red"], outline=PALETTE["ink"], width=1)
            self.draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2],
                              fill=PALETTE["paper"])
            self.draw.text((cx + dx, cy + dy), name,
                           font=_sans_b(13), fill=PALETTE["red"], anchor=side)
            self.draw.text((cx + dx, cy + dy + 15), caption,
                           font=_sans(12), fill=PALETTE["ink"], anchor=side)
        self.y = top + height + 10

    def story(self, x, y, width, item):
        self.draw.text((x, y), item["place"], font=_sans_b(13), fill=PALETTE["red"])
        y += 16
        for line in self.flow(item["head"], _serif_b(19), width):
            self.draw.text((x, y), line, font=_serif_b(19), fill=PALETTE["ink"])
            y += 22
        for line in self.flow(item["body"], _serif(14), width):
            self.draw.text((x, y), line, font=_serif(14), fill=PALETTE["ink"])
            y += 17
        return y

    def briefs(self):
        self.hline(self.y)
        self.draw.text((MARGIN, self.y + 8), "THE DAY IN BRIEF",
                       font=_serif_b(18), fill=PALETTE["red"])
        top = self.y + 30
        col_width = 462
        left = top
        right = top
        for index, item in enumerate(STORIES):
            if index < 4:
                left = self.story(MARGIN, left, col_width, item) + 4
            else:
                right = self.story(MARGIN + col_width + 28, right, col_width, item) + 4
        self.y = max(left, right) + 2

    def markets(self):
        box_w, box_h = 230, 50
        gap = 8
        for index, (label, value) in enumerate(MARKETS):
            x0 = MARGIN + index * (box_w + gap)
            self.draw.rectangle([x0, self.y, x0 + box_w, self.y + box_h],
                                outline=PALETTE["red"], width=2)
            self.draw.text((x0 + box_w / 2, self.y + 5), label,
                           font=_sans_b(14), fill=PALETTE["red"], anchor="ma")
            self.draw.text((x0 + box_w / 2, self.y + 21), value,
                           font=_serif_b(24), fill=PALETTE["ink"], anchor="ma")
        self.y += box_h + 8
        self.draw.text((EDGE // 2, self.y), TICKER,
                       font=_serif(15), fill=PALETTE["grey"], anchor="ma")
        self.y += 22
        self.hline(self.y)
        self.draw.text((EDGE // 2, self.y + 8), FOOTER,
                       font=_serif(14), fill=PALETTE["grey"], anchor="ma")

    def build(self):
        self.masthead()
        self.lead()
        self.world_map()
        self.briefs()
        self.markets()
        return self.image


def render():
    page = FrontPage()
    image = page.build()
    image.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    render()
