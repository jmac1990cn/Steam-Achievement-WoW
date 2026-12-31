"""Author the original vector ornaments used by the WoW-style toast.

Everything here is drawn from scratch (no Blizzard art is copied): a carved
corner bracket, a top clasp with a ruby, a winged crest shield that carries
the global unlock percentage, and a faint interior scale tile.

Run:  python gen_art.py     # writes wow/art/*.svg
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "art"
OUT.mkdir(exist_ok=True)

DARK = "#2a1406"


def svg(w, h, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"><defs>{defs}</defs>{body}</svg>'
    )


# ---------------------------------------------------------------- corner ----
CORNER_DEFS = """
<linearGradient id="plate" x1="0" y1="0" x2="0.9" y2="0.9">
  <stop offset="0" stop-color="#fff8da"/><stop offset="0.18" stop-color="#f2d07c"/>
  <stop offset="0.42" stop-color="#c8943a"/><stop offset="0.68" stop-color="#7c4c18"/>
  <stop offset="0.86" stop-color="#e3bb6a"/><stop offset="1" stop-color="#8a5a22"/>
</linearGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#fff3c8"/><stop offset="0.5" stop-color="#e6bd63"/>
  <stop offset="1" stop-color="#96611f"/>
</linearGradient>
<radialGradient id="bead" cx="0.35" cy="0.32" r="0.75">
  <stop offset="0" stop-color="#fffdf0"/><stop offset="0.45" stop-color="#f0c76e"/>
  <stop offset="0.8" stop-color="#a8701f"/><stop offset="1" stop-color="#5a3510"/>
</radialGradient>
"""

CORNER_INNER = """
<!-- carved bracket hugging the corner -->
<path d="M3,3 L30,3 C33.2,3.4 34.6,5 35.4,7.6 C25.6,7.6 16.8,10.6 11.8,16.6
         C7.6,21.6 7.4,28.2 7.6,35.4 C5,34.6 3.4,33.2 3,30 Z"
      fill="url(#plate)" stroke="#2a1406" stroke-width="1.1" stroke-linejoin="round"/>
<path d="M4.6,4.7 L29,4.7" fill="none" stroke="rgba(255,250,228,0.85)" stroke-width="1" stroke-linecap="round"/>
<!-- inner acanthus curl -->
<path d="M14,9 C20.4,10.6 23.4,14.8 24.4,22.4 C20.2,18.2 16,16.2 9.4,15.2
         C11.4,13.2 12.8,11.2 14,9 Z"
      fill="url(#leaf)" stroke="#2a1406" stroke-width="0.9" stroke-linejoin="round"/>
<path d="M13.4,11.2 C17,13.4 19.6,16.4 21.4,20.2" fill="none" stroke="rgba(255,246,214,0.7)" stroke-width="0.7" stroke-linecap="round"/>
<circle cx="8.2" cy="8.2" r="2.5" fill="url(#bead)" stroke="#2a1406" stroke-width="0.8"/>
<!-- trailing leaves along the edges -->
<path d="M38.5,3.4 C42.5,2.8 46.5,3.6 49.4,5.6 C45.2,7 41,6.8 38,5.6 Z"
      fill="url(#leaf)" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
<path d="M3.4,38.5 C2.8,42.5 3.6,46.5 5.6,49.4 C7,45.2 6.8,41 5.6,38 Z"
      fill="url(#leaf)" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
"""

ANGLES = {"tl": 0, "tr": 90, "br": 180, "bl": 270}
for name, deg in ANGLES.items():
    inner = f'<g transform="rotate({deg} 26 26)">{CORNER_INNER}</g>' if deg else CORNER_INNER
    (OUT / f"corner-{name}.svg").write_text(svg(52, 52, inner, CORNER_DEFS), encoding="utf-8")


# ---------------------------------------------------------------- clasp -----
CLASP_DEFS = """
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff9dc"/><stop offset="0.28" stop-color="#f5d480"/>
  <stop offset="0.56" stop-color="#c08b30"/><stop offset="0.8" stop-color="#8a5a1e"/>
  <stop offset="1" stop-color="#e7bf6c"/>
