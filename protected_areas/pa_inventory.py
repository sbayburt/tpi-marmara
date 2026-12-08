"""Verified protected-area inventory, comparison with official records and Table 9 (revision of December 2026).

Input : <OUT>/pa_polygons.pkl (pa_rasterise.py) (122 OSM polygons of the 18 Oct 2026 export, rasterised on the TPI grid),
        the WDPA October 2026 release (Ramsar polygons), the TPI surface, the district raster and the coast raster.
Output: pa_inventory.csv, official_comparison.csv, pa_metrics_rev7.json, pa_inventory_log.txt
"""
import pickle, sys, os, glob, json, csv, collections
import numpy as np
from scipy import ndimage
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from paths import *
from geo import read_geotiff
from shp import read_shp_polygons, read_dbf
from proj import tm_forward
import official_records as O

tpi, meta = read_geotiff(TPI_RASTER); valid = tpi > 0; high = valid & (tpi >= 0.6)
H, W, X0, Y0 = meta["height"], meta["width"], meta["x0"], meta["y0"]
DS = np.load(DISTRICTS_NPZ, allow_pickle=True); dist_id = DS["dist"]; dnames = list(DS["names"])
dc, _ = read_geotiff(DIST_TO_COAST); sea = dc < 0
region = dist_id >= 0
region_land = region & ~sea
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)

def mask_of(rings):
    xs = np.concatenate([r[:, 0] for r in rings]); ys = np.concatenate([r[:, 1] for r in rings])
    c0 = max(0, int(np.floor((xs.min() - X0) / 250))); c1 = min(W - 1, int(np.ceil((xs.max() - X0) / 250)))
    r0 = max(0, int(np.floor((Y0 - ys.max()) / 250))); r1 = min(H - 1, int(np.ceil((Y0 - ys.min()) / 250)))
    m = np.zeros((H, W), dtype=bool)
    if c1 < c0 or r1 < r0: return m
    cc, rr = np.meshgrid(np.arange(c0, c1 + 1), np.arange(r0, r1 + 1))
    pts = np.column_stack([X0 + (cc.ravel() + 0.5) * 250, Y0 - (rr.ravel() + 0.5) * 250]); inside = np.zeros(pts.shape[0], dtype=bool)
    for ring in rings:
        if len(ring) >= 3: inside ^= Path(ring).contains_points(pts)
    m[r0:r1 + 1, c0:c1 + 1] = inside.reshape(cc.shape); return m

def ring_area(r):
    x, y = r[:, 0], r[:, 1]; return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))

F = pickle.load(open(os.path.join(OUT, "pa_polygons.pkl"), "rb"))
# ---------------------------------------------------------------- WDPA Ramsar polygons
for d_ in sorted(glob.glob(os.path.join(WDPA_DIR, "*", ""))):
    shpf = glob.glob(d_ + "*polygons.shp")
    if not shpf: continue
    gg = read_shp_polygons(shpf[0]); names, rows = read_dbf(shpf[0][:-4] + ".dbf")
    for feat, r in zip(gg, rows):
        if not feat or r["NAME"] not in ("Manyas", "Lake Uluabat"): continue
        rings = [np.column_stack(tm_forward(q[:, 0], q[:, 1])) for q in feat]
        L = np.vstack(feat); mm = mask_of(rings); v = mm & valid
        ids, cnt = np.unique(dist_id[mm & region], return_counts=True)
        F.append(dict(id="wdpa/%s" % r.get("SITE_ID"), name=r["NAME"], cat="terrestrial", rings=rings, lon=float(L[:, 0].mean()), lat=float(L[:, 1].mean()),
                      area_km2=float(sum(ring_area(q) for q in rings)) / 1e6, mask=mm,
                      districts=", ".join(dnames[i] for i, c in sorted(zip(ids, cnt), key=lambda t: -t[1])[:3]),
                      cells=int(mm.sum()), in_region=int((mm & region).sum()), valid_in=int(v.sum()), high_in=int((v & high).sum()),
                      mean_in=float(tpi[v].mean()) if v.any() else float("nan"), max_in=float(tpi[v].max()) if v.any() else float("nan"),
                      tags={"wdpa_desig": r.get("DESIG_ENG"), "wdpa_status_yr": r.get("STATUS_YR"), "wdpa_rep_area_km2": r.get("REP_AREA"),
                            "source": "WDPA October 2026, SITE_ID %s" % r.get("SITE_ID")}))
