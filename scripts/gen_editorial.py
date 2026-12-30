"""Material 3 Expressive project card SVGs for the profile README (static, system fonts only).

Run: python scripts/gen_editorial.py   (writes assets/cards/*-{light,dark}.svg)
"""
import math
from html import escape
from pathlib import Path

FONT = "'Google Sans','Google Sans Text',Roboto,'Segoe UI',system-ui,sans-serif"

PALETTE = {
    "light": dict(surface="#F3F8EE", ink="#181D17", muted="#424940", outline="#D3E8D1"),
    "dark": dict(surface="#1A1D17", ink="#E2E4DA", muted="#B9C3B4", outline="#2E382C"),
}

# slug: (title, pill, tagline, m3e_shape, {theme: (container_bg, blob_fill, accent)})
CARDS = {
    "jobfinder": (
        "JobFinder", "LOCAL AI", "First to apply. Local AI.", "cookie",
        {"light": ("#EEF6E8", "#C8F0CF", "#106D35"), "dark": ("#1B2219", "#1E5130", "#7DDB8F")},
    ),
    "grammarfix": (
        "GrammarFix", "QWEN3 + ASR", "On-device Qwen3 + TinyASR.", "flower",
        {"light": ("#F9EFF5", "#FFD8EB", "#8B3A6E"), "dark": ("#241B22", "#5C2D4A", "#F2B8D8")},
    ),
    "androidworld": (
        "AndroidWorld", "MCP STUDIO", "Desktop ADB studio + MCP.", "clover",
        {"light": ("#EDF3FB", "#CFE2FF", "#1E5AA8"), "dark": ("#18202B", "#1F3B63", "#8EC5FF")},
    ),
    "openplayer": (
        "OpenPlayer", "OFFLINE AUDIO", "Offline music. Zero tracking.", "sunny",
        {"light": ("#F3EFFB", "#E6DAFF", "#5E3FA3"), "dark": ("#201B29", "#422E6B", "#D0BCFF")},
    ),
    "phonebackup": (
        "PhoneBackup", "WI-FI SYNC", "Wi-Fi sync. Private albums.", "pill",
        {"light": ("#EBF6F4", "#C2EFE8", "#0F6B62"), "dark": ("#172322", "#1A4D47", "#7CE0D3")},
    ),
    "appkit": (
        "AppKit", "21 MODULES", "21-module CMP foundation.", "cookie",
        {"light": ("#FAF3E6", "#F9DFB4", "#8F5400"), "dark": ("#241F16", "#543812", "#F4C27F")},
    ),
}


def m3e_shape(kind, cx, cy, r, n=96):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        if kind == "cookie":
            rr = r * (1 + 0.08 * math.cos(9 * t))
        elif kind == "flower":
            rr = r * (1 + 0.14 * math.cos(6 * t))
        elif kind == "clover":
            rr = r * (1 + 0.18 * math.cos(4 * t))
        elif kind == "sunny":
            rr = r * (1 + 0.06 * math.cos(12 * t))
        elif kind == "pill":
            c, s = math.cos(t), math.sin(t)
            rr = r / ((abs(c) / 1.25) ** 2.6 + (abs(s) / 0.85) ** 2.6) ** (1 / 2.6)
        else:
            rr = r
        pts.append(f"{cx + rr * math.cos(t):.1f},{cy + rr * math.sin(t):.1f}")
    return "M" + " L".join(pts) + " Z"


