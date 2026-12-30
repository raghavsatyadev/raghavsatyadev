"""Generate the editorial SVGs used by the profile README.

Run: python scripts/gen_assets.py [years] [commits_label]
Writes the stats strip here, plus the hero and project cards from gen_editorial.py.
The nightly update_profile.py rewrites only the stats strip.
GitHub shows SVGs through <img>, so there are no scripts and no web fonts.
"""
import sys
from pathlib import Path

import gen_editorial
from gen_editorial import PALETTE as THEMES
from gen_editorial import SANS, SERIF

OUT = Path(__file__).resolve().parent.parent / "assets"


def stats(t, years="10", commits_label="1.7k+"):
    label = (f"{years} years of Android; {commits_label} commits with AI agents since September 2026 "
             f"(Claude Code, Antigravity, now T3 Code)")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="120" viewBox="0 0 900 120" role="img" aria-label="{label}">
<rect x=".75" y=".75" width="898.5" height="118.5" rx="14" fill="{t['paper']}" stroke="{t['hair']}" stroke-width="1.5"/>
<path d="M270 24v72" stroke="{t['hair']}" stroke-width="1.5"/>
<text x="112" y="80" text-anchor="end" font-family="{SERIF}" font-size="56" fill="{t['accent']}">{years}</text>
<text x="132" y="55" font-family="{SANS}" font-size="21" fill="{t['ink']}">years of</text>
<text x="132" y="82" font-family="{SANS}" font-size="21" fill="{t['ink']}">Android</text>
<text x="470" y="78" text-anchor="end" font-family="{SERIF}" font-size="50" fill="{t['accent']}">{commits_label}</text>
<text x="490" y="55" font-family="{SANS}" font-size="21" fill="{t['ink']}">commits with AI agents since Sep 2026</text>
<text x="490" y="82" font-family="{SANS}" font-size="17" fill="{t['muted']}">Claude Code · Antigravity · now T3 Code</text>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    values = sys.argv[1:3]
    for name, t in THEMES.items():
        (OUT / f"stats-{name}.svg").write_text(stats(t, *values), encoding="utf-8", newline="\n")
    gen_editorial.write_all(OUT)
    print("wrote", sorted(p.relative_to(OUT).as_posix() for p in OUT.rglob("*.svg")))
