"""The index under the three weighting schemes (Section 3.6.2), from the eight density rasters; writes scenarios.npz for fig6.py."""
import os, numpy as np
import mapbase as M
from geo import read_geotiff
L = {"hotels": "oteller", "beaches": "plajlar", "restaurants": "restoranlar", "marinas": "marinalar", "camping": "kamp_alanlari",
     "museums": "muzeler", "ferry_piers": "feribot_iskeleleri", "blueflag": "mavi_bayrakli_plajlar"}   # file stems of the *_kde.tif rasters
W = {"S1": dict.fromkeys(L, 0.125),
     "S2": {"hotels": .25, "beaches": .20, "restaurants": .15, "marinas": .10, "camping": .10, "museums": .10, "ferry_piers": .05, "blueflag": .05},
     "S3": {"hotels": .15, "beaches": .15, "restaurants": .10, "marinas": .20, "camping": .15, "museums": .05, "ferry_piers": .15, "blueflag": .05}}
K = {k: read_geotiff(M.U + f + "_kde.tif")[0].astype(np.float64) for k, f in L.items()}
out = {}
for s, w in W.items():
    raw = sum(w[k] * K[k] for k in w); out[s] = ((raw - raw.min()) / (raw.max() - raw.min())).astype(np.float32)
np.savez_compressed(os.path.join(M.EXPO, "scenarios.npz"), **out)
print("written; S2 equals the published surface on valid cells:", float(np.abs(out["S2"][M.load()["tpi"] > 0] - M.load()["tpi"][M.load()["tpi"] > 0]).max()) < 1e-5)
