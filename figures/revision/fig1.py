"""Figure 1 — study area: (a) the eleven provinces within Türkiye and the analysis window, (b) the analysis window."""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon, Patch, Rectangle
from matplotlib.lines import Line2D
import mapbase as M
from mapbase import tm_forward, tm_inverse, albers_forward
from shp import read_shp_polygons, read_dbf

B = M.load()
x0, x1, y0, y1 = B["ext"]
FW, FH = 174 / 25.4, 135 / 25.4
fig = plt.figure(figsize=(FW, FH))
# ---------------------------------------------------------------- (b) main map
mw = 0.925; mh = mw * FW / FH * (y1 - y0) / (x1 - x0)
axb = fig.add_axes([0.045, 0.035, mw, mh])
M.draw_base(axb, B)
M.graticule(axb, B, label_top=True, label_bottom=True, label_left=True, label_right=False)
M.water_labels(axb)
M.province_labels(axb)
for t, lo, la, rot, fs in [("Kapıdağ\nPeninsula", 27.88, 40.495, 0, 4.8), ("Gallipoli\nPeninsula", 26.47, 40.36, 38, 4.8), ("Lake İznik", 29.53, 40.435, 0, 4.6),
                           ("Lake Uluabat", 28.60, 40.17, 0, 4.6), ("Lake Manyas", 27.96, 40.195, 0, 4.6)]:
    M.label(axb, t, lo, la, fs=fs, rot=rot, style="italic", color=M.WATER_INK if t.startswith("Lake") else M.INK2, halo=not t.startswith("Lake"), z=13)
for name, lo, la, dx, dy, ha in [("İstanbul", 28.98, 41.01, -3500, 3500, "right"), ("Princes' Islands", 29.09, 40.87, 3500, -3800, "left"), ("Şile", 29.61, 41.18, 3000, 3500, "left"),
                                 ("Kandıra", 30.15, 41.07, 3500, -500, "left"), ("İzmit", 29.92, 40.77, 3500, 1500, "left"),
                                 ("Bursa", 29.06, 40.19, 3500, 0, "left"), ("Mudanya", 28.88, 40.375, 0, -4200, "center"), ("Gemlik", 29.15, 40.43, 3500, -1500, "left"),
                                 ("Erdek", 27.79, 40.40, -3500, 0, "right"), ("Bandırma", 27.97, 40.35, 3500, -1200, "left"), ("Tekirdağ", 27.51, 40.98, 0, 4200, "center"),
                                 ("Şarköy", 27.11, 40.61, 0, 4200, "center"), ("Gelibolu", 26.67, 40.41, 2500, 4000, "left"), ("Çanakkale", 26.41, 40.15, 3000, -4800, "left"),
                                 ("Bozcaada", 26.07, 39.83, 5500, 3500, "left"), ("Silivri", 28.25, 41.075, 0, 4200, "center"), ("Keşan", 26.63, 40.85, 3500, 0, "left"),
                                 ("Enez", 26.085, 40.725, 3500, 2500, "left")]:
    M.place(axb, name, lo, la, dx=dx, dy=dy, ha=ha)
xu, yu = tm_forward(29.22, 40.07)
axb.plot(float(xu), float(yu), marker="^", ms=3.2, mfc=M.INK, mec="white", mew=0.3, ls="none", zorder=14)
axb.text(float(xu) + 3500, float(yu) - 1500, "Uludağ", ha="left", va="center", fontsize=5.8, color=M.INK, zorder=15, path_effects=M.HALO)
M.label(axb, "Marmara I.", 27.60, 40.575, fs=5.2, color=M.INK, z=15)
M.label(axb, "Gökçeada", 26.035, 40.215, fs=5.2, color=M.INK, ha="left", z=15)
M.label(axb, "GREECE", 26.17, 41.03, fs=5.6, color="#7a7a7a", weight="bold", halo=False)
sx, sy = tm_forward(28.93, 41.452)
M.scale_bar(axb, float(sx), float(sy))
nx, ny = tm_forward(30.40, 41.215)
M.north_arrow(axb, float(nx), float(ny))
axb.text(x0 + 4500, y1 - 4500, "(b)", fontsize=8.5, fontweight="bold", va="top", ha="left", color=M.INK, zorder=25, path_effects=M.HALO)

