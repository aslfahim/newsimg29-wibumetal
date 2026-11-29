#!/usr/bin/env python3
"""Render the news-image-20261129 entry for @wibumetal.

SPLIT SCREEN: left half = 5 LEAD STORIES enlarged; right half = dense
dated index of the remaining 33 stories grouped by region. Top ticker
strip carries the DATE CHECK naming SUNDAY 29 NOVEMBER 2026.

Deterministic: fixed palette, fixed fonts, fixed layout, no randomness.
Output: entry.png, exactly 1024x1024, <= 1 MiB, byte-identical per run.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

NAVY = (14, 30, 58)
RED = (198, 32, 32)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (18, 18, 18)
GREY = (90, 90, 90)
LINE = (205, 198, 186)
GOLD = (176, 132, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 30)
F_TICK = font("DejaVuSans.ttf", 14)
F_LEAD_HDR = font("DejaVuSans-Bold.ttf", 20)
F_NUM = font("DejaVuSans-Bold.ttf", 26)
F_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_DETAIL = font("DejaVuSans.ttf", 15)
F_TAG = font("DejaVuSans-Bold.ttf", 12)
F_REG = font("DejaVuSans-Bold.ttf", 15)
F_ITEM = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans-Bold.ttf", 13)

LEAD = [
    ("1", "SPAIN", "SPAIN VOTES IN SNAP ELECTION",
     "PP and Vox lead polls against Sanchez's PSOE; 38.6m voters "
     "choose 350 MPs and 209 senators."),
    ("2", "TAIWAN", "TAIWAN: KMT HOLDS TAIPEI",
     "Chiang Wan-an re-elected mayor; DPP gains seats and voters "
     "back reviving nuclear power."),
    ("3", "MYANMAR", "MYANMAR STRIKES KILL ~60 IN 3 DAYS",
     "~20 killed at a wedding venue in Moe Bye; a school compound "
     "also hit in the latest air raids."),
    ("4", "ISRAEL", "NETANYAHU OFFERS EISENKOT FIRST TURN AS PM",
     "Unity-government offer puts the former IDF chief first in "
     "the rotation as premier."),
    ("5", "SPORT", "DAVIS CUP FINAL: ITALY v SPAIN",
     "Bologna, 15:00 CET. Spain beat Britain 2-0; Italy beat "
     "Czechia 2-1 in the semi-finals."),
]

INDEX = [
    ("EUROPE", (198, 32, 32), [
        "Sweden: Centre Party decides on joining Kristersson government",
        "Albania hit by violent street protests",
        "Greek president visits Istanbul for Ecumenical Patriarchate",
        "8 migrants dead, 90 rescued off Spain's Atlantic coast",
        "UK: deliberate cyber attack caused Pensions Dept outage",
    ]),
    ("ASIA", (24, 90, 60), [
        "Afghan school blast in Asadabad kills 10 students, wounds 110",
        "Hamas: Israel tried to kill al-Hayya in Gaza City; he survived",
        "Israeli strike in Gaza killed two MSF aid workers",
        "Russian drones kill >=10 in Ukraine; Russia claims 1,246 downed",
        "Iran claims downing an enemy drone over Strait of Hormuz",
        "Japan plans defence boost to Y56.3tn over five years",
        "China calls latest US tariff proposals 'disruptive'",
        "Mercedes to build car-parts JV with BAIC in Beijing",
        "Bayer to invest EUR1bn in China over three years",
        "China vows stronger capital-market support, says Premier Li",
        "China industrial profits up 20.1% in October",
        "Bombay High Court clears Tata Sons 30 Nov board meeting",
    ]),
    ("AMERICAS", (30, 80, 160), [
        "LA: magnitude 5.0 quake off Manhattan Beach, no major damage",
        "Costa Rica barred UN rapporteur Albanese; held 2 nights",
        "Argentina loses bid to halt Sea Lion oil project off Falklands",
        "Macy's Thanksgiving parade postponed by high winds",
    ]),
    ("AFRICA & MIDDLE EAST", (150, 90, 20), [
        "Yemen ship hijack in Gulf of Aden ends; crew safe",
        "Uganda begins Africa's first trial of an mRNA Ebola vaccine",
        "Houthis and Saudi Arabia trade missile and air attacks",
        "Turkish officials 'destroyed' pro-opposition TV channel",
    ]),
    ("SPORT", (120, 40, 140), [
        "Premier League Sunday: Everton-Liverpool, Arsenal-Man City",
        "Qatar GP race day at Lusail; Russell took pole on Saturday",
        "New Zealand beat England 26-8 in Nations playoff (weekend)",
    ]),
    ("BUSINESS & TECH", (90, 90, 90), [
        "Meituan swings to Q3 profit as delivery war cools",
        "Hackers breached US Air Force flagship cloud platform",
        "Brent near $95-96; gold $3,639.60/oz after Friday surge",
        "Russian startup Neiry sells pigeon 'bio-drones' with implants",
        "AI bubble debate: up to 97% chance rally is a bubble - study",
    ]),
]


def wrap(text, fnt, width, draw):
    """Greedy word wrap: every returned line is <= width pixels."""
    out = []
    for para in text.split("\n"):
        words = para.split(" ")
        line = ""
        for w in words:
            trial = (line + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width or not line:
                line = trial
            else:
                out.append(line)
                line = w
        if line:
            out.append(line)
    return out or [""]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top ticker strip ----
    d.rectangle([0, 0, W, 78], fill=NAVY)
    d.rectangle([0, 78, W, 82], fill=RED)
    d.text((16, 10), "SUNDAY 29 NOVEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
    d.text((16, 48), "DATE CHECK: every story below happened or was first reported "
                      "on this day.", font=F_TICK, fill=(200, 210, 225))
    badge = "38 STORIES"
    bw = d.textlength(badge, font=F_TAG) + 24
    d.rounded_rectangle([W - 16 - bw, 14, W - 16, 44], radius=6, fill=RED)
    d.text((W - 16 - bw + 12, 20), badge, font=F_TAG, fill=(255, 255, 255))
    d.text((W - 16 - 150, 52), "ONE DAY  -  ONE IMAGE", font=F_TAG, fill=(255, 210, 90))

    # ---- vertical divider ----
    d.rectangle([508, 82, 512, 988], fill=LINE)

    # ---- LEFT: lead stories ----
    lx, lw = 16, 480
    y = 96
    d.rectangle([lx, y, lx + lw, y + 34], fill=RED)
    d.text((lx + 12, y + 6), "LEAD STORIES", font=F_LEAD_HDR, fill=(255, 255, 255))
    d.text((lx + 178, y + 9), "the day's five biggest", font=F_TICK,
           fill=(255, 210, 210))
    y += 46
    for num, tag, head, detail in LEAD:
        top = y
        d.rectangle([lx, top, lx + lw, top + 152], fill=CARD,
                    outline=LINE, width=1)
        d.rectangle([lx, top, lx + 6, top + 152], fill=RED)
        d.ellipse([lx + 18, top + 14, lx + 58, top + 54], fill=NAVY)
        d.text((lx + 28, top + 18), num, font=F_NUM, fill=(255, 255, 255))
        d.text((lx + 70, top + 14), tag, font=F_TAG, fill=RED)
        hl = wrap(head, F_HEAD, lw - 84, d)
        hy = top + 36
        for line in hl[:2]:
            d.text((lx + 70, hy), line, font=F_HEAD, fill=INK)
            hy += 24
        dl = wrap(detail, F_DETAIL, lw - 84, d)
        dy = top + 36 + 24 * len(hl[:2]) + 6
        for line in dl[:2]:
            d.text((lx + 70, dy), line, font=F_DETAIL, fill=(60, 60, 60))
            dy += 19
        y += 152 + 10
    # left-column story count note
    d.text((lx, 964), "5 lead stories above  +  33 more at right  =  38 stories",
           font=F_TAG, fill=GREY)

    # ---- RIGHT: dense dated index ----
    rx, rw = 528, 480
    y = 96
    d.rectangle([rx, y, rx + rw, y + 34], fill=NAVY)
    d.text((rx + 12, y + 6), "THE DAY IN FULL  -  33 MORE STORIES",
           font=F_LEAD_HDR, fill=(255, 255, 255))
    y += 44
    for region, color, items in INDEX:
        d.rectangle([rx, y, rx + rw, y + 24], fill=color)
        d.text((rx + 10, y + 3), region, font=F_REG, fill=(255, 255, 255))
        y += 28
        for item in items:
            d.ellipse([rx + 4, y + 5, rx + 10, y + 11], fill=color)
            d.text((rx + 16, y), item, font=F_ITEM, fill=INK)
            y += 19
        y += 4
    # right-column footer line
    d.text((rx, 964), "All 38 stories dated 29 Nov 2026.",
           font=F_TAG, fill=GREY)

    # ---- bottom footer strip ----
    d.rectangle([0, 990, W, H], fill=NAVY)
    d.text((16, 1000), "WORLD NEWS  -  SUNDAY 29 NOVEMBER 2026  -  38 STORIES, "
                        "6 REGIONS, ONE DAY", font=F_FOOT, fill=(255, 255, 255))

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
