"""Common cartographic base for all maps of the paper (Figs 1, 5, 6 and 10a).

Every map uses the analysis grid (WGS 84 / UTM zone 35N, EPSG:32635, 250 m), the same land and sea
tones, the same province and district-unit boundaries, a graticule in geographic coordinates, a north
arrow and a segmented scale bar.  numpy + matplotlib only.
"""
import os, sys, pickle
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import Polygon as MplPolygon, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "exposure"))
from geo import read_geotiff, rasterize_rings
from shp import read_shp_polygons, read_dbf
from proj import tm_forward, albers_to_utm, albers_forward, albers_inverse

# inputs: the TPI surface, the province layer (Il_polygon) and the 128 district units (TPI_ANALIZ_SONUC), as in exposure/config.py
U = os.environ.get("TPI_INPUT_DIR", os.path.join(ROOT, "data", "inputs")) + os.sep
EXPO = os.environ.get("TPI_OUT_DIR", os.path.join(ROOT, "outputs", "exposure"))
PAOUT = os.environ.get("TPI_PA_OUT", os.path.join(ROOT, "outputs", "protected_areas"))
CACHE = os.path.join(EXPO, "map_base_cache.pkl")

FONT = "Liberation Sans"
plt.rcParams.update({"font.family": FONT, "font.size": 7, "axes.linewidth": 0.6, "pdf.fonttype": 42, "svg.fonttype": "none"})
SEA, LAND, LAND_OUT, FOREIGN = "#bee3f5", "#fbfaf5", "#ece6d3", "#d4d4d4"
TPI_COLORS = ["#b9e8c4", "#fee34c", "#f8b461", "#f25f65", "#a34d4c"]      # the five classes as drawn in Fig. 3
TPI_LABELS = ["Low (0.00–0.20)", "Moderate (0.20–0.40)", "Moderate-high (0.40–0.60)", "High (0.60–0.80)", "Very high (0.80–1.00)"]
PROV_C, UNIT_C, INK, INK2, WATER_INK = "#3f3f3f", "#b5b5b5", "#1a1a1a", "#555555", "#2c6a94"
MARMARA = ["Balıkesir", "Bilecik", "Bursa", "Çanakkale", "Edirne", "İstanbul", "Kırklareli", "Kocaeli", "Sakarya", "Tekirdağ", "Yalova"]
HALO = [pe.withStroke(linewidth=1.3, foreground="white", alpha=0.9)]
HALO_SEA = [pe.withStroke(linewidth=1.2, foreground=SEA, alpha=0.9)]


def tm_inverse(x, y, it=8):
    """Numerical inverse of proj.tm_forward (UTM zone 35N) by Newton iteration."""
    x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float))
    lat = y / 110950.0 / 0.9996; lon = 27.0 + (x - 500000.0) / (111320.0 * np.cos(np.radians(lat)) * 0.9996)
    h = 1e-5
    for _ in range(it):
        fx, fy = tm_forward(lon, lat)
        ax_, ay_ = tm_forward(lon + h, lat); bx_, by_ = tm_forward(lon, lat + h)
        j11, j21 = (ax_ - fx) / h, (ay_ - fy) / h; j12, j22 = (bx_ - fx) / h, (by_ - fy) / h
        det = j11 * j22 - j12 * j21
        dx, dy = x - fx, y - fy
        lon = lon + (j22 * dx - j12 * dy) / det; lat = lat + (-j21 * dx + j11 * dy) / det
    return lon, lat