log("records: %d (122 OSM polygons + %d WDPA Ramsar polygons)" % (len(F), len(F) - 122))

# ---------------------------------------------------------------- classification of every record
NATP = """relation/2125129 way/274952769 way/1356063070 relation/13794225 way/1356060150 relation/2125130 way/1551817183 way/706667093
way/1485270789 relation/16382435 way/236932784 way/1118335213 way/1356249624 relation/18639532 relation/20385142 way/1184809110
way/1023310524 way/1356062443 way/280965711 relation/18639559 way/1081156428 way/1330251746 way/727049334 relation/20234873
way/1356249623 way/635508365 relation/20234872 relation/20448972 way/431791573 way/1055527419 relation/20234870 way/706504710
relation/20065162 way/1007325842""".split()
CLS = {}
for i in NATP: CLS[i] = "NatP"
for i in "way/126625397 relation/1715819 relation/1715007 way/126646011 way/126629460 relation/1715854".split(): CLS[i] = "NP"
CLS["way/1550497166"] = "MNP"; CLS["relation/1715983"] = "HIST"; CLS["way/423938794"] = "WH"
for i in "relation/1717368 relation/1717361 way/126753062".split(): CLS[i] = "NCA"
for i in "way/1353138685 way/1353138494 way/1353138490 way/1353138694 way/1353138693 way/1353138502 relation/20216898".split(): CLS[i] = "WDA"
CLS["relation/16262960"] = "WETN"; CLS["relation/16382124"] = "WETN"; CLS["relation/1715013"] = "RAM"
CLS["wdpa/95403"] = "RAM"; CLS["wdpa/166756"] = "RAM"
CLS["relation/19349776"] = "SEPA"; CLS["way/1414475936"] = "SEPA"
NONSTAT = {"way/718900825": "visitor attraction (butterfly farm); not a designated area",
           "way/1222347070": "wildlife breeding station (facility); not a designated area",
           "way/1349971968": "municipal park ('natural life park'); not a statutory designation"}
EXTRA_SRC = {  # official record for retained polygons that are not in the provincial lists
    "way/1353138490": ("Named as in the national list of wildlife development areas (85 sites; TCDR7); not itemised in the Bursa report", ""),
    "way/1353138694": ("Named as in the national list of wildlife development areas (85 sites; TCDR7); not itemised in the Kocaeli report", ""),
    "way/1353138685": ("Named as in the national list of wildlife development areas; outside the analysis window, not checked", ""),
    "way/126753062": ("Nature conservation area in Bolu and Sakarya; outside the analysis window, not checked", ""),
}
off_by_osm = {}
for r in O.R:
    for i in r["osm"]: off_by_osm[i] = r

inv = []
for f in F:
    i, nm, t = f["id"], f["name"], f["tags"]
    rec = dict(id=i, name=nm, tags=t, f=f)
    if f["cat"] == "foreign":
        rec.update(status="", decision="excluded", reason="outside Türkiye (Bulgaria or Greece)")
    elif f["cat"] == "recreation":
        rec.update(status="", decision="excluded", reason="recreation area, urban forest or research forest; not a conservation designation")
    elif i in NONSTAT:
        rec.update(status="", decision="excluded", reason=NONSTAT[i])
    elif nm == "(unnamed)":
        why = "no name in OpenStreetMap; cannot be matched to any official record"
        if i.startswith("relation/183799") or i.startswith("relation/183798"):
            why += " (one of 17 contiguous unnamed polygons on Marmara Island, mapped together with the named natural sites)"
        if t.get("description"): why += " (description tag: %s)" % t["description"]
        rec.update(status="", decision="excluded", reason=why)
    elif "Doğal Sit" in nm:
        rec.update(status="NS", decision="retained", reason="")
    elif i in CLS:
        rec.update(status=CLS[i], decision="retained", reason="")
    else:
        raise SystemExit("unclassified: %s %s" % (i, nm))
    o = off_by_osm.get(i)
    if o:
        rec.update(off_name=o["name"], off_src=o["source"], off_area=o["area_ha"], off_year=o["year"], off_note=o["note"], province=o["province"])
    elif rec["status"] == "NS":
        rec.update(off_name=nm, off_src="OSMSRC" if str(t.get("source", "")).startswith("http") else "", off_area=None, off_year=None,
                   off_note="natural sites are published by the Ministry as provincial totals or lists, not as a national register of boundaries", province="Balıkesir")
    elif i in EXTRA_SRC:
        rec.update(off_name=nm, off_src="", off_area=None, off_year=None, off_note=EXTRA_SRC[i][0], province="")
    else:
        rec.update(off_name="", off_src="", off_area=None, off_year=None, off_note="", province="")
    rec["marine"] = rec["status"] in ("SEPA", "MNP")
    inv.append(rec)