</linearGradient>
<linearGradient id="feather" x1="0" y1="0" x2="1" y2="0.6">
  <stop offset="0" stop-color="#ffeeb4"/><stop offset="0.45" stop-color="#dcae52"/>
  <stop offset="1" stop-color="#8f5c1c"/>
</linearGradient>
<radialGradient id="ruby" cx="0.38" cy="0.32" r="0.8">
  <stop offset="0" stop-color="#ffb08c"/><stop offset="0.3" stop-color="#e0452a"/>
  <stop offset="0.68" stop-color="#8e1c10"/><stop offset="1" stop-color="#3a0a05"/>
</radialGradient>
"""


def clasp(flip=False):
    body = """
<g>
  <!-- wings -->
  <path d="M35,10.5 C29,5.2 19,2.6 4,5.2 C11,8.4 16.4,11.8 20.4,15.6 C25.6,14 30.6,12.4 35,10.5 Z"
        fill="url(#feather)" stroke="#2a1406" stroke-width="1" stroke-linejoin="round"/>
  <path d="M31.6,12.4 C25.4,9.6 18.4,8.8 10.6,10 C16.4,12.4 21.4,14 26,16.6
           C28.6,15.4 30.4,14 31.6,12.4 Z"
        fill="#b47c2a" opacity="0.9" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
  <circle cx="4.6" cy="5.4" r="1.9" fill="#ffe9a8" stroke="#2a1406" stroke-width="0.8"/>
  <path d="M31,8.2 C24,4.6 15,3.6 8,4.6" fill="none" stroke="rgba(255,246,214,0.75)" stroke-width="0.8" stroke-linecap="round"/>
</g>
<g transform="translate(88,0) scale(-1,1)">
  <path d="M35,10.5 C29,5.2 19,2.6 4,5.2 C11,8.4 16.4,11.8 20.4,15.6 C25.6,14 30.6,12.4 35,10.5 Z"
        fill="url(#feather)" stroke="#2a1406" stroke-width="1" stroke-linejoin="round"/>
  <path d="M31.6,12.4 C25.4,9.6 18.4,8.8 10.6,10 C16.4,12.4 21.4,14 26,16.6
           C28.6,15.4 30.4,14 31.6,12.4 Z"
        fill="#b47c2a" opacity="0.9" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
  <circle cx="4.6" cy="5.4" r="1.9" fill="#ffe9a8" stroke="#2a1406" stroke-width="0.8"/>
</g>
<!-- central setting + ruby -->
<path d="M44,0.8 L52.4,8 L44,15.8 L35.6,8 Z" fill="url(#gold)" stroke="#2a1406" stroke-width="1.1" stroke-linejoin="round"/>
<path d="M44,3.4 L49.2,8 L44,13 L38.8,8 Z" fill="url(#ruby)" stroke="#2a1406" stroke-width="0.8"/>
<path d="M42.4,5.6 L44.8,4.4 L46.6,6.4 L43.6,8.6 Z" fill="rgba(255,240,220,0.75)"/>
<path d="M37.6,6.4 L44,1.8 L50.4,6.4" fill="none" stroke="rgba(255,250,228,0.8)" stroke-width="0.8" stroke-linecap="round"/>
<!-- tiny side studs -->
<circle cx="30.6" cy="8.6" r="1.5" fill="#ffe9a8" stroke="#2a1406" stroke-width="0.7"/>
<circle cx="57.4" cy="8.6" r="1.5" fill="#ffe9a8" stroke="#2a1406" stroke-width="0.7"/>
"""
    if flip:
        body = f'<g transform="translate(0,22) scale(1,-1)">{body}</g>'
    return body


(OUT / "clasp-top.svg").write_text(svg(88, 22, clasp(False), CLASP_DEFS), encoding="utf-8")
(OUT / "clasp-bot.svg").write_text(svg(88, 22, clasp(True), CLASP_DEFS), encoding="utf-8")


# ---------------------------------------------------------------- shield ----
SHIELD_DEFS = """
<linearGradient id="rim" x1="0" y1="0" x2="0.25" y2="1">
  <stop offset="0" stop-color="#fffae0"/><stop offset="0.2" stop-color="#f7d986"/>
  <stop offset="0.45" stop-color="#ca963c"/><stop offset="0.7" stop-color="#7f4e18"/>
  <stop offset="0.88" stop-color="#e6be6c"/><stop offset="1" stop-color="#f4d68c"/>
