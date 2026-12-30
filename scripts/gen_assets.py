"""Generate the animated Material 3 Expressive SVGs used by the profile README.

Run: python scripts/gen_assets.py   (writes assets/*-dark.svg and assets/*-light.svg)
GitHub shows SVGs through <img>, so only inline CSS/SMIL animation works: no scripts, no web fonts.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Google Sans','Google Sans Text',Roboto,'Segoe UI',system-ui,sans-serif"
SPRING = "0.34 1.56 0.64 1"  # overshoot, the M3 Expressive "spatial" feel

THEMES = {
    "dark": dict(bg="#0d1117", surface="#1A1D17", container="#232A21", primary="#7DDB8F",
                 on_primary="#00391A", primary_c="#1E5130", secondary_c="#3A4B39",
                 tertiary="#F2B8D8", tertiary_c="#5C2D4A", on="#E2E4DA", muted="#B9C3B4"),
    "light": dict(bg="#ffffff", surface="#F3F8EE", container="#E6EFE1", primary="#106D35",
                  on_primary="#FFFFFF", primary_c="#A6F5B4", secondary_c="#D3E8D1",
                  tertiary="#8B3A6E", tertiary_c="#FFD8EB", on="#181D17", muted="#424940"),
}


def shape(kind, cx, cy, r, n=120):
    """Closed path for an M3 Expressive shape, all with n points so SMIL can morph between them."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        if kind == "cookie":       # 9-sided scalloped cookie
            rr = r * (1 + 0.08 * math.cos(9 * t))
        elif kind == "flower":     # 6 soft petals
            rr = r * (1 + 0.16 * math.cos(6 * t))
        elif kind == "clover":     # 4-leaf clover
            rr = r * (1 + 0.22 * math.cos(4 * t))
        elif kind == "sunny":      # 12-point soft burst
            rr = r * (1 + 0.06 * math.cos(12 * t))
        elif kind == "pill":       # superellipse-ish stadium
            c, s = math.cos(t), math.sin(t)
            p = 2.6
            rr = r / ((abs(c) / 1.35) ** p + (abs(s) / 0.75) ** p) ** (1 / p)
        else:                      # circle
            rr = r
        pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def morph(cx, cy, r, seq, dur, fill, rot_dur, delay=0.0, opacity=1.0, reverse=False):
    paths = [shape(k, cx, cy, r) for k in seq + [seq[0]]]
    n = len(paths) - 1
    key_times = ";".join(f"{i / n:.3f}" for i in range(n + 1))
    splines = ";".join([SPRING] * n)
    spin = "-360" if reverse else "360"
    return f'''<g opacity="{opacity}">
  <path d="{paths[0]}" fill="{fill}">
    <animate attributeName="d" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"
      values="{';'.join(paths)}" keyTimes="{key_times}" calcMode="spline" keySplines="{splines}"/>
    <animateTransform attributeName="transform" type="rotate" dur="{rot_dur}s" repeatCount="indefinite"
      from="0 {cx} {cy}" to="{spin} {cx} {cy}"/>
  </path>
</g>'''