c = collections.Counter((r["decision"], r["status"] or r["reason"].split(";")[0][:38]) for r in inv)
for k in sorted(c): log("  %-9s %-40s %d" % (k[0], k[1], c[k]))
RET = [r for r in inv if r["decision"] == "retained"]
TER = [r for r in RET if not r["marine"]]
log("retained: %d (terrestrial %d, marine %d); excluded: %d" % (len(RET), len(TER), len(RET) - len(TER), len(inv) - len(RET)))
unmatched = [r["name"] for r in TER if not r["off_src"] and r["status"] != "NS"]
log("retained terrestrial polygons without an itemised official record:", unmatched)

# ---------------------------------------------------------------- Table 9
def stats(m):
    v = valid & m; hv = high & m
    return dict(land_pct=100 * float((region_land & m).sum()) / float(region_land.sum()), valid=int(v.sum()), valid_pct=100 * float(v.sum()) / float(valid.sum()),
                mean=float(tpi[v].mean()) if v.any() else None, max=float(tpi[v].max()) if v.any() else None,
                mass_pct=100 * float(tpi[v].sum()) / float(tpi[valid].sum()), high=int(hv.sum()), high_pct=100 * float(hv.sum()) / float(high.sum()),
                cells_region=int((m & region).sum()), km2_region_land=float((region_land & m).sum()) * 0.0625)
def union(recs):
    m = np.zeros((H, W), bool)
    for r in recs: m |= r["f"]["mask"]
    return m
def table9(recs):
    terr = union(recs); d = ndimage.distance_transform_edt(~terr) * 250
    return terr, dict(inside=stats(terr), within1km=stats(d <= 1000), within3km=stats(d <= 3000))
M = {}
pub = [r for r in inv if r["f"]["cat"] == "terrestrial"]
_, M["as_published_105"] = table9(pub)
terr, M["verified_%d" % len(TER)] = table9(TER)
_, M["verified_plus_unnamed"] = table9(TER + [r for r in inv if r["name"] == "(unnamed)" and r["f"]["cat"] == "terrestrial"])
_, M["verified_without_natural_sites"] = table9([r for r in TER if r["status"] != "NS"])
for k, v in M.items():
    log("== %s" % k)
    for kk, s in v.items():
        log("   %-10s land %.2f%% valid %d (%.2f%%) mean %.4f mass %.2f%% high %d (%.2f%%)" % (kk, s["land_pct"], s["valid"], s["valid_pct"], s["mean"], s["mass_pct"], s["high"], s["high_pct"]))
log("surface: valid %d, high %d, mean %.4f; region land cells %d" % (valid.sum(), high.sum(), tpi[valid].mean(), region_land.sum()))

GROUPS = [("NP", "National parks", ("NP",)), ("NatP", "Nature parks", ("NatP",)), ("WDA", "Wildlife development areas", ("WDA",)),
          ("WET", "Ramsar sites and wetlands of national importance", ("RAM", "WETN")), ("HIST", "Gallipoli Historical Site and Troy World Heritage property", ("HIST", "WH")),
          ("NS", "Natural sites (Marmara Island, Erdek and Bandırma only)", ("NS",)), ("NCA", "Nature conservation areas", ("NCA",))]
