#!/usr/bin/env python3
"""Builds the README images. Edit the data below, then run: python3 scripts/build_svg.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
ACCENT = "#f5803e"  # same accent as yermekapps.pages.dev
THEMES = {
    "light": dict(bg="#ffffff", fg="#13171b", text="#596168", line="#d5dade", tick="#9aa2a9"),
    "dark": dict(bg="#15181b", fg="#f1f3f4", text="#a2a9af", line="#30353a", tick="#666e75"),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

FIRST_YEAR, LAST_YEAR = 2018, 2026

# 24x24 line icons
ICONS = {
    "print": "M7 9V3h10v6M7 17H4V9h16v8h-3M7 14h10v7H7z",
    "leaf": "M5 19C4 10 9 4 20 4c0 11-6 16-15 15zM5 19L14 10",
    "ruler": "M2 8h20v8H2zM6 8v3M10 8v4M14 8v3M18 8v4",
    "scan": "M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5M12 7l5 3v5l-5 3-5-3v-5zM7 10l5 3 5-3M12 13v5",
    "bag": "M5 8h14l1 13H4zM8 8V7a4 4 0 0 1 8 0v1",
    "site": "M7 17L17 7M9 7h8v8",
}

# Contact buttons, 24x24 line icons
LINKS = {
    "website": "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18",
    "linkedin": "M6 10v9M6 5.5v.01M11 19v-9M11 14c0-5 8-5.5 8 0v5",
    "telegram": "M21 4L3 11l6 2.5L18 7l-6.5 8L18 20zM9 13.5V20l3-3.5",
    "email": "M3 5h18v14H3zM3 6l9 7 9-7",
}

# file, icon, name, two description lines, tech
STORE = [
    ("smart-print", "print", "Smart Print", "Print and edit documents and photos.", "Save sites and contacts as PDF.", "MVVM / Realm / App Extension"),
    ("botan", "leaf", "Botan", "Take a photo of a plant", "and find out what it is.", "Core ML / Realm / StoreKit"),
    ("tape-measure", "ruler", "Tape Measure & Ruler", "Measure real objects", "with the iPhone camera.", "ARKit / Core Data / Gyroscope"),
    ("3d-scanner", "scan", "Tape Measure & 3D Scanner", "A second take on measuring", "with the camera.", "ARKit"),
    ("technodom", "bag", "Technodom", "Online store with card", "and bank credit payments.", "VIPER / Firebase / Unit and UI tests"),
]
SITE = ("website", "site", "Yermek Apps", "My own apps for iPhone and Mac,", "all on one site.", "yermekapps.pages.dev")

# file, name, status, description
OWN = [
    ("sana", "Sana", "iPhone, soon", "Add expenses by typing, voice or receipt."),
    ("kenis", "Kenis", "iPhone, iPad, soon", "Measuring, room plans and LiDAR scans."),
    ("qorym", "Qorym", "iPhone, in progress", "All your stocks and brokers in one place."),
    ("tessera", "Tessera", "Mac, available", "86 computer science lessons in 2.5D."),
    ("glance", "Glance Translate", "Mac, open source", "Select text anywhere and translate it."),
    ("onaygit", "OnayGit", "Mac, open source", "A small native app for your real git."),
]


def svg(w, h, t, label, body):
    # Every animation runs *from* a hidden state, so a static renderer still shows everything.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">
<style>
text{{font-family:{SANS};fill:{t['fg']}}}
.d{{fill:{t['text']};font-size:15px}}
.m{{font-family:{MONO};fill:{t['text']};font-size:12px}}
.in{{animation:in .8s cubic-bezier(.2,.7,.2,1) backwards}}
.draw{{stroke-dasharray:1;animation:draw 1.4s .3s cubic-bezier(.6,0,.2,1) backwards}}
.grow{{animation:grow 2.4s .5s cubic-bezier(.6,0,.2,1) backwards}}
.slide{{animation:slide 2.4s .5s cubic-bezier(.6,0,.2,1) backwards}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 3.2s 3s ease-out infinite backwards}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
@keyframes slide{{from{{transform:translateX(-812px)}}}}
@keyframes pulse{{from{{opacity:.6;transform:scale(1)}}70%,to{{opacity:0;transform:scale(3.4)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
{body}
</svg>
"""