def motif(slug, ink, accent, surface):
    """Crisp iconographic line drawing inside x 216..336, y 28..126."""
    if slug == "jobfinder":
        return f'''<rect x="240" y="30" width="80" height="54" rx="10" stroke="{ink}" opacity=".35"/>
<rect x="230" y="46" width="90" height="58" rx="10" fill="{surface}" stroke="{ink}" opacity=".6"/>
<rect x="218" y="64" width="102" height="60" rx="12" fill="{surface}" stroke="{ink}"/>
<path d="M232 82h52M232 95h70M232 107h58" stroke="{ink}" opacity=".65"/>
<circle cx="320" cy="64" r="9" fill="{accent}" stroke="none"/>'''
    if slug == "grammarfix":
        bars = "".join(f'<path d="M{226 + i * 9} {105 - h}v{2 * h}"/>'
                       for i, h in enumerate([3, 8, 14, 9, 18, 11, 6, 15, 9, 5, 3]))
        return f'''<path d="M222 40h102M222 55h62" stroke="{ink}" opacity=".6"/>
<path d="M222 67q5-7 10 0t10 0 10 0 10 0 10 0 10 0" stroke="{accent}" stroke-width="2"/>
<path d="M298 56l8 8 18-20" stroke="{accent}" stroke-width="2.2"/>
<g stroke="{ink}" stroke-width="1.8">{bars}</g>'''
    if slug == "androidworld":
        return f'''<rect x="210" y="34" width="92" height="70" rx="12" fill="{surface}" stroke="{ink}"/>
<path d="M210 49h92" stroke="{ink}" opacity=".45"/>
<circle cx="220" cy="42" r="2" fill="{ink}" stroke="none"/>
<circle cx="228" cy="42" r="2" fill="{ink}" stroke="none"/>
<path d="M222 64l9 8-9 8M239 81h22" stroke="{accent}" stroke-width="2.2"/>
<rect x="292" y="60" width="40" height="68" rx="11" fill="{surface}" stroke="{ink}"/>
<path d="M305 68h14M304 120h16" stroke="{ink}" opacity=".6"/>
<circle cx="312" cy="94" r="8" stroke="{accent}" stroke-width="1.8"/>
<circle cx="312" cy="94" r="2.8" fill="{accent}" stroke="none"/>'''
    if slug == "openplayer":
        rings = "".join(f'<circle cx="266" cy="79" r="{r}" opacity="{o}"/>'
                        for r, o in [(46, .9), (38, .35), (30, .35), (23, .35)])
        return f'''<g stroke="{ink}">{rings}</g>
<circle cx="266" cy="79" r="15" fill="{accent}" stroke="none"/>
<circle cx="266" cy="79" r="3.5" fill="{surface}" stroke="none"/>
<circle cx="326" cy="36" r="6" stroke="{ink}"/>
<path d="M326 42v32l-22 24" stroke="{accent}" stroke-width="2.2"/>'''
    if slug == "phonebackup":
        tiles = "".join(f'<rect x="{294 + c * 20}" y="{58 + r * 20}" width="16" height="16" rx="4"/>'
                        for r in range(3) for c in range(2))
        return f'''<rect x="212" y="42" width="40" height="76" rx="11" fill="{surface}" stroke="{ink}"/>
<path d="M225 49h14M224 110h16" stroke="{ink}" opacity=".6"/>
<path d="M260 70q8 10 0 20M269 63q14 17 0 34M278 56q20 24 0 48" stroke="{accent}" stroke-width="2"/>
<rect x="288" y="42" width="48" height="84" rx="10" fill="{surface}" stroke="{ink}" opacity=".65"/>
<g stroke="{ink}">{tiles}</g>
<rect x="314" y="98" width="16" height="16" rx="4" fill="{accent}" stroke="none"/>'''
    tiles = "".join(
        f'<rect x="{220 + c * 22}" y="{36 + r * 22}" width="17" height="17" rx="5" '
        + (f'fill="{accent}" stroke="{accent}"/>' if (c, r) == (3, 1) else f'fill="{surface}" opacity="{.95 - .12 * r:.2f}"/>')
        for r in range(4) for c in range(5))
    return f'<g stroke="{ink}">{tiles}</g>'


def card(slug, theme):
    title, pill, tagline, shape_kind, colors = CARDS[slug]
    surface, blob, accent = colors[theme]
    p = PALETTE[theme]
    pill_w = max(78, len(pill) * 7.8 + 24)
    blob_d = m3e_shape(shape_kind, 294, 80, 74)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200" role="img" aria-label="{escape(title)}: {escape(tagline)}">
<clipPath id="c"><rect width="360" height="200" rx="28"/></clipPath>
<g clip-path="url(#c)">
  <rect width="360" height="200" rx="28" fill="{surface}"/>
  <path d="{blob_d}" fill="{blob}" opacity="0.82"/>
  <rect x="22" y="22" width="{pill_w:.0f}" height="24" rx="12" fill="{blob}"/>
  <text x="{22 + pill_w / 2:.1f}" y="38" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" letter-spacing="0.8" fill="{accent}">{escape(pill)}</text>
  <text x="22" y="92" font-family="{FONT}" font-size="28" font-weight="800" letter-spacing="-0.6" fill="{p['ink']}">{escape(title)}</text>
  <g fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
{motif(slug, p['ink'], accent, surface)}
  </g>
  <text x="22" y="172" font-family="{FONT}" font-size="15.5" font-weight="500" fill="{p['muted']}">{escape(tagline)}</text>
</g>
<rect x="0.75" y="0.75" width="358.5" height="198.5" rx="28" fill="none" stroke="{p['outline']}" stroke-width="1.5"/>
</svg>
'''


def write_all(out: Path):
    cards = out / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    for theme in PALETTE:
        for slug in CARDS:
            (cards / f"{slug}-{theme}.svg").write_text(card(slug, theme), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write_all(Path(__file__).resolve().parent.parent / "assets")