G = {}
gm = {}
for code, label, sts in GROUPS:
    recs = [r for r in TER if r["status"] in sts]
    m = union(recs); gm[code] = m
    s = stats(m); s.update(label=label, polygons=len(recs), polygons_in_region=sum(1 for r in recs if r["f"]["in_region"] > 0),
                           polygons_with_valid=sum(1 for r in recs if r["f"]["valid_in"] > 0), sites=len({r["off_name"] or r["name"] for r in recs}))
    G[code] = s
    log("%-58s polygons %2d (in region %2d, with valid cells %2d) land %.2f%% valid %5d (%.2f%%) mean %s max %s mass %.2f%% high %d" % (
        label, s["polygons"], s["polygons_in_region"], s["polygons_with_valid"], s["land_pct"], s["valid"], s["valid_pct"],
        "%.3f" % s["mean"] if s["mean"] is not None else "-", "%.3f" % s["max"] if s["max"] is not None else "-", s["mass_pct"], s["high"]))
# overlaps between regimes
cnt = np.zeros((H, W), np.int16)
for code in gm: cnt += gm[code]
ov = dict(cells_ge1=int((cnt >= 1).sum()), cells_ge2=int((cnt >= 2).sum()), region_land_ge1=int(((cnt >= 1) & region_land).sum()), region_land_ge2=int(((cnt >= 2) & region_land).sum()),
          valid_ge1=int(((cnt >= 1) & valid).sum()), valid_ge2=int(((cnt >= 2) & valid).sum()), high_ge2=int(((cnt >= 2) & high).sum()))
ov["pairs"] = []
codes = list(gm)
for a in range(len(codes)):
    for b in range(a + 1, len(codes)):
        o = gm[codes[a]] & gm[codes[b]]
        if o.any(): ov["pairs"].append(dict(a=codes[a], b=codes[b], cells=int(o.sum()), region_land=int((o & region_land).sum()), valid=int((o & valid).sum())))
log("overlap between regimes:", json.dumps(ov, ensure_ascii=False))
# polygon-level overlaps (any two retained terrestrial polygons)
pp = []
for a in range(len(TER)):
    for b in range(a + 1, len(TER)):
        o = TER[a]["f"]["mask"] & TER[b]["f"]["mask"]
        if o.any(): pp.append((int(o.sum()), int((o & valid).sum()), TER[a]["name"], TER[b]["name"]))
pp.sort(reverse=True)
for p in pp[:14]: log("   overlap %5d cells (%4d valid): %s × %s" % p)
cntp = np.zeros((H, W), np.int16)
for r in TER: cntp += r["f"]["mask"]
ov["polygon_level"] = dict(cells_ge1=int((cntp >= 1).sum()), cells_ge2=int((cntp >= 2).sum()), valid_ge1=int(((cntp >= 1) & valid).sum()), valid_ge2=int(((cntp >= 2) & valid).sum()),
                           region_land_ge1=int(((cntp >= 1) & region_land).sum()), region_land_ge2=int(((cntp >= 2) & region_land).sum()))
log("polygon-level overlap:", ov["polygon_level"])
# marine designations
MAR = {}
for r in RET:
    if r["marine"]:
        m = r["f"]["mask"]; s = stats(m); o = m & terr
        s.update(name=r["name"], overlap_terr_cells=int(o.sum()), overlap_terr_region_land=int((o & region_land).sum()), overlap_terr_valid=int((o & valid).sum()), overlap_terr_high=int((o & high).sum()))
        MAR[r["id"]] = s
        log("%-52s land %.2f%% valid %d (%.2f%%) mean %.3f mass %.2f%% high %d (%.2f%%) | ∩ terrestrial: valid %d, high %d" % (
            r["name"], s["land_pct"], s["valid"], s["valid_pct"], s["mean"], s["mass_pct"], s["high"], s["high_pct"], s["overlap_terr_valid"], s["overlap_terr_high"]))
# high cells inside terrestrial designations: which polygons
for r in TER:
    if r["f"]["high_in"]: log("high-pressure cells inside:", r["name"], r["f"]["high_in"], r["f"]["districts"])
