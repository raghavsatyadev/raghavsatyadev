"""Editorial hero banner and project card SVGs for the profile README (static, system fonts only).

Run through gen_assets.py, which writes assets/hero-editorial-*.svg and assets/cards/*.svg.
"""
from html import escape
from pathlib import Path

SERIF = "Georgia,'Times New Roman',serif"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

PALETTE = {
    "light": dict(paper="#FAF7F2", ink="#1B1A17", muted="#57534B", hair="#DDD5C6", accent="#A4481F"),
    "dark": dict(paper="#111318", ink="#EEE9DF", muted="#ADA79C", hair="#343843", accent="#E9A27A"),
}

# slug: (title, italic word, tagline, {theme: (card surface, accent)})
CARDS = {
    "jobfinder": ("Job", "Finder", "First to apply. Local AI.",
                  {"light": ("#FAEFE6", "#A4481F"), "dark": ("#1D1816", "#E9A27A")}),
    "grammarfix": ("Grammar", "Fix", "On-device Qwen3 + TinyASR.",
                   {"light": ("#EEF3E8", "#3F6B34"), "dark": ("#151B17", "#9CCB8B")}),
    "androidworld": ("Android", "World", "Desktop ADB studio + MCP.",
                     {"light": ("#EBF0F6", "#2F568C"), "dark": ("#141A23", "#92B6EA")}),
    "openplayer": ("Open", "Player", "Offline music. Zero tracking.",
                   {"light": ("#F5ECF2", "#80386A"), "dark": ("#1C1620", "#D9A0CB")}),
    "phonebackup": ("Phone", "Backup", "Wi-Fi sync. Private albums.",
                    {"light": ("#E9F3F1", "#1F6A63"), "dark": ("#121C1D", "#7FCBC0")}),
    "appkit": ("App", "Kit", "21-module CMP foundation.",
               {"light": ("#F8F1DF", "#825A09"), "dark": ("#1C1A14", "#DDBB6C")}),
}


def motif(slug, ink, accent, surface):
    """Fine-line drawing inside the box x 214..336, y 24..128 of a 360x200 card."""
    if slug == "jobfinder":  # stacked listings, newest on top
        return f'''<rect x="240" y="30" width="80" height="56" rx="6" stroke="{ink}" opacity=".25"/>
<rect x="230" y="46" width="90" height="60" rx="6" fill="{surface}" stroke="{ink}" opacity=".5"/>
<rect x="218" y="64" width="102" height="62" rx="6" fill="{surface}" stroke="{ink}"/>
<path d="M232 82h52M232 96h72M232 108h60" stroke="{ink}" opacity=".6"/>
<circle cx="320" cy="64" r="9" fill="{accent}" stroke="none"/>
<path d="M320 46v-8M334 50l6-6M338 64h8" stroke="{accent}"/>'''
    if slug == "grammarfix":  # corrected line plus a voice waveform
        bars = "".join(f'<path d="M{226 + i * 9} {107 - h}v{2 * h}"/>'
                       for i, h in enumerate([3, 8, 15, 9, 19, 12, 6, 16, 10, 5, 3]))
        return f'''<path d="M222 40h104M222 56h64" stroke="{ink}" opacity=".55"/>
<path d="M222 68q5-7 10 0t10 0 10 0 10 0 10 0 10 0" stroke="{accent}"/>
<path d="M300 58l8 8 18-20" stroke="{accent}" stroke-width="2"/>
<g stroke="{ink}">{bars}</g>'''
    if slug == "androidworld":  # desktop window wired to a phone
        return f'''<rect x="206" y="34" width="96" height="74" rx="7" stroke="{ink}"/>
<path d="M206 49h96" stroke="{ink}" opacity=".5"/>
<circle cx="215" cy="42" r="1.8"/><circle cx="223" cy="42" r="1.8"/><circle cx="231" cy="42" r="1.8"/>
<path d="M218 64l9 8-9 8M235 82h22" stroke="{accent}" stroke-width="2"/>
<path d="M218 96h56" stroke="{ink}" opacity=".4"/>
<rect x="292" y="62" width="40" height="70" rx="8" fill="{surface}" stroke="{ink}"/>
<path d="M305 69h14M304 124h16" stroke="{ink}" opacity=".6"/>
<circle cx="312" cy="97" r="8" stroke="{accent}"/><circle cx="312" cy="97" r="2.5" fill="{accent}" stroke="none"/>'''
    if slug == "openplayer":  # record and tonearm
        rings = "".join(f'<circle cx="264" cy="80" r="{r}" opacity="{o}"/>'
                        for r, o in [(50, 1), (42, .3), (35, .3), (28, .3)])
        return f'''<g stroke="{ink}">{rings}</g>
<circle cx="264" cy="80" r="17" fill="{accent}" stroke="none"/>
<circle cx="264" cy="80" r="3" fill="{surface}" stroke="none"/>
<circle cx="326" cy="34" r="6" stroke="{ink}"/>
<path d="M326 40v36l-24 26" stroke="{accent}" stroke-width="2"/>
<path d="M305 98l-10 11" stroke="{accent}" stroke-width="6"/>'''
    if slug == "phonebackup":  # phone, Wi-Fi arcs, private album
        tiles = "".join(f'<rect x="{294 + c * 20}" y="{58 + r * 20}" width="16" height="16" rx="3"/>'
                        for r in range(3) for c in range(2))
        return f'''<rect x="212" y="42" width="40" height="76" rx="8" stroke="{ink}"/>
<path d="M225 49h14M224 110h16" stroke="{ink}" opacity=".6"/>
<path d="M260 70q8 10 0 20M269 63q14 17 0 34M278 56q20 24 0 48" stroke="{accent}"/>
<rect x="288" y="42" width="48" height="84" rx="7" stroke="{ink}" opacity=".45"/>
<g stroke="{ink}">{tiles}</g>
<rect x="314" y="98" width="16" height="16" rx="3" fill="{accent}" stroke="none"/>
<path d="M296 50h20" stroke="{ink}"/>'''
    # appkit: 20 modules in a grid, one highlighted
    tiles = "".join(
        f'<rect x="{218 + c * 23}" y="{36 + r * 23}" width="18" height="18" rx="4" '
        + (f'fill="{accent}" stroke="{accent}"/>' if (c, r) == (3, 1) else f'opacity="{.95 - .14 * r:.2f}"/>')
        for r in range(4) for c in range(5))
    return f'<g stroke="{ink}">{tiles}</g>'