</linearGradient>
<radialGradient id="enamel" cx="0.5" cy="0.28" r="0.86">
  <stop offset="0" stop-color="#ff8a5e"/><stop offset="0.26" stop-color="#d64126"/>
  <stop offset="0.62" stop-color="#8f2013"/><stop offset="0.86" stop-color="#4d100a"/>
  <stop offset="1" stop-color="#2c0805"/>
</radialGradient>
<linearGradient id="wing" x1="0" y1="0" x2="0.9" y2="0.8">
  <stop offset="0" stop-color="#fff6cc"/><stop offset="0.35" stop-color="#ecc468"/>
  <stop offset="0.72" stop-color="#b7802c"/><stop offset="1" stop-color="#7a4a16"/>
</linearGradient>
<radialGradient id="wing2" cx="0.3" cy="0.2" r="0.9">
  <stop offset="0" stop-color="#ffe9a8"/><stop offset="0.6" stop-color="#c18c34"/>
  <stop offset="1" stop-color="#7d4d17"/>
</radialGradient>
<radialGradient id="gem" cx="0.38" cy="0.3" r="0.8">
  <stop offset="0" stop-color="#ffc09c"/><stop offset="0.35" stop-color="#e34a2c"/>
  <stop offset="0.75" stop-color="#8f1d10"/><stop offset="1" stop-color="#3a0a05"/>
</radialGradient>
<linearGradient id="shine" x1="0" y1="0" x2="0.3" y2="1">
  <stop offset="0" stop-color="rgba(255,255,255,0.5)"/><stop offset="0.55" stop-color="rgba(255,255,255,0)"/>
</linearGradient>
"""

WING = """
<path d="M43,22.4 C39.2,15.8 32.4,11.4 21.4,10.8 C26,14.6 28.6,18.6 29.4,23.2
         C24.2,21.8 18.6,22.8 13.4,26.6 C19.6,28 24.8,30.8 28.6,35
         C32.6,30.2 37.6,27.2 44,26.6 Z"
      fill="url(#wing)" stroke="#2a1406" stroke-width="1.1" stroke-linejoin="round"/>
<path d="M41.2,22.8 C37.8,17.8 32.8,14.6 26.6,13.2 C29.8,16.2 31.8,19.2 32.8,22.8
         C35.8,22.2 38.6,22.2 41.2,22.8 Z"
      fill="url(#wing2)" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
<path d="M30.6,30.4 C26,27 21.4,25.4 16.6,25.4 C20.4,27 24,29.2 26.6,32.2 Z"
      fill="#b47c2a" stroke="#2a1406" stroke-width="0.8" stroke-linejoin="round"/>