def hero(t):
    w, h = 900, 300
    roles = ["Senior Android Engineer", "Building on-device AI",
             "Kotlin · Compose · Multiplatform", "Shipping with AI coding agents"]
    step = 3.0
    total = step * len(roles)
    role_els = []
    for i, txt in enumerate(roles):
        a, b = i / len(roles), (i + 1) / len(roles)
        eps = 0.02
        kt = f"0;{max(a, 0):.3f};{a + eps:.3f};{b - eps:.3f};{b:.3f};1"
        role_els.append(f'''<text x="56" y="214" font-family="{FONT}" font-size="26" font-weight="500" fill="{t['tertiary']}" opacity="0">{txt}
    <animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="{kt}"/>
    <animateTransform attributeName="transform" type="translate" dur="{total}s" repeatCount="indefinite"
      values="0,14;0,14;0,0;0,0;0,-10;0,-10" keyTimes="{kt}" calcMode="spline"
      keySplines="0 0 1 1;{SPRING};0 0 1 1;0.3 0 0.8 0.15;0 0 1 1"/>
  </text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Raghav Satyadev, Senior Android Engineer building on-device AI">
<style>
  .in {{ opacity:0; animation: rise .9s cubic-bezier(.34,1.56,.64,1) forwards; }}
  .d1 {{ animation-delay:.15s }} .d2 {{ animation-delay:.35s }} .d3 {{ animation-delay:.55s }}
  @keyframes rise {{ from {{ opacity:0; transform: translateY(18px) }} to {{ opacity:1; transform:none }} }}
  .chip {{ animation: pop .8s cubic-bezier(.34,1.56,.64,1) both; transform-box: fill-box; transform-origin:center }}
  @keyframes pop {{ from {{ transform: scale(.4); opacity:0 }} to {{ transform: scale(1); opacity:1 }} }}
</style>
<rect width="{w}" height="{h}" rx="44" fill="{t['surface']}"/>
<clipPath id="c"><rect width="{w}" height="{h}" rx="44"/></clipPath>
<g clip-path="url(#c)">
{morph(760, 120, 118, ["cookie", "flower", "clover", "sunny"], 12, t['primary_c'], 40)}
{morph(620, 250, 52, ["clover", "pill", "cookie", "flower"], 10, t['tertiary_c'], 28, reverse=True)}
{morph(860, 262, 40, ["sunny", "circle", "clover", "cookie"], 9, t['secondary_c'], 22)}
{morph(470, 34, 26, ["flower", "cookie", "circle", "clover"], 8, t['secondary_c'], 18, opacity=0.9)}
<g class="chip" style="animation-delay:.7s">
  <rect x="56" y="40" width="176" height="36" rx="18" fill="{t['primary']}"/>
  <text x="144" y="64" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="600" fill="{t['on_primary']}">Ahmedabad, India</text>
</g>
<text class="in d1" x="56" y="122" font-family="{FONT}" font-size="20" font-weight="500" fill="{t['muted']}">Hi there, I'm</text>
<text class="in d2" x="54" y="172" font-family="{FONT}" font-size="44" font-weight="700" letter-spacing="-0.5" fill="{t['on']}">Raghav Satyadev</text>
{chr(10).join(role_els)}
<text class="in d3" x="56" y="258" font-family="{FONT}" font-size="16" fill="{t['muted']}">Android, Wear OS, Android TV and desktop apps, with on-device LLMs.</text>
</g>
</svg>
'''


def stats(t, years="10", commits_label="1.7k+"):
    w, h = 900, 120
    items = [
        (str(years), "years of Android", None, t['primary_c'], t['primary'], "cookie"),
        (str(commits_label), "commits with AI agents since Sep 2026",
         "Claude Code · Antigravity · now T3 Code", t['tertiary_c'], t['tertiary'], "flower"),
    ]
    els = []
    widths = [300, 584]
    x = 0
    for i, ((num, label, sub, fill, ink, kind), bw) in enumerate(zip(items, widths)):
        d = 0.2 + i * 0.25
        num_size = 22 if len(num) < 3 else (18 if len(num) <= 4 else 16)
        num_y = 68 if num_size >= 18 else 66
        if sub:
            text_el = (
                f'  <text x="{x + 104}" y="54" font-family="{FONT}" font-size="20" font-weight="500" fill="{t["on"]}">{label}</text>\n'
                f'  <text x="{x + 104}" y="79" font-family="{FONT}" font-size="14" font-weight="500" fill="{t["muted"]}">{sub}</text>'
            )
        else:
            text_el = f'  <text x="{x + 104}" y="67" font-family="{FONT}" font-size="20" font-weight="500" fill="{t["on"]}">{label}</text>'
        els.append(f'''<g class="chip" style="animation-delay:{d}s">
  <rect x="{x}" y="10" width="{bw}" height="100" rx="50" fill="{t['container']}"/>
  {morph(x + 54, 60, 34, [kind, "circle", "clover", "sunny"], 10, fill, 30 + 6 * i, delay=d)}
  <text x="{x + 54}" y="{num_y}" text-anchor="middle" font-family="{FONT}" font-size="{num_size}" font-weight="700" fill="{ink}">{num}</text>
{text_el}
</g>''')
        x += bw + 16
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{years} years of Android; {commits_label} commits with AI agents since September 2026 (Claude Code, Antigravity, now T3 Code)">
<style>
  .chip {{ animation: pop .9s cubic-bezier(.34,1.56,.64,1) both; transform-box: fill-box; transform-origin:center }}
  @keyframes pop {{ from {{ transform: scale(.5); opacity:0 }} to {{ transform: scale(1); opacity:1 }} }}
</style>
{chr(10).join(els)}
</svg>
'''


def divider(t):
    w, h = 900, 24
    dots = []
    kinds = ["cookie", "flower", "clover", "sunny", "pill"]
    fills = [t['primary'], t['tertiary'], t['primary_c'], t['tertiary_c'], t['secondary_c']]
    for i in range(5):
        cx = 450 + (i - 2) * 34
        dots.append(morph(cx, 12, 8, [kinds[i], kinds[(i + 1) % 5], "circle"], 6 + i, fills[i], 10 + i * 2, delay=i * 0.3))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="divider">
<rect x="40" y="11" width="320" height="2" rx="1" fill="{t['secondary_c']}"/>
<rect x="540" y="11" width="320" height="2" rx="1" fill="{t['secondary_c']}"/>
{chr(10).join(dots)}
</svg>
'''


# Brand logos: 24x24 paths from Simple Icons (CC0). Portfolio uses an RS monogram on an M3E cookie.
LOGOS = {
    "upwork": "M18.561 13.158c-1.102 0-2.135-.467-3.074-1.227l.228-1.076.008-.042c.207-1.143.849-3.06 2.839-3.06 1.492 0 2.703 1.212 2.703 2.703-.001 1.489-1.212 2.702-2.704 2.702zm0-8.14c-2.539 0-4.51 1.649-5.31 4.366-1.22-1.834-2.148-4.036-2.687-5.892H7.828v7.112c-.002 1.406-1.141 2.546-2.547 2.548-1.405-.002-2.543-1.143-2.545-2.548V3.492H0v7.112c0 2.914 2.37 5.303 5.281 5.303 2.913 0 5.283-2.389 5.283-5.303v-1.19c.529 1.107 1.182 2.229 1.974 3.221l-1.673 7.873h2.797l1.213-5.71c1.063.679 2.285 1.109 3.686 1.109 3 0 5.439-2.452 5.439-5.45 0-3-2.439-5.439-5.439-5.439z",
    "rss": "M19.199 24C19.199 13.467 10.533 4.8 0 4.8V0c13.165 0 24 10.835 24 24h-4.801zM3.291 17.415c1.814 0 3.293 1.479 3.293 3.295 0 1.813-1.485 3.29-3.301 3.29C1.47 24 0 22.526 0 20.71s1.475-3.294 3.291-3.295zM15.909 24h-4.665c0-6.169-5.075-11.245-11.244-11.245V8.09c8.727 0 15.909 7.184 15.909 15.91z",
    "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"
}

# slug, label, brand colour, logo key. Brand fills read well on both GitHub themes, so one file each:
# a <picture> inside a link makes GitHub link to the image instead of the URL.
BUTTONS = [("portfolio", "Portfolio", "#106D35", None),
           ("linkedin", "LinkedIn", "#0A66C2", "linkedin"),
           ("blog", "Blog", "#E8590C", "rss"),
           ("upwork", "Upwork", "#14A800", "upwork")]


def button(label, color, logo, i):
    """M3 Expressive pill button in brand colours, with a springy pop-in."""
    w, h = 62 + 10 * len(label) + 22, 48
    if logo:
        icon = f'<g transform="translate(16 12)"><path d="{LOGOS[logo]}" fill="#ffffff"/></g>'
    else:
        icon = (f'<path d="{shape("cookie", 28, h / 2, 14)}" fill="#ffffff"/>'
                f'<text x="28" y="{h / 2 + 4.5}" text-anchor="middle" font-family="{FONT}" font-size="12" '
                f'font-weight="800" fill="{color}">RS</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<style>
  .b {{ animation: pop .8s cubic-bezier(.34,1.56,.64,1) both; animation-delay:{0.9 + i * 0.12}s; transform-box: fill-box; transform-origin:center }}
  @keyframes pop {{ from {{ transform: scale(.6); opacity:0 }} to {{ transform: scale(1); opacity:1 }} }}
</style>
<g class="b">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{(h - 2) / 2}" fill="{color}"/>
  {icon}
  <text x="52" y="{h / 2 + 6}" font-family="{FONT}" font-size="17" font-weight="600" fill="#ffffff">{label}</text>
</g>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        for kind, fn in (("hero", hero), ("stats", stats), ("divider", divider)):
            (OUT / f"{kind}-{name}.svg").write_text(fn(t), encoding="utf-8", newline="\n")
    for i, (slug, label, color, logo) in enumerate(BUTTONS):
        (OUT / f"btn-{slug}.svg").write_text(button(label, color, logo, i), encoding="utf-8", newline="\n")
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
