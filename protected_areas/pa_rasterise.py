"""Step 1: rasterise every polygon of the OpenStreetMap protected-area export (18 Oct 2026) on the TPI grid.
Writes <OUT>/pa_polygons.pkl and prints one line per polygon."""
import json, re, os, sys, glob, zipfile
import numpy as np
from scipy import ndimage
from matplotlib.path import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import *
from geo import read_geotiff
from proj import tm_forward
from shp import read_shp_polygons, read_dbf

tpi, meta = read_geotiff(TPI_RASTER)
valid = tpi > 0; high = valid & (tpi >= 0.6)
H, W, X0, Y0 = meta["height"], meta["width"], meta["x0"], meta["y0"]
DS = np.load(DISTRICTS_NPZ, allow_pickle=True); dist_id = DS["dist"]; dnames = list(DS["names"])
dc, _ = read_geotiff(DIST_TO_COAST)
sea = dc < 0
region_land = (dist_id >= 0) & ~sea
print("grid", H, W, "valid", valid.sum(), "high", high.sum(), "region land cells", region_land.sum(), "sea", sea.sum())

def mask_of(rings):
    xs = np.concatenate([r[:, 0] for r in rings]); ys = np.concatenate([r[:, 1] for r in rings])
    c0 = max(0, int(np.floor((xs.min() - X0) / 250))); c1 = min(W - 1, int(np.ceil((xs.max() - X0) / 250)))
    r0 = max(0, int(np.floor((Y0 - ys.max()) / 250))); r1 = min(H - 1, int(np.ceil((Y0 - ys.min()) / 250)))
    m = np.zeros((H, W), dtype=bool)
    if c1 < c0 or r1 < r0: return m
    cc, rr = np.meshgrid(np.arange(c0, c1 + 1), np.arange(r0, r1 + 1))
    pts = np.column_stack([X0 + (cc.ravel() + 0.5) * 250, Y0 - (rr.ravel() + 0.5) * 250])
    inside = np.zeros(pts.shape[0], dtype=bool)
    for ring in rings:
        if len(ring) >= 3: inside ^= Path(ring).contains_points(pts)
    m[r0:r1 + 1, c0:c1 + 1] = inside.reshape(cc.shape)
    return m

def ring_area(r):  # shoelace, m2
    x, y = r[:, 0], r[:, 1]; return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

def cat(name):
    low = name.lower()
    if re.search(r"mesire|kent orman|araştırma orman|forest fakültesi|üniversitesi", low): return "recreation"
    if re.search(r"özel çevre koruma", low) or re.search(r"deniz mill", low): return "marine"
    if re.search(r"[а-яА-Я]|Δ|ρ|Εθν", name): return "foreign"
    return "terrestrial"

g = json.load(open(OSM_EXPORT, encoding="utf-8"))
feats = []
for f in g["features"]:
    geom = f["geometry"]; p = f["properties"]
    if geom["type"] == "Polygon": polys = [geom["coordinates"]]
    elif geom["type"] == "MultiPolygon": polys = geom["coordinates"]
    else: continue
    name = p.get("name") or p.get("name:tr") or p.get("name:en") or "(unnamed)"
    rings = []; ll = []; area = 0.0
    for poly in polys:
        for k, ring in enumerate(poly):
            r = np.asarray(ring, dtype=float); ll.append(r)
            x, y = tm_forward(r[:, 0], r[:, 1]); rr = np.column_stack([x, y]); rings.append(rr)
            area += ring_area(rr) * (1 if k == 0 else -1)
    L = np.vstack(ll)
    feats.append(dict(id=p.get("@id"), name=name, cat=cat(name), p=p, rings=rings, lon=float(L[:, 0].mean()), lat=float(L[:, 1].mean()), area_km2=area / 1e6))
print("polygons", len(feats))
for f in feats:
    m = mask_of(f["rings"]); f["mask"] = m
    v = valid & m
    ids, cnt = np.unique(dist_id[m & (dist_id >= 0)], return_counts=True)
    f["districts"] = ", ".join("%s" % dnames[i] for i, c in sorted(zip(ids, cnt), key=lambda t: -t[1])[:3])
    f["cells"] = int(m.sum()); f["in_region"] = int((m & (dist_id >= 0)).sum()); f["valid_in"] = int(v.sum()); f["high_in"] = int((v & high).sum())
    f["mean_in"] = float(tpi[v].mean()) if v.any() else float("nan"); f["max_in"] = float(tpi[v].max()) if v.any() else float("nan")
import pickle
pickle.dump([{k: v for k, v in f.items() if k != "p"} | {"tags": f["p"]} for f in feats], open(os.path.join(OUT, "pa_polygons.pkl"), "wb"))
print("%-4s %-11s %-18s %-58s %8s %6s %6s %5s %4s %7s %7s  %-30s tags" % ("#", "cat", "osm id", "name", "km2", "cells", "inreg", "valid", "high", "lon", "lat", "districts"))
for i, f in enumerate(sorted(feats, key=lambda f: (f["cat"], f["name"], f["id"]))):
    p = f["p"]; tg = ";".join("%s=%s" % (k, p[k]) for k in ("boundary", "leisure", "protect_class", "protection_title", "landuse", "natural", "operator") if p.get(k))
    print("%-4d %-11s %-18s %-58s %8.2f %6d %6d %5d %4d %7.3f %7.3f  %-30s %s" % (i, f["cat"], f["id"], f["name"][:58], f["area_km2"], f["cells"], f["in_region"], f["valid_in"], f["high_in"], f["lon"], f["lat"], f["districts"][:30], tg[:90]))