# ---------------------------------------------------------------- (a) locator: the 81 provinces of Türkiye, Albers equal-area conic
# Province polygons: simplemaps.com country file of Türkiye (tr.shp, WGS 84 geographic, 81 provinces; CC BY 4.0, licence in
# data/tr_shp/license_gis.txt). The eleven provinces of the Marmara Region are selected by their licence-plate codes.
top = 0.035 + mh + 0.06
axa = fig.add_axes([0.045, top, 0.42, 1 - top - 0.012])
TR = os.path.join(M.HERE, "data", "tr_shp", "tr")
MARMARA_ID = {"TR10": "Balikesir", "TR11": "Bilecik", "TR16": "Bursa", "TR17": "Çanakkale", "TR22": "Edirne", "TR34": "Istanbul",
              "TR39": "Kirklareli", "TR41": "Kocaeli", "TR54": "Sakarya", "TR59": "Tekirdag", "TR77": "Yalova"}
tr_feats = read_shp_polygons(TR + ".shp"); _, tr_rows = read_dbf(TR + ".dbf")
assert len(tr_feats) == 81 and len({r["id"] for r in tr_rows}) == 81
tr_alb = []
for rings, row in zip(tr_feats, tr_rows):
    pid, pname = row["id"].strip("\x00 "), row["name"].strip("\x00 ")
    inreg = pid in MARMARA_ID
    assert not inreg or MARMARA_ID[pid] == pname, (pid, pname)
    for r in rings:
        xa, ya = albers_forward(r[:, 0], r[:, 1])
        q = np.column_stack([xa, ya]); tr_alb.append(q)
        axa.add_patch(MplPolygon(q, closed=True, fc="#c9a56a" if inreg else "#ebe9e2", ec="#8a6d3b" if inreg else "white", lw=0.25,
                                 zorder=2 if inreg else 1, joinstyle="round"))
assert sum(row["id"].strip("\x00 ") in MARMARA_ID for row in tr_rows) == 11
ex = np.concatenate([np.linspace(x0, x1, 40), np.full(40, x1), np.linspace(x1, x0, 40), np.full(40, x0)])
ey = np.concatenate([np.full(40, y1), np.linspace(y1, y0, 40), np.full(40, y0), np.linspace(y0, y1, 40)])
elon, elat = tm_inverse(ex, ey); ax_, ay_ = albers_forward(elon, elat)
axa.plot(ax_, ay_, color="#b2182b", lw=1.0, zorder=5)
allx = np.concatenate([q[:, 0] for q in tr_alb]); ally = np.concatenate([q[:, 1] for q in tr_alb])
# frame: 45 km of sea beyond the national extent to the east and 60 km to the north; more to the west and south, where the
# Aegean Sea label and the north arrow are placed
axa.set_xlim(allx.min() - 85000, allx.max() + 45000); axa.set_ylim(ally.min() - 70000, ally.max() + 60000)
axa.set_aspect("equal"); axa.set_xticks([]); axa.set_yticks([])
axa.set_facecolor(M.SEA)
for s in axa.spines.values(): s.set_edgecolor(M.INK); s.set_linewidth(0.6)
for t, lo, la, fs, c, w in [("TÜRKİYE", 34.3, 39.0, 7.5, "#5a5a5a", "bold"), ("Black Sea", 34.5, 42.55, 5.6, M.WATER_INK, "normal"),
                            ("Mediterranean Sea", 31.6, 35.65, 5.6, M.WATER_INK, "normal"), ("Aegean\nSea", 26.3, 36.3, 5.2, M.WATER_INK, "normal")]:
    xx, yy = albers_forward(lo, la)
    axa.text(float(xx), float(yy), t, ha="center", va="center", fontsize=fs, color=c, fontweight=w, fontstyle="italic" if c == M.WATER_INK else "normal", zorder=6)
axa.text(0.985, 0.955, "(a)", transform=axa.transAxes, fontsize=8.5, fontweight="bold", va="top", ha="right", color=M.INK, zorder=25)
# lon/lat ticks of the locator
for L in (28, 32, 36, 40, 44):
    xx, yy = albers_forward(np.full(50, L), np.linspace(34.5, 43.5, 50)); axa.plot(xx, yy, color="#7f8fa0", lw=0.25, ls=(0, (1, 3)), zorder=0.5)
    xb = np.interp(axa.get_ylim()[0], yy, xx); axa.text(xb, axa.get_ylim()[0] - 9000, "%d° E" % L, ha="center", va="top", fontsize=5.2, color=M.INK2, clip_on=False)