# high cells within 3 km: nearest polygon
idx = ndimage.distance_transform_edt(~terr, return_indices=True)
dmap = idx[0] * 250; near_r, near_c = idx[1]
lab = np.full((H, W), -1, np.int32)
for k, r in enumerate(TER):
    lab[r["f"]["mask"] & (lab < 0)] = k
near = lab[near_r, near_c]
for lim in (1000, 3000):
    sel = high & (dmap <= lim) & ~terr
    ids, cn = np.unique(near[sel], return_counts=True)
    log("high cells within %d m outside the polygons: %d; nearest designation:" % (lim, sel.sum()), "; ".join("%s %d" % (TER[i]["name"][:34], c) for i, c in sorted(zip(ids, cn), key=lambda t: -t[1])[:9]))

# ---------------------------------------------------------------- comparison with official records
def area_ratio(r):
    if r.get("off_area") and r["f"]["area_km2"] > 0: return 100 * (r["f"]["area_km2"] * 100) / r["off_area"]
    return None
COMP = collections.OrderedDict()
for st in ("NP", "NatP", "NCA", "NM", "WDA", "RAM", "WETN", "WETL", "SEPA"):
    rows = [r for r in O.R if r["status"] == st or (st == "NP" and r["status"] == "MNP")]
    inw = [r for r in rows if r["location"] == "in"]
    pres = [r for r in inw if r["osm"]]
    a_all = sum(r["area_ha"] or 0 for r in inw); a_pres = sum(r["area_ha"] or 0 for r in pres)
    COMP[st] = dict(listed_11_provinces=len(rows), in_window=len(inw), in_inventory=len(pres), missing=[r["name"] for r in inw if not r["osm"]],
                    area_in_window_ha=a_all, area_in_inventory_ha=a_pres, area_unknown=sum(1 for r in inw if r["area_ha"] is None))
    log("%-5s listed in 11 provinces %2d | in window %2d | in inventory %2d | official area in window %.0f ha, in inventory %.0f ha (%s) | area not stated for %d" % (
        st, len(rows), len(inw), len(pres), a_all, a_pres, "%.0f%%" % (100 * a_pres / a_all) if a_all else "-", COMP[st]["area_unknown"]))
    if COMP[st]["missing"]: log("       missing:", "; ".join(COMP[st]["missing"]))
rat = [(area_ratio(r), r["name"], r["f"]["area_km2"], r["off_area"]) for r in RET if area_ratio(r) is not None and r["status"] in ("NP", "NatP", "NCA", "WDA", "SEPA", "MNP")]
rat = [x for x in rat if not x[1].startswith("Ayvalık")]   # two polygons for one site whose official area includes sea
rr = np.array([x[0] for x in rat]); big = np.array([x[3] >= 100 for x in rat])
log("OSM polygon area / official area for %d matched sites: median %.0f%%, IQR %.0f-%.0f%%, within ±25%%: %d, within ±50%%: %d" % (
    len(rr), np.median(rr), np.percentile(rr, 25), np.percentile(rr, 75), int(((rr >= 75) & (rr <= 125)).sum()), int(((rr >= 50) & (rr <= 150)).sum())))
log("   sites of 100 ha or more: n=%d, median %.0f%%, within ±25%%: %d, range %.0f-%.0f%% | smaller sites: n=%d, median %.0f%%, within ±25%%: %d, range %.0f-%.0f%%" % (
    big.sum(), np.median(rr[big]), int(((rr[big] >= 75) & (rr[big] <= 125)).sum()), rr[big].min(), rr[big].max(),
    (~big).sum(), np.median(rr[~big]), int(((rr[~big] >= 75) & (rr[~big] <= 125)).sum()), rr[~big].min(), rr[~big].max()))
AREA = dict(n=int(len(rr)), median=float(np.median(rr)), within25=int(((rr >= 75) & (rr <= 125)).sum()), big_n=int(big.sum()), big_median=float(np.median(rr[big])),
            big_within25=int(((rr[big] >= 75) & (rr[big] <= 125)).sum()), big_min=float(rr[big].min()), big_max=float(rr[big].max()),
            small_n=int((~big).sum()), small_median=float(np.median(rr[~big])), small_within25=int(((rr[~big] >= 75) & (rr[~big] <= 125)).sum()), small_min=float(rr[~big].min()), small_max=float(rr[~big].max()))
