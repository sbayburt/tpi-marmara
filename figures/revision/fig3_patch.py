"""Figure 3 — corrections to the exported map of the index (TPI_Q1.jpg, ArcMap layout, 300 dpi):
  * the indicator box listed seven of the eight indicators (hotels, weight 25%, were missing) and had two typing errors;
  * 'Restaurants & Cafes' -> 'Restaurants' (the layer holds amenity=restaurant only), 'Museums & Historical Sites' -> 'Museums';
  * class limits written with two decimals throughout.
Only these text areas are repainted; the map itself is untouched."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
Image.MAX_IMAGE_PIXELS = None
import os
SRC = os.environ.get("TPI_FIG3_SOURCE", "TPI_Q1.jpg")   # the ArcMap export of Fig. 3 (14041 x 9934 px)
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"; BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
im = Image.open(SRC).convert("RGB"); d = ImageDraw.Draw(im); a = np.asarray(im)
INK = (0, 0, 0)

def check_white(box, what):
    x0, y0, x1, y1 = box; edge = np.concatenate([a[y0, x0:x1].reshape(-1, 3), a[y1, x0:x1].reshape(-1, 3), a[y0:y1, x0].reshape(-1, 3), a[y0:y1, x1].reshape(-1, 3)])
    assert edge.min() >= 248, (what, int(edge.min()))

# 1. indicator box: keep the title, rewrite the list
box = (1190, 8180, 3742, 9582); check_white(box, "indicator box"); d.rectangle(box, fill=(255, 255, 255))
f = ImageFont.truetype(REG, 145)
rows = [("Hotels", "25%"), ("Beaches", "20%"), ("Restaurants", "15%"), ("Marinas", "10%"), ("Camping Areas", "10%"), ("Museums", "10%"), ("Ferry Piers", "5%"), ("Blue Flag Beaches", "5%")]
for k, (lab, val) in enumerate(rows):
    y = 8345 + k * 163
    d.text((1320, y), lab, font=f, fill=INK, anchor="ls"); d.text((3545, y), val, font=f, fill=INK, anchor="rs")
# 2. symbol legend
box = (12292, 6796, 13730, 6928); check_white(box, "symbol legend"); d.rectangle(box, fill=(255, 255, 255))
d.text((12301, 6915), "Restaurants", font=ImageFont.truetype(BOLD, 143), fill=INK, anchor="ls")
# 3. class limits
f = ImageFont.truetype(REG, 112)
ref = f.getbbox("(0.00 - 0.20)", anchor="ls")           # (x0, top, x1, bottom) relative to the baseline anchor
for top, txt in ((9109, "(0.60 - 0.80)"), (9326, "(0.80 - 1.00)")):
    box = (10030, top - 6, 10600, top + 110); check_white(box, "class limits"); d.rectangle(box, fill=(255, 255, 255))
    d.text((10043 - ref[0], top - ref[1]), txt, font=f, fill=INK, anchor="ls")
im.save("Fig3_TPI_map.jpg", quality=95, dpi=(300, 300), subsampling=0)
w, h = im.size
im.resize((4200, int(4200 * h / w)), Image.LANCZOS).save("Fig3_TPI_map_docx.jpg", quality=90, dpi=(600, 600))
im.crop((900, 7700, 4000, 9750)).resize((1033, 683), Image.LANCZOS).save("fig3_chk_box.png")
im.crop((8800, 6200, 13950, 9600)).resize((1288, 850), Image.LANCZOS).save("fig3_chk_leg.png")
print("saved", im.size)