for P in (36, 38, 40, 42):
    xx, yy = albers_forward(np.linspace(24, 46, 80), np.full(80, P)); axa.plot(xx, yy, color="#7f8fa0", lw=0.25, ls=(0, (1, 3)), zorder=0.5)
    yb = np.interp(axa.get_xlim()[0], xx, yy); axa.text(axa.get_xlim()[0] - 9000, yb, "%d° N" % P, ha="right", va="center", fontsize=5.2, color=M.INK2, clip_on=False, rotation=90)
# north arrow of the locator, turned to the local meridian of the Albers projection
_ax0, _ay0 = albers_forward(np.array([37.55]), np.array([35.35])); _ax1, _ay1 = albers_forward(np.array([37.55]), np.array([35.85]))
_ang = np.arctan2(float(_ax1[0] - _ax0[0]), float(_ay1[0] - _ay0[0]))
_h = 72000.0; _w = _h * 0.36
_rot = lambda pts: np.column_stack([float(_ax0[0]) + pts[:, 0] * np.cos(_ang) + pts[:, 1] * np.sin(_ang), float(_ay0[0]) - pts[:, 0] * np.sin(_ang) + pts[:, 1] * np.cos(_ang)])
axa.add_patch(MplPolygon(_rot(np.array([[0, _h], [-_w, 0], [0, _h * 0.28]])), closed=True, fc=M.INK, ec=M.INK, lw=0.4, zorder=8))
axa.add_patch(MplPolygon(_rot(np.array([[0, _h], [_w, 0], [0, _h * 0.28]])), closed=True, fc="white", ec=M.INK, lw=0.4, zorder=8))
_tn = _rot(np.array([[0, _h * 1.1]]))[0]
axa.text(_tn[0], _tn[1], "N", ha="center", va="bottom", fontsize=6.0, fontweight="bold", color=M.INK, zorder=8, rotation=-np.degrees(_ang))
# scale bar of the locator (200 km)
lx, ly = axa.get_xlim()[1] - 520000, axa.get_ylim()[0] + 38000
for i, (a, b) in enumerate(((0, 200), (200, 400))):
    axa.add_patch(Rectangle((lx + a * 1000, ly), (b - a) * 1000, 9000, fc=M.INK if i == 0 else "white", ec=M.INK, lw=0.4, zorder=8))
for s in (0, 200, 400): axa.text(lx + s * 1000, ly + 15000, "%d" % s, ha="center", va="bottom", fontsize=5.2, color=M.INK, zorder=8)
axa.text(lx + 400000 + 62000, ly + 15000, "km", ha="left", va="bottom", fontsize=5.2, color=M.INK, zorder=8)

# ---------------------------------------------------------------- legend block
axl = fig.add_axes([0.50, top, 0.47, 1 - top - 0.012]); axl.axis("off")
handles = [Patch(fc="#c9a56a", ec="#8a6d3b", lw=0.4, label="The eleven provinces of the Marmara Region (a)"),
           Line2D([], [], color="#b2182b", lw=1.2, label="Analysis window (a); frame of (b) and of all other maps"),
           Patch(fc=M.LAND, ec="#999999", lw=0.4, label="Land of the 128 district units"),
           Patch(fc=M.LAND_OUT, ec="#999999", lw=0.4, label="Other land of Türkiye inside the window"),
           Patch(fc=M.FOREIGN, ec="#999999", lw=0.4, label="Land outside Türkiye"),
           Patch(fc=M.SEA, ec="#999999", lw=0.4, label="Sea and lakes"),
           Line2D([], [], color=M.PROV_C, lw=0.9, label="Province boundary"),
           Line2D([], [], color=M.UNIT_C, lw=0.6, label="Boundary of a district unit"),
           Line2D([], [], marker="o", ls="none", ms=3, mfc="white", mec=M.INK, mew=0.5, label="Place named in the text")]
leg = axl.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=False, fontsize=6.2, handlelength=1.8, labelspacing=0.42, borderaxespad=0)
axl.text(0.0, 0.0, "Projection: WGS 84 / UTM zone 35N (EPSG:32635) in (b), Albers equal-area conic in (a).\nGraticules in geographic coordinates (WGS 84).\n"
                   "Province boundaries in (a): simplemaps.com (CC BY 4.0).",
         transform=axl.transAxes, fontsize=5.6, color=M.INK2, va="bottom", ha="left", linespacing=1.25)
fig.savefig("Fig1_study_area.png", dpi=600)
fig.savefig("Fig1_study_area.pdf")
fig.savefig("Fig1_preview.png", dpi=170)
print("saved")