<path d="M40.8,21 C36.6,16.8 31.6,14.4 26,13.2" fill="none" stroke="rgba(255,250,224,0.8)" stroke-width="0.9" stroke-linecap="round"/>
<circle cx="42.4" cy="19.4" r="2" fill="#ffe7a0" stroke="#2a1406" stroke-width="0.8"/>
"""

SHIELD_BODY = f"""
{ WING }
<g transform="translate(126,0) scale(-1,1)">{ WING }</g>
<!-- crest diamond above the shield -->
<path d="M63,1 L69,7.6 L63,14.2 L57,7.6 Z" fill="url(#rim)" stroke="#2a1406" stroke-width="1.1" stroke-linejoin="round"/>
<path d="M63,3.4 L66.6,7.6 L63,11.8 L59.4,7.6 Z" fill="url(#gem)" stroke="#2a1406" stroke-width="0.7"/>
<!-- shield: rim, enamel, bevels -->
<path d="M41,14.5 C49,12 76,12 84,14.5 C85.6,33 84,46.4 77.6,59
         C71.6,71 66,82 62,93 C58,82 52.4,71 46.4,59 C40,46.4 38.4,33 41,14.5 Z"
      fill="url(#rim)" stroke="#2a1406" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M46,19.6 C52.4,17.7 72.6,17.7 79,19.6 C80.2,34 78.8,45.4 73.4,56.4
         C68.2,66.8 64,76 62,84.4 C60,76 55.8,66.8 50.6,56.4 C45.2,45.4 43.8,34 46,19.6 Z"
      fill="url(#enamel)" stroke="#2a1406" stroke-width="1"/>
<path d="M46.8,20.4 C52.8,18.6 72.2,18.6 78.2,20.4 C79.2,34 77.8,45 72.6,55.8
         C67.6,65.8 63.6,74.6 62,82.4" fill="none" stroke="rgba(0,0,0,0.42)" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M47.4,21 C53.2,19.4 71.8,19.4 77.6,21 C78.4,34 77,44.8 71.9,55.4"
      fill="none" stroke="rgba(255,226,160,0.5)" stroke-width="1" stroke-linecap="round"/>
<ellipse cx="56" cy="30" rx="10" ry="15" fill="url(#shine)" transform="rotate(-18 56 30)"/>
<ellipse cx="62" cy="20" rx="8" ry="2.6" fill="rgba(255,236,200,0.35)"/>
<!-- rivets on the rim shoulders -->
<circle cx="42.8" cy="17.4" r="1.7" fill="#fff3c4" stroke="#2a1406" stroke-width="0.6"/>
<circle cx="85.2" cy="17.4" r="1.7" fill="#fff3c4" stroke="#2a1406" stroke-width="0.6"/>
<circle cx="62" cy="88.6" r="1.6" fill="#fff3c4" stroke="#2a1406" stroke-width="0.6"/>
"""

(OUT / "shield.svg").write_text(svg(106, 96, SHIELD_BODY, SHIELD_DEFS).replace('viewBox="0 0 106 96"', 'viewBox="10 0 106 96"'), encoding="utf-8")


# ----------------------------------------------------------------- tile -----
def tile():
    parts = []
    for row, y in enumerate((0, 16, 32, 48)):
        off = 8 if row % 2 else 0
        for x in range(-16, 64, 16):
            cx = x + off
            # scale / scallop arch
            parts.append(
                f'<path d="M{cx}, {y + 16} a8,8 0 0 1 16,0" fill="none" '
                f'stroke="rgba(255,216,140,0.12)" stroke-width="0.8"/>'
            )
            parts.append(
                f'<circle cx="{cx + 8}" cy="{y + 15.4}" r="0.7" fill="rgba(255,228,170,0.16)"/>'
            )
    # faint diamond glints at the joints
    for y in (0, 16, 32, 48):
        for x in (8, 24, 40, 56):
            parts.append(
                f'<path d="M{x},{y - 1.6} L{x + 1.6},{y} L{x},{y + 1.6} L{x - 1.6},{y} Z" '
                f'fill="rgba(255,222,156,0.07)"/>'
            )
    return svg(48, 48, "".join(parts))


(OUT / "tile.svg").write_text(tile(), encoding="utf-8")

for p in sorted(OUT.glob("*.svg")):
    print(f"{p.name:16s} {p.stat().st_size:6d} bytes")
