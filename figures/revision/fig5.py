"""Figure 5 — Getis-Ord Gi* classes of the 128 district units (final run, field GiClass of the published district table)
with the high-pressure cells of the 250 m surface: (a) region, (b) İstanbul metropolitan area."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D
import mapbase as M
from mapbase import tm_forward

B = M.load()
x0, x1, y0, y1 = B["ext"]
tpi = B["tpi"]; valid = tpi > 0; high = valid & (tpi >= 0.6)
rows = B["unit_rows"]; dist = B["dist"]
COL = {"Hot 99%": "#B2182B", "Hot 95%": "#EF8A62", "Hot 90%": "#FDDBC7", "Not sig.": "#F4F3EE",
       "Cold 90%": "#D1E5F0", "Cold 95%": "#67A9CF", "Cold 99%": "#2166AC"}
cls = [r["GiClass"] for r in rows]
img = M.base_rgb(B)
water = B["sea"] | B["lake"] | B["nodata"]
for i, c in enumerate(cls):
    img[(dist == i) & ~water] = to_rgb(COL[c])
cent = {}
for i, r in enumerate(rows):
    rr, cc = np.where(dist == i)
    cent[r["Adı"]] = (x0 + (cc.mean() + 0.5) * 250, y1 - (rr.mean() + 0.5) * 250)
hx, hy = M.cell_xy(B, high)

FW, FH = 174 / 25.4, 168 / 25.4
fig = plt.figure(figsize=(FW, FH))
mw = 0.925; mh = mw * FW / FH * (y1 - y0) / (x1 - x0)
axa = fig.add_axes([0.045, 1 - 0.022 - mh, mw, mh])


def draw(ax, lw_u=0.3, lw_p=0.6):
    ax.imshow(img, extent=B["ext"], interpolation="nearest", zorder=0)
    for rings in B["units"]:
        for r in rings:
            ax.plot(r[:, 0], r[:, 1], color="#8c8c8c", lw=lw_u, zorder=1)
    for p in B["prov"]:
        if p["lon"][1] < 25.5 or p["lon"][0] > 31.2 or p["lat"][1] < 39.4 or p["lat"][0] > 41.9: continue
        for r in p["utm"]:
            ax.plot(r[:, 0], r[:, 1], color=M.PROV_C, lw=lw_p, zorder=1.2)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_edgecolor(M.INK); s.set_linewidth(0.6); s.set_zorder(20)


draw(axa)
axa.scatter(hx, hy, s=0.55, marker="s", c="#111111", linewidths=0, zorder=3)
axa.set_xlim(x0, x1); axa.set_ylim(y0, y1)
M.graticule(axa, B, lines=False)
M.water_labels(axa, minor=False)
for name, lo, la, dx, dy, ha in [("Şile", 29.62, 41.12, 0, -5500, "center"), ("Kandıra", 30.15, 41.02, 0, -5000, "center"), ("İzmit", 29.95, 40.80, 2500, 4500, "left"),
                                 ("Yalova", 29.28, 40.60, 0, -5000, "center"), ("Bursa\n(Osmangazi)", 29.02, 40.07, 0, -7500, "center"),
                                 ("Bandırma", 28.02, 40.27, 4000, -4500, "left"), ("Erdek", 27.77, 40.44, -3000, 5500, "right"),
                                 ("Bozcaada", 26.07, 39.845, 5500, 4000, "left"), ("Çanakkale", 26.47, 40.10, 4500, -3500, "left"),
                                 ("Süleymanpaşa", 27.45, 41.02, 0, 5000, "center"), ("Gökçeada\n(edge of window)", 26.02, 40.19, 3500, 6500, "left")]:
    M.label(axa, name, lo, la, dx=dx, dy=dy, ha=ha, fs=5.3, color=M.INK, style="italic")
# frame of panel (b)
bx0, by0 = tm_forward(28.46, 40.775); bx1, by1 = tm_forward(29.53, 41.30)
bx0, by0, bx1, by1 = float(bx0), float(by0), float(bx1), float(by1)
axa.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fc="none", ec=M.INK, lw=0.7, ls=(0, (4, 2)), zorder=6))
axa.text(bx1 - 2500, by1 - 2500, "(b)", fontsize=6.5, fontweight="bold", ha="right", va="top", color=M.INK, zorder=7, path_effects=M.HALO)
sx, sy = tm_forward(28.72, 41.425); M.scale_bar(axa, float(sx), float(sy), segs=(0, 25, 50))
nx, ny = tm_forward(30.40, 41.215); M.north_arrow(axa, float(nx), float(ny))
axa.text(x0 + 4500, y1 - 4500, "(a)", fontsize=8.5, fontweight="bold", va="top", ha="left", color=M.INK, zorder=25, path_effects=M.HALO)

# ---------------------------------------------------------------- (b) enlargement
bw = 0.60; bh = bw * FW / FH * (by1 - by0) / (bx1 - bx0)
axb = fig.add_axes([0.045, 1 - 0.022 - mh - 0.045 - bh, bw, bh])
draw(axb, lw_u=0.45, lw_p=0.8)
plt.rcParams["hatch.linewidth"] = 0.45
gx = x0 + (np.arange(B["W"]) + 0.5) * 250; gy = y1 - (np.arange(B["H"]) + 0.5) * 250
c0, c1 = int((bx0 - x0) / 250) - 2, int((bx1 - x0) / 250) + 3; r0, r1 = int((y1 - by1) / 250) - 2, int((y1 - by0) / 250) + 3
sub = np.kron(high[r0:r1, c0:c1].astype(float), np.ones((4, 4)))            # 62.5 m sub-cells so that the outline follows the cell edges
sx_ = x0 + c0 * 250 + (np.arange(sub.shape[1]) + 0.5) * 62.5; sy_ = y1 - r0 * 250 - (np.arange(sub.shape[0]) + 0.5) * 62.5
axb.contourf(sx_, sy_, sub, levels=[0.5, 1.5], colors="none", hatches=["//////"], zorder=3)
axb.contour(sx_, sy_, sub, levels=[0.5], colors="#111111", linewidths=0.55, zorder=3.1)
axb.set_xlim(bx0, bx1); axb.set_ylim(by0, by1)
NUM = ["Fatih", "Beyoğlu", "Şişli", "BEŞİKTAŞ", "Kağıthane", "Zeytinburnu", "Bakırköy", "Güngören", "Bahçelievler", "Bayrampaşa", "Esenler", "Bağcılar",
       "Gazi Osmanpaşa", "Küçükçekmece", "Avcılar", "Ataşehir", "Kadıköy", "Ümraniye", "Sultangazi", "Esenyurt", "Beylikdüzü", "Sultanbeyli", "Kartal", "Maltepe"]
NAMES = {"Sarıyer": "Sarıyer", "Üsküdar": "Üsküdar unit\n(Üsküdar and Beykoz)", "Arnavutköy": "Arnavutköy unit\n(Arnavutköy and Eyüpsultan)", "Başakşehir": "Başakşehir",
         "Çekmeköy": "Çekmeköy", "Sancaktepe": "Sancaktepe", "Pendik": "Pendik", "Adalar": "Adalar", "Büyükçekmece": "Büyükçekmece", "Şile": "Şile", "Tuzla": "Tuzla",
         "Çatalca": "Çatalca"}
OFF = {"Üsküdar": (2500, 3500), "Arnavutköy": (9000, -6500), "Adalar": (5500, -3500), "Pendik": (-1000, 3000), "Sarıyer": (0, 2500), "Başakşehir": (-1500, 1500),
       "Büyükçekmece": (4500, -1500), "Şile": (-13000, -9000), "Tuzla": (-2500, -1500), "Çatalca": (14500, -16500), "Gebze": (-14000, 2500), "Sancaktepe": (0, 1000)}
for nm, text in NAMES.items():
    cx, cy = cent[nm]; dx, dy = OFF.get(nm, (0, 0))
    if bx0 < cx + dx < bx1 and by0 < cy + dy < by1:
        ci, ri = int((cx + dx - x0) / 250), int((y1 - cy - dy) / 250)
        if B["dnames"][dist[ri, ci]] != nm: print("label outside its unit:", nm, "->", B["dnames"][dist[ri, ci]] if dist[ri, ci] >= 0 else None)
        axb.text(cx + dx, cy + dy, text, ha="center", va="center", fontsize=4.9, color=M.INK, zorder=8, path_effects=M.HALO, linespacing=0.95)
NOFF = {"Fatih": (0, -300), "Beyoğlu": (300, 300), "Kadıköy": (0, -500), "Maltepe": (800, 1500), "Kartal": (0, 800), "Avcılar": (0, 1500), "Zeytinburnu": (-200, 0)}
for k, nm in enumerate(NUM, 1):
    cx, cy = cent[nm]; dx, dy = NOFF.get(nm, (0, 0))
    axb.text(cx + dx, cy + dy, str(k), ha="center", va="center", fontsize=4.9, fontweight="bold", color=M.INK, zorder=9, path_effects=M.HALO)
for t, lo, la, rot, fs in [("BLACK SEA", 29.33, 41.272, 0, 6.2), ("SEA OF MARMARA", 28.82, 40.85, 0, 6.2)]:
    M.label(axb, t, lo, la, fs=fs, color=M.WATER_INK, style="italic", halo=False, z=13)
sx, sy = tm_forward(28.50, 40.795); M.scale_bar(axb, float(sx), float(sy), segs=(0, 5, 10, 20), hgt=900, fs=5.4)
nx, ny = tm_forward(28.505, 40.835); M.north_arrow(axb, float(nx), float(ny), h=5600)
axb.text(bx1 - 1200, by1 - 1200, "(b)", fontsize=8.5, fontweight="bold", va="top", ha="right", color=M.INK, zorder=25, path_effects=M.HALO)

# ---------------------------------------------------------------- legend and key
axl = fig.add_axes([0.045 + bw + 0.02, 1 - 0.022 - mh - 0.045 - bh, 1 - (0.045 + bw + 0.02) - 0.012, bh]); axl.axis("off")
n = {c: cls.count(c) for c in COL}
handles = [Patch(fc=COL[c], ec="#8c8c8c", lw=0.4, label="%s (%d)" % (c.replace("Hot", "Hot spot,").replace("Cold", "Cold spot,").replace("Not sig.", "Not significant"), n[c]))
           for c in ("Hot 99%", "Hot 95%", "Hot 90%", "Not sig.", "Cold 90%", "Cold 95%", "Cold 99%")]
handles += [Patch(fc="white", ec="#111111", lw=0.5, hatch="//////", label="High-pressure cells (TPI ≥ 0.60; n = 2,014):\nsolid black in (a), hatched in (b)"),
            Line2D([], [], color=M.PROV_C, lw=0.9, label="Province boundary"), Line2D([], [], color="#8c8c8c", lw=0.6, label="District-unit boundary")]
leg = axl.legend(handles=handles, loc="upper left", bbox_to_anchor=(0, 1.0), frameon=False, fontsize=6.0, handlelength=1.6, labelspacing=0.4, borderaxespad=0,
                 title="Getis-Ord Gi* class of the district unit\n(number of units)", title_fontsize=6.2)
leg._legend_box.align = "left"
key = ["%d  %s" % (k, {"BEŞİKTAŞ": "Beşiktaş", "Gazi Osmanpaşa": "Gaziosmanpaşa"}.get(nm, nm)) for k, nm in enumerate(NUM, 1)]
half = (len(key) + 1) // 2
axl.text(0.0, 0.43, "District units numbered in (b)", fontsize=6.2, color=M.INK, va="top", ha="left", transform=axl.transAxes)
axl.text(0.0, 0.385, "\n".join(key[:half]), fontsize=5.6, color=M.INK, va="top", ha="left", transform=axl.transAxes, linespacing=1.22)
axl.text(0.52, 0.385, "\n".join(key[half:]), fontsize=5.6, color=M.INK, va="top", ha="left", transform=axl.transAxes, linespacing=1.22)
fig.savefig("Fig5_hotspots.png", dpi=600)
fig.savefig("Fig5_hotspots.pdf")
fig.savefig("Fig5_preview.png", dpi=170)
print("saved; classes", n)
