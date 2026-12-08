"""Figure 6 — the index under the three weighting scenarios (five pressure classes, land-masked cells)."""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Patch
import mapbase as M
from mapbase import tm_forward

B = M.load()
x0, x1, y0, y1 = B["ext"]
valid = B["tpi"] > 0
T = np.load(os.path.join(M.EXPO, "scenarios.npz"))  # written by scenarios.py
assert np.abs(T["S2"][valid] - B["tpi"][valid]).max() < 1e-5
W = {"S1": [0.125] * 8, "S2": [0.25, 0.20, 0.15, 0.10, 0.10, 0.10, 0.05, 0.05], "S3": [0.15, 0.15, 0.10, 0.20, 0.15, 0.05, 0.15, 0.05]}
IND = ["Hotels", "Beaches", "Restaurants", "Marinas", "Camping areas", "Museums", "Ferry piers", "Blue Flag beaches"]
TITLE = {"S1": "S1  equal weights", "S2": "S2  tourism-oriented weights (Table 1; published surface)", "S3": "S3  infrastructure-oriented weights"}
FW, FH = 174 / 25.4, 99 / 25.4
fig = plt.figure(figsize=(FW, FH))
pw = 0.462; ph = pw * FW / FH * (y1 - y0) / (x1 - x0)
pos = {"S1": (0.035, 0.955 - ph), "S2": (0.035 + pw + 0.028, 0.955 - ph), "S3": (0.035, 0.955 - 2 * ph - 0.075)}
base = M.base_rgb(B, units_tone=False)
for k, (px, py) in pos.items():
    ax = fig.add_axes([px, py, pw, ph])
    img = base.copy(); cl = np.digitize(T[k], [0.2, 0.4, 0.6, 0.8])
    for c in range(5):
        img[valid & (cl == c)] = to_rgb(M.TPI_COLORS[c])
    ax.imshow(img, extent=B["ext"], interpolation="nearest", zorder=0)
    for p in B["prov"]:
        if p["lon"][1] < 25.5 or p["lon"][0] > 31.2 or p["lat"][1] < 39.4 or p["lat"][0] > 41.9: continue
        for r in p["utm"]:
            ax.plot(r[:, 0], r[:, 1], color="#6f6f6f", lw=0.3, zorder=1.2)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_edgecolor(M.INK); s.set_linewidth(0.6); s.set_zorder(20)
    M.graticule(ax, B, lines=False, fs=4.8, tick=3200, label_top=False, label_bottom=True, label_left=True)
    sx, sy = tm_forward(28.78, 41.365); M.scale_bar(ax, float(sx), float(sy), segs=(0, 50, 100), hgt=4200, fs=4.8)
    nx, ny = tm_forward(30.36, 41.16); M.north_arrow(ax, float(nx), float(ny), h=19000, fs=5.0)
    ax.set_title(TITLE[k], fontsize=6.6, loc="left", pad=2.5, color=M.INK, fontweight="bold")
    n_hi = int((valid & (T[k] >= 0.6)).sum())
    ax.text(x0 + 6000, y0 + 7000, "High and very high: %s cells" % format(n_hi, ","), fontsize=5.2, color=M.INK, ha="left", va="bottom", zorder=25, path_effects=M.HALO)
# legend + weights
axl = fig.add_axes([0.035 + pw + 0.028, 0.955 - 2 * ph - 0.075, pw, ph]); axl.axis("off")
handles = [Patch(fc=c, ec="#8c8c8c", lw=0.3, label=l) for c, l in zip(M.TPI_COLORS, M.TPI_LABELS)]
leg = axl.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, 1.02), frameon=False, fontsize=5.9, handlelength=1.5, labelspacing=0.36, borderaxespad=0,
                 title="Pressure class (TPI)", title_fontsize=6.2)
leg._legend_box.align = "left"
tx = 0.47
axl.text(tx, 1.0, "Indicator weights", fontsize=6.2, color=M.INK, va="top", ha="left", transform=axl.transAxes)
cols = [tx, tx + 0.30, tx + 0.40, tx + 0.50]
yy = 0.875
for cx, h in zip(cols, ["", "S1", "S2", "S3"]):
    axl.text(cx, yy, h, fontsize=5.7, color=M.INK, va="top", ha="left" if cx == tx else "right", transform=axl.transAxes, fontweight="bold")
for i, nm in enumerate(IND):
    yy = 0.775 - i * 0.092
    axl.text(cols[0], yy, nm, fontsize=5.7, color=M.INK, va="top", ha="left", transform=axl.transAxes)
    for cx, k in zip(cols[1:], ("S1", "S2", "S3")):
        axl.text(cx, yy, ("%.3f" % W[k][i]) if k == "S1" else ("%.2f" % W[k][i]), fontsize=5.7, color=M.INK, va="top", ha="right", transform=axl.transAxes)
axl.text(0.0, 0.0, "Projection: WGS 84 / UTM zone 35N\n(EPSG:32635); extent as in Fig. 1b.", fontsize=5.2, color=M.INK2, va="bottom", ha="left", transform=axl.transAxes, linespacing=1.25)
fig.savefig("Fig6_scenarios.png", dpi=600); fig.savefig("Fig6_scenarios.pdf"); fig.savefig("Fig6_preview.png", dpi=170)
print("saved")
