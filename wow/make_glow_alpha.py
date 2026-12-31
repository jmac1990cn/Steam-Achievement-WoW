"""Turn WoW's ADD-style flash textures (alpha-less, black = neutral) into
ordinary white-with-alpha PNGs so they can be composited with plain alpha
blending instead of mix-blend-mode (which Chromium isolates inside animated
pseudo-elements).

Reads  wow/original/retail/modern-glow-glow.png, modern-shine.png
Writes wow/art/wow-glow.png, wow/art/wow-shine.png
"""
import pathlib

from PIL import Image, ImageChops

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "wow" / "original" / "retail"
OUT = ROOT / "wow" / "art"


def to_alpha(name, out_name, gain=1.0):
    rgb = Image.open(f"{SRC}/{name}").convert("RGB")
    r, g, b = rgb.split()
    lum = ImageChops.lighter(ImageChops.lighter(r, g), b)  # brightest channel
    if gain != 1.0:
        lum = lum.point(lambda v: min(255, int(v * gain)))
    white = Image.new("L", rgb.size, 255)
    rgba = Image.merge("RGBA", (white, white, white, lum))
    rgba.save(OUT / out_name, optimize=True)
    print(out_name, rgba.size, "alpha bbox", lum.getbbox())


if __name__ == "__main__":
    to_alpha("modern-glow-glow.png", "wow-glow.png")
    to_alpha("modern-shine.png", "wow-shine.png")