LOG.extend("     %6.0f%%  %-48s OSM %.1f ha, official %.1f ha" % (x[0], x[1][:48], x[2] * 100, x[3]) for x in sorted(rat))

# ---------------------------------------------------------------- exports
def tag(t, k): return str(t.get(k, "") or "")
with open(os.path.join(OUT, "pa_inventory.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["record_id", "source_dataset", "name_in_source", "designation_category", "decision", "reason_if_excluded", "official_name", "official_source_key",
                "official_area_ha", "designation_year", "note", "osm_boundary", "osm_leisure", "osm_protect_class", "osm_protection_title", "osm_source_tag",
                "polygon_area_ha", "centroid_lon", "centroid_lat", "cells_on_grid", "cells_in_district_units", "valid_TPI_cells", "high_pressure_cells",
                "mean_TPI", "max_TPI", "main_district_units"])
    for r in sorted(inv, key=lambda r: (r["decision"] != "retained", r["status"], r["name"], r["id"])):
        f, t = r["f"], r["tags"]
        w.writerow([r["id"], "WDPA Oct 2026" if r["id"].startswith("wdpa") else "OpenStreetMap, 18 Oct 2026", r["name"], O.STATUS.get(r["status"], ""), r["decision"], r["reason"],
                    r["off_name"], r["off_src"], "" if r["off_area"] is None else r["off_area"], r["off_year"] or "", r["off_note"],
                    tag(t, "boundary"), tag(t, "leisure"), tag(t, "protect_class"), tag(t, "protection_title"), tag(t, "source"),
                    "%.1f" % (f["area_km2"] * 100), "%.4f" % f["lon"], "%.4f" % f["lat"], f["cells"], f["in_region"], f["valid_in"], f["high_in"],
                    "" if not f["valid_in"] else "%.3f" % f["mean_in"], "" if not f["valid_in"] else "%.3f" % f["max_in"], f["districts"]])
with open(os.path.join(OUT, "official_comparison.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["designation_category", "official_name", "province", "district", "official_area_ha", "designation_year", "official_source_key",
                "position_relative_to_analysis_window", "in_inventory", "inventory_record_ids", "note"])
    for r in O.R:
        w.writerow([O.STATUS[r["status"]], r["name"], r["province"], r["district"], "" if r["area_ha"] is None else r["area_ha"], r["year"] or "", r["source"],
                    {"in": "inside", "out": "outside", "edge": "at the northern limit (outside)"}[r["location"]], "yes" if r["osm"] else "no", "; ".join(r["osm"]), r["note"]])
json.dump(dict(table9=M, groups=G, overlap=ov, marine=MAR, comparison=COMP, area_agreement=AREA,
               counts=dict(records=len(inv), retained=len(RET), retained_terrestrial=len(TER), excluded=len(inv) - len(RET),
                           terrestrial_in_region=sum(1 for r in TER if r["f"]["in_region"] > 0), terrestrial_with_valid=sum(1 for r in TER if r["f"]["valid_in"] > 0))),
          open(os.path.join(OUT, "pa_metrics_rev7.json"), "w"), ensure_ascii=False, indent=1)
np.savez_compressed(os.path.join(OUT, "pa_masks_rev7.npz"), terr=terr, **{"g_" + k: v for k, v in gm.items()},
                    sepa=next(r for r in RET if r["id"] == "relation/19349776")["f"]["mask"], saros=next(r for r in RET if r["id"] == "way/1414475936")["f"]["mask"])
open(os.path.join(OUT, "pa_inventory_log.txt"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
pickle.dump([dict(id=r["id"], name=r["name"], status=r["status"], marine=r["marine"], rings=r["f"]["rings"], in_region=r["f"]["in_region"]) for r in RET],
            open(os.path.join(OUT, "pa_rings_rev7.pkl"), "wb"))