def load(force=False):
    if os.path.exists(CACHE) and not force:
        return pickle.load(open(CACHE, "rb"))
    tpi, meta = read_geotiff(U + "TPI_kara2.tif")
    H, W, X0, Y0 = meta["height"], meta["width"], meta["x0"], meta["y0"]
    B = dict(tpi=tpi, meta=meta, H=H, W=W, X0=X0, Y0=Y0, ext=[X0, X0 + W * 250, Y0 - H * 250, Y0])
    DS = np.load(os.path.join(EXPO, "districts.npz"), allow_pickle=True)
    B["dist"] = DS["dist"]; B["dnames"] = list(DS["names"])
    D = np.load(os.path.join(EXPO, "derived.npz"), allow_pickle=True)
    classes = list(D["classes"]); water = D["frac"][..., classes.index(80)]
    B["sea"] = D["sea"]; B["lake"] = (water > 0.5) & ~D["sea"]; B["dist_coast"] = D["dist_m"]
    B["nodata"] = D["tot"] == 0            # open-sea cells without any WorldCover pixel: drawn as sea
    # provinces (all of Türkiye, custom Albers) -> UTM
    feats = read_shp_polygons(U + "Il_polygon.shp"); names, rows = read_dbf(U + "Il_polygon.dbf")
    prov = []
    for f, r in zip(feats, rows):
        if not f: continue
        L = np.vstack(f); lon, lat = albers_inverse(L[:, 0], L[:, 1])
        if lon.max() < 25.75 and lat.min() > 40.3:      # Samothrace (Greece) is wrongly attached to Çanakkale in the layer
            continue
        utm = [np.column_stack(albers_to_utm(q[:, 0], q[:, 1])) for q in f]
        prov.append(dict(name=r["Adı"], alb=f, utm=utm, lon=(float(lon.min()), float(lon.max())), lat=(float(lat.min()), float(lat.max()))))
    B["prov"] = prov
    pid = rasterize_rings([p["utm"] for p in prov], meta, fill=-1)
    B["prov_id"] = pid; B["prov_names"] = [p["name"] for p in prov]
    # land outside the national boundary layer: the large component is Greece, small ones are islets and coastline mismatches
    from scipy import ndimage
    odd = ~B["sea"] & ~B["lake"] & ~B["nodata"] & (pid < 0)
    lab, n = ndimage.label(odd)
    sizes = ndimage.sum(odd, lab, range(1, n + 1))
    B["foreign"] = np.isin(lab, 1 + np.where(sizes > 2000)[0])
    # district units (128), custom Albers -> UTM
    df = read_shp_polygons(U + "TPI_ANALIZ_SONUC.shp"); dn, drows = read_dbf(U + "TPI_ANALIZ_SONUC.dbf")
    B["units"] = [[np.column_stack(albers_to_utm(q[:, 0], q[:, 1])) for q in f] for f in df]
    B["unit_rows"] = drows
    pickle.dump(B, open(CACHE, "wb"))
    return B


def base_rgb(B, units_tone=True):
    """Background image: sea and lakes, land of the 128 district units, other land of Türkiye, land outside Türkiye."""
    from matplotlib.colors import to_rgb
    H, W = B["H"], B["W"]
    img = np.empty((H, W, 3), float)
    img[:] = to_rgb(LAND_OUT if units_tone else LAND)
    img[B["foreign"]] = to_rgb(FOREIGN)
    img[B["dist"] >= 0] = to_rgb(LAND)
    img[B["sea"] | B["lake"] | B["nodata"]] = to_rgb(SEA)
    return img


def draw_base(ax, B, units=True, provinces=True, units_tone=True, unit_lw=0.25, prov_lw=0.55, frame=True):
    ext = B["ext"]
    ax.imshow(base_rgb(B, units_tone), extent=ext, interpolation="nearest", zorder=0)
    if units:
        for rings in B["units"]:
            for r in rings:
                ax.plot(r[:, 0], r[:, 1], color=UNIT_C, lw=unit_lw, zorder=1, solid_joinstyle="round")
    if provinces:
        for p in B["prov"]:
            if p["lon"][1] < 25.5 or p["lon"][0] > 31.2 or p["lat"][1] < 39.4 or p["lat"][0] > 41.9: continue
            for r in p["utm"]:
                ax.plot(r[:, 0], r[:, 1], color=PROV_C, lw=prov_lw, zorder=1.2, solid_joinstyle="round")
    ax.set_xlim(ext[0], ext[1]); ax.set_ylim(ext[2], ext[3]); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_edgecolor(INK); s.set_linewidth(0.6); s.set_zorder(20)