def hero(t):
    x0, y = 1, 206
    years = LAST_YEAR - FIRST_YEAR + 1
    step = 812 / years
    ticks, labels = [], []
    for i in range(years * 12 + 1):
        x = x0 + i * step / 12
        size = 22 if i % 12 == 0 else 13 if i % 6 == 0 else 7
        ticks.append(f"M{x:.1f} {y}v{size}")
    for i in range(years):
        labels.append(f'<text class="m" x="{x0 + i * step + 6:.1f}" y="{y + 25}">{FIRST_YEAR + i}</text>')
    end = x0 + 812
    return svg(840, 250, t, f"Tisobyn, iOS developer from Kazakhstan. Building apps since {FIRST_YEAR}.", f"""<text class="in" x="-4" y="74" font-size="92" font-weight="700" letter-spacing="-4">Tisobyn</text>
<text class="in" style="animation-delay:.12s" x="1" y="120" font-size="22">iOS developer from Kazakhstan.</text>
<text class="in" style="animation-delay:.2s;fill:{t['text']}" x="1" y="150" font-size="22">Building apps since {FIRST_YEAR}.</text>
<path d="{''.join(ticks)}" stroke="{t['tick']}" fill="none"/>
{''.join(labels)}
<g transform="translate({x0} {y})"><rect class="grow" y="-1.5" width="812" height="3" fill="{ACCENT}"/></g>
<g class="slide"><circle class="pulse" cx="{end}" cy="{y}" r="6" fill="{ACCENT}"/><circle cx="{end}" cy="{y}" r="6" fill="{ACCENT}"/></g>""")


def frame(w, h, t, stroke=None):
    # Cards are 8px shorter than their image: that is the gap between rows.
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{stroke or t["line"]}"/>'


def store_card(t, i, icon, name, a, b, tech, accent=False):
    color = ACCENT if accent else t["fg"]
    return svg(410, 172, t, f"{name}. {a} {b}", f"""{frame(410, 164, t, ACCENT if accent else None)}
<g class="in" style="animation-delay:{i * .08:.2f}s">
<text x="22" y="42" font-size="20" font-weight="600" letter-spacing="-.3">{escape(name)}</text>
<text class="d" x="22" y="72">{escape(a)}</text>
<text class="d" x="22" y="93">{escape(b)}</text>
<text class="m" x="22" y="140">{escape(tech)}</text>
</g>
<g transform="translate(354 20) scale(1.4)"><path class="draw" pathLength="1" d="{ICONS[icon]}" fill="none" stroke="{color}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></g>""")


def own_card(t, i, name, status, text):
    return svg(410, 100, t, f"{name} ({status}). {text}", f"""{frame(410, 92, t)}
<g class="in" style="animation-delay:{i * .08:.2f}s">
<text x="22" y="39" font-size="18" font-weight="600" letter-spacing="-.2">{escape(name)}</text>
<text class="m" x="388" y="38" text-anchor="end">{escape(status)}</text>
<text class="d" x="22" y="66">{escape(text)}</text>
</g>""")


def link_button(t, i, name):
    return svg(44, 44, t, name.capitalize(), f"""{frame(44, 44, t)}
<g transform="translate(11 11) scale(.917)"><path class="draw" style="animation-delay:{i * .12:.2f}s" pathLength="1" d="{LINKS[name]}" fill="none" stroke="{t['fg']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></g>""")


OUT.mkdir(exist_ok=True)
for theme, t in THEMES.items():
    def save(name, content):
        (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")

    save("hero", hero(t))
    for i, name in enumerate(LINKS):
        save(f"link-{name}", link_button(t, i, name))
    for i, (file, *card) in enumerate(STORE):
        save(file, store_card(t, i, *card))
    save(SITE[0], store_card(t, len(STORE), *SITE[1:], accent=True))
    for i, (file, *card) in enumerate(OWN):
        save(file, own_card(t, i, *card))
