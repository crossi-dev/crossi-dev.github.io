"""Draws assets/og-image.png, the picture shown when the site is shared. Needs Pillow, fontTools and brotli."""
import io, pathlib, re
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = 2
f = TTFont(ROOT / "assets/fonts/archivo.woff2"); f.flavor = None
buf = io.BytesIO(); f.save(buf)
AXES = [a.axisTag for a in f["fvar"].axes]

def font(size, weight, width=100):
    buf.seek(0)
    ft = ImageFont.truetype(io.BytesIO(buf.getvalue()), round(size * S))
    ft.set_variation_by_axes([{"wght": weight, "wdth": width}[a] for a in AXES])
    return ft

im = Image.new("RGB", (1200 * S, 630 * S), "#2036d6")
d = ImageDraw.Draw(im)
def text(x, y, s, size, weight, fill="#fff", width=100):
    d.text((x * S, y * S), s, font=font(size, weight, width), fill=fill, anchor="ls")

text(64, 142, "Carlos Rossi", 92, 700, width=112)
text(64, 200, "AI engineer and full-stack developer", 35, 500)
text(64, 246, "AI products built end to end and kept running in production", 27, 500, "#dfe4ff")
css = (ROOT / "site.css").read_text()
cards = [("velora", "Velora", "Commerce run by agents"), ("mapp", "Mapp AI Autos", "Agents for car insurance"),
         ("readers", "Document readers", "From PDF to data"), ("game", "Planet Escaper", "Turn-based browser RPG")]
w, g = 257, 14.6
for i, (k, name, line) in enumerate(cards):
    x = 64 + i * (w + g)
    c = re.search(rf"--{k}:(#[0-9a-f]+)", css)[1]
    d.rounded_rectangle([x * S, 330 * S, (x + w) * S, 462 * S], 18 * S, fill=c)
    text(x + 20, 388, name, 24, 700, "#0f1330")
    text(x + 20, 420, line, 17, 500, "#0f1330")
text(64, 572, "cv.somosvelora.com", 26, 600)
im.save(ROOT / "assets/og-image.png", optimize=True)