def graticule(ax, B, lons=(26, 27, 28, 29, 30), lats=(40, 41), fs=5.6, tick=2200, lines=True, label_top=True, label_right=False,
              label_left=True, label_bottom=True):
    """Ticks and labels where whole-degree meridians and parallels cross the frame; optional faint lines."""
    x0, x1, y0, y1 = B["ext"]
    if lines:
        for L in lons:
            la = np.linspace(39.5, 41.8, 60); x, y = tm_forward(np.full_like(la, L), la)
            ax.plot(x, y, color="#7f8fa0", lw=0.25, ls=(0, (1, 3)), zorder=1.5)
        for P in lats:
            lo = np.linspace(25.6, 30.9, 120); x, y = tm_forward(lo, np.full_like(lo, P))
            ax.plot(x, y, color="#7f8fa0", lw=0.25, ls=(0, (1, 3)), zorder=1.5)
    xs = np.linspace(x0, x1, 2000); ys = np.linspace(y0, y1, 1200)
    for yy, va, lab, sgn in ((y1, "bottom", label_top, 1), (y0, "top", label_bottom, -1)):
        lon, _ = tm_inverse(xs, np.full_like(xs, yy))
        for L in lons:
            if lon.min() < L < lon.max():
                xx = np.interp(L, lon, xs)
                ax.plot([xx, xx], [yy, yy - sgn * tick], color=INK, lw=0.5, zorder=21, clip_on=False)
                if lab: ax.text(xx, yy + sgn * tick * 0.9, "%d° E" % L, ha="center", va=va, fontsize=fs, color=INK2, clip_on=False)
    for xx, ha, lab, sgn in ((x0, "right", label_left, -1), (x1, "left", label_right, 1)):
        _, lat = tm_inverse(np.full_like(ys, xx), ys)
        for P in lats:
            if lat.min() < P < lat.max():
                yy = np.interp(P, lat, ys)
                ax.plot([xx, xx - sgn * tick], [yy, yy], color=INK, lw=0.5, zorder=21, clip_on=False)
                if lab: ax.text(xx + sgn * tick * 0.9, yy, "%d° N" % P, ha=ha, va="center", fontsize=fs, color=INK2, rotation=90, clip_on=False)


def north_arrow(ax, x, y, h=17000, fs=6.5):
    """Two-tone arrow with N; (x, y) is the base centre, h the height in map units."""
    w = h * 0.36
    left = np.array([[x, y + h], [x - w, y], [x, y + h * 0.28]])
    right = np.array([[x, y + h], [x + w, y], [x, y + h * 0.28]])
    ax.add_patch(MplPolygon(left, closed=True, fc=INK, ec=INK, lw=0.4, zorder=22))
    ax.add_patch(MplPolygon(right, closed=True, fc="white", ec=INK, lw=0.4, zorder=22))
    ax.text(x, y + h * 1.08, "N", ha="center", va="bottom", fontsize=fs, fontweight="bold", color=INK, zorder=22, path_effects=HALO)


def scale_bar(ax, x, y, segs=(0, 25, 50, 100), hgt=2600, fs=5.8, unit="km"):
    """Segmented bar; (x, y) is the lower-left corner; segs in km."""
    for i in range(len(segs) - 1):
        a, b = segs[i] * 1000.0, segs[i + 1] * 1000.0
        ax.add_patch(Rectangle((x + a, y), b - a, hgt, fc=INK if i % 2 == 0 else "white", ec=INK, lw=0.4, zorder=22))
    for s in segs:
        ax.text(x + s * 1000.0, y + hgt * 1.5, "%g" % s, ha="center", va="bottom", fontsize=fs, color=INK, zorder=22, path_effects=HALO)
    ax.text(x + segs[-1] * 1000.0 + hgt * 3.4, y + hgt * 1.5, unit, ha="left", va="bottom", fontsize=fs, color=INK, zorder=22, path_effects=HALO)


