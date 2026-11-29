#!/usr/bin/env python3
"""Generate entry.png (1024x1024): 28 November 2026 world news in one image.
Drawn from scratch with PIL. All 34 headlines verified against sources
listed in DOSSIER.md; nothing invented."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (11, 31, 58)          # deep navy
BAND = (8, 22, 42)         # darker header band
ACCENT = (255, 196, 66)    # gold
CYAN = (86, 199, 232)
WHITE = (245, 247, 250)
MUTED = (176, 190, 205)
CARD = (19, 48, 84)
LINE = (52, 92, 138)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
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

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- header band ----
d.rectangle([0, 0, W, 148], fill=BAND)
d.rectangle([0, 148, W, 152], fill=ACCENT)
d.text((36, 22), "THE WORLD IN ONE IMAGE", font=font(BOLD, 34), fill=WHITE)
d.text((36, 66), "28 NOVEMBER 2026", font=font(BOLD, 44), fill=ACCENT)
d.text((36, 116), "Saturday  •  34 verified stories from a single day on Earth",
       font=font(REG, 17), fill=MUTED)
d.text((W - 36, 30), "ONE DAY", font=font(BOLD, 20), fill=CYAN, anchor="ra")
d.text((W - 36, 58), "ONE IMAGE", font=font(BOLD, 20), fill=CYAN, anchor="ra")
d.text((W - 36, 116), "34 STORIES", font=font(BOLD, 20), fill=WHITE, anchor="ra")

# ---- top stories ----
y = 170
d.text((36, y), "TOP STORIES", font=font(BOLD, 20), fill=CYAN)
y += 32
hero = [
    ("TAIWAN VOTES", "DPP doubles its haul to 10 of 22 cities and counties; KMT holds Taipei but loses Taichung after 8 years."),
    ("NUCLEAR COMEBACK", "Taiwan voters back nuclear power in a referendum — 7.43m yes votes — opening the door to restarting reactors."),
    ("ZELENSKYY", "To the BBC: Putin is \u201ca killer\u201d and \u201ccan\u2019t be a friend\u201d, Ukraine\u2019s president says, faulting Trump\u2019s praise of Putin."),
    ("SCHOOL BLAST", "Explosion at a school in eastern Afghanistan kills at least 7 people and injures more than 90."),
    ("MYANMAR STRIKES", "At least 30 people are killed in three separate military airstrikes, reports say."),
    ("WING CLIP AT DCA", "Two American Airlines jets clip wings at Washington\u2019s Reagan National Airport; no injuries reported."),
]
for tag, text in hero:
    d.rounded_rectangle([36, y, W - 36, y + 46], radius=8, fill=CARD)
    d.text((52, y + 6), tag, font=font(BOLD, 15), fill=ACCENT)
    lines = wrap(d, text, font(REG, 15), (W - 36) - (52 + 190))
    # tag column ~180px wide; text starts right of tag
    tx = 52 + 190
    ly = y + 5
    for ln in lines[:2]:
        d.text((tx, ly), ln, font=font(REG, 15), fill=WHITE)
        ly += 19
    y += 54

# ---- more from the day ----
y += 6
d.text((36, y), "MORE FROM THE DAY", font=font(BOLD, 20), fill=CYAN)
y += 32
grid = [
    "Putin shows off new nuclear submarine Perm",
    "Nine Ukrainian children return home with Melania Trump\u2019s help",
    "US disables ship defying naval blockade on Iranian ports",
    "Trump says he asked Putin to \u201cpull back\u201d across Europe",
    "Russia says 400+ Ukrainian drones targeted Moscow overnight",
    "Quebec court upholds ban on religious symbols",
    "Eight dead on migrant boat off the Canary Islands",
    "Storm disrupts Thanksgiving travel on the US East Coast",
    "Serbia\u2019s students pick an academic as presidential candidate",
    "164 trafficking victims rescued in India cyber-fraud bust",
    "France issues warrant in migrant smuggling probe",
    "North Korea vows to expand its nuclear arsenal",
    "El Ni\u00f1o floods kill 34 in Peru and Ecuador",
    "Peruvian Air Force helicopter crash kills 8",
    "Pakistan\u2019s Zeeshan Ali: first Pakistani aboard China\u2019s Tiangong",
    "Australia raises student visa fee to A$4,000",
    "Sheikh Hasina to return to Bangladesh on 16 December",
    "COP31 post-mortem: the no-deal summit still reverberates",
    "FCC clears SpaceX to launch 1m AI satellites",
    "Neuralink gets FDA nod for pivotal brain-implant trial",
    "OpenAI countersues Apple over trade secrets",
    "Hackers reportedly breach US Air Force cloud platform",
    "GTA VI breaks PS5 record: 683m hours played",
    "Palmeiras win the Copa Libertadores",
    "Man Utd 0\u20134 Brentford in Pochettino\u2019s Old Trafford debut",
    "Spain reach the Davis Cup final; face Italy",
    "Gukesh\u2013Sindarov draw Game 3 of the World Chess Championship",
    "NZ 246/5 on day one of the 2nd Test vs India",
]
col_w = (W - 72 - 24) // 2
gf = font(REG, 13)
for i, item in enumerate(grid):
    col = i % 2
    row = i // 2
    x = 36 + col * (col_w + 24)
    yy = y + row * 30
    d.text((x, yy), "\u2022", font=font(BOLD, 13), fill=ACCENT)
    lines = wrap(d, item, gf, col_w - 18)
    ly = yy
    for ln in lines[:2]:
        d.text((x + 16, ly), ln, font=gf, fill=WHITE)
        ly += 16

# ---- footer ----
fy = H - 44
d.rectangle([0, fy - 8, W, H], fill=BAND)
d.text((36, fy + 2), "Every headline verified against a published source  •  Full list with links: DOSSIER.md",
       font=font(REG, 14), fill=MUTED)
d.text((W - 36, fy + 2), "28 NOV 2026", font=font(BOLD, 14), fill=ACCENT, anchor="ra")

img.save("entry.png", "PNG")
print("saved entry.png", img.size)