def card(slug, theme):
    first, italic, tagline, colors = CARDS[slug]
    surface, accent = colors[theme]
    p = PALETTE[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" role="img" aria-label="{escape(first + italic)}: {escape(tagline)}">
<rect x=".75" y=".75" width="358.5" height="198.5" rx="14" fill="{surface}" stroke="{p['hair']}" stroke-width="1.5"/>
<text x="24" y="62" font-family="{SERIF}" font-size="34" fill="{p['ink']}">{first}</text>
<text x="24" y="100" font-family="{SERIF}" font-size="34" font-style="italic" fill="{accent}">{italic}</text>
<g fill="{p['muted']}" stroke="none" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
<g fill="none">
{motif(slug, p['muted'], accent, surface)}
</g>
</g>
<path d="M24 146h312" stroke="{p['hair']}" stroke-width="1.2"/>
<text x="24" y="176" font-family="{SANS}" font-size="19" fill="{p['muted']}">{escape(tagline)}</text>
</svg>
'''


def hero_art(p):
    """Right-hand line drawing: drafting grid, phone, voice wave and a small neural net."""
    grid = "".join(f"M{x} 40v320" for x in range(800, 1161, 40))
    grid += "".join(f"M780 {y}h390" for y in range(80, 341, 40))
    layers = [(1040, [130, 200, 270]), (1096, [100, 165, 235, 300]), (1148, [160, 240])]
    edges = "".join(f"M{x1} {a}L{x2} {b}"
                    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]) for a in ys1 for b in ys2)
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x, ys in layers for y in ys)
    return f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="{grid}" stroke="{p['hair']}" stroke-width=".8" opacity=".55"/>
<rect x="840" y="64" width="150" height="272" rx="28" fill="{p['paper']}" stroke="{p['ink']}" stroke-width="1.6"/>
<rect x="850" y="74" width="130" height="252" rx="19" stroke="{p['ink']}" stroke-width=".8" opacity=".5"/>
<path d="M895 88h40" stroke="{p['ink']}" stroke-width="1.6"/>
<path d="M868 118h70M868 134h94M868 150h52M868 262h94M868 278h64" stroke="{p['muted']}" stroke-width="1.4" opacity=".6"/>
<path d="M786 200h62c10 0 10-30 20-30s10 62 20 62 10-96 20-96 10 118 20 118 10-78 20-78 10 40 20 40 8-16 16-16h50" stroke="{p['accent']}" stroke-width="2.2"/>
<path d="{edges}" stroke="{p['muted']}" stroke-width=".8" opacity=".55"/>
<g fill="{p['paper']}" stroke="{p['ink']}" stroke-width="1.4">{nodes}</g>
<circle cx="1096" cy="165" r="6" fill="{p['accent']}"/>
<path d="M840 356h150M840 350v12M990 350v12" stroke="{p['muted']}" stroke-width="1"/>
</g>'''


def hero(theme):
    p = PALETTE[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-label="Raghav Satyadev, Android &amp; On-Device AI">
<rect x="1" y="1" width="1198" height="398" rx="18" fill="{p['paper']}" stroke="{p['hair']}" stroke-width="2"/>
<rect x="64" y="70" width="584" height="46" rx="23" fill="none" stroke="{p['hair']}" stroke-width="1.5"/>
<circle cx="90" cy="93" r="5" fill="{p['accent']}"/>
<text x="106" y="100" font-family="{SANS}" font-size="21" fill="{p['muted']}">10+ Years Android · Compose Multiplatform · Local AI</text>
<text x="60" y="218" font-family="{SERIF}" font-size="82" letter-spacing="-1" fill="{p['ink']}">Raghav Satyadev</text>
<text x="64" y="288" font-family="{SERIF}" font-size="54" font-style="italic" fill="{p['accent']}">Android &amp; On-Device AI</text>
<path d="M64 328h120" stroke="{p['ink']}" stroke-width="2"/>
{hero_art(p)}
</svg>
'''


def write_all(out: Path):
    cards = out / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    for theme in PALETTE:
        (out / f"hero-editorial-{theme}.svg").write_text(hero(theme), encoding="utf-8", newline="\n")
        for slug in CARDS:
            (cards / f"{slug}-{theme}.svg").write_text(card(slug, theme), encoding="utf-8", newline="\n")