def label(ax, text, lon, lat, dx=0, dy=0, ha="center", va="center", fs=6, color=INK, style="normal", weight="normal", halo=True, rot=0, z=15, spacing=None):
    x, y = tm_forward(lon, lat)
    t = ax.text(float(x) + dx, float(y) + dy, text, ha=ha, va=va, fontsize=fs, color=color, fontstyle=style, fontweight=weight, rotation=rot,
                zorder=z, path_effects=HALO if halo else None, linespacing=0.95)
    return t


def place(ax, name, lon, lat, dx=3500, dy=0, ha="left", va="center", fs=5.8, ms=1.8, color=INK):
    x, y = tm_forward(lon, lat)
    ax.plot(float(x), float(y), marker="o", ms=ms, mfc="white", mec=INK, mew=0.45, ls="none", zorder=14)
    ax.text(float(x) + dx, float(y) + dy, name, ha=ha, va=va, fontsize=fs, color=color, zorder=15, path_effects=HALO)


# labels shared by the regional maps: (text, lon, lat, rotation, size)
WATER_LABELS = [("BLACK SEA", 29.93, 41.325, 0, 6.6), ("SEA OF MARMARA", 28.25, 40.76, 0, 6.6), ("AEGEAN\nSEA", 26.12, 40.42, 0, 5.6),
                ("Gulf of Saros", 26.55, 40.57, 24, 5.2), ("Strait of\nİstanbul", 29.33, 41.305, 0, 4.8), ("Strait of Çanakkale", 26.615, 40.265, 39, 4.8),
                ("Gulf of İzmit", 29.62, 40.725, 0, 4.6), ("Gulf of Gemlik", 28.93, 40.44, 0, 4.6)]
PROV_LABELS = [("EDİRNE", 26.47, 40.93), ("KIRKLARELİ", 27.35, 41.42), ("TEKİRDAĞ", 27.25, 41.08), ("İSTANBUL", 28.45, 41.22), ("KOCAELİ", 30.02, 40.93),
               ("SAKARYA", 30.33, 40.62), ("YALOVA", 29.17, 40.585), ("BURSA", 29.52, 40.13), ("BİLECİK", 30.07, 40.05), ("BALIKESİR", 27.75, 40.05),
               ("ÇANAKKALE", 26.85, 40.02)]


def water_labels(ax, fs_scale=1.0, minor=True):
    for t, lo, la, rot, fs in WATER_LABELS:
        if not minor and fs < 5.5: continue
        label(ax, t, lo, la, fs=fs * fs_scale, color=WATER_INK, style="italic", rot=rot, halo=False, z=13)
        if minor and "İstanbul" in t:               # leader from the label to the strait
            xa, ya = tm_forward(29.24, 41.265); xb, yb = tm_forward(29.105, 41.185)
            ax.plot([float(xa), float(xb)], [float(ya), float(yb)], color=WATER_INK, lw=0.35, zorder=13)


def province_labels(ax, fs=6.2, color="#444444"):
    for t, lo, la in PROV_LABELS:
        label(ax, t, lo, la, fs=fs, color=color, weight="bold", z=13)


def cell_xy(B, mask):
    rr, cc = np.where(mask)
    return B["X0"] + (cc + 0.5) * 250, B["Y0"] - (rr + 0.5) * 250


if __name__ == "__main__":
    B = load(force=True)
    print("base loaded:", B["H"], B["W"], "sea", int(B["sea"].sum()), "lake", int(B["lake"].sum()), "provinces", len(B["prov"]), "units", len(B["units"]))
    lon, lat = tm_inverse(np.array([B["ext"][0], B["ext"][1], B["ext"][0], B["ext"][1]]), np.array([B["ext"][3], B["ext"][3], B["ext"][2], B["ext"][2]]))
    print("grid corners (lon, lat): NW %.4f %.4f | NE %.4f %.4f | SW %.4f %.4f | SE %.4f %.4f" % (lon[0], lat[0], lon[1], lat[1], lon[2], lat[2], lon[3], lat[3]))
    x, y = tm_forward(np.array([26.0, 30.5]), np.array([39.8, 41.5])); lo2, la2 = tm_inverse(x, y)
    print("round trip check:", lo2, la2)
