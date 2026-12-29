"""Aggiunge a mappa.json Antartide (AQ) e Artide (ARTIDE, il ghiaccio del polo nord), ricavati dal bianco di satellite.jpg:
così il colore copre proprio quello che si vede, banchise comprese. Va lanciato per ultimo, si può rilanciare.
Uso: python3 crea-poli.py /cartella/dati
"""
import json, sys
import numpy as np
from PIL import Image
src = open("crea-laghi.py").read(); exec(src[:src.index("A = [x for x")])
im = np.asarray(Image.open("satellite.jpg").convert("RGB")).astype(float); H, L, _ = im.shape
J = json.load(open("mappa.json")); J["c"] = [c for c in J["c"] if c["k"] not in ("AQ", "ARTIDE")]
paesi = leggi("ne_10m_admin_0_countries"); R, N = 34, 680  # raggio in gradi dal polo, lato della griglia
def polo(s, geo):  # lon/lat -> piano attorno al polo (azimutale)
    return shapely.transform(geo, lambda c: np.c_[(90 - s * c[:, 1]) * np.sin(np.radians(c[:, 0])), (90 - s * c[:, 1]) * np.cos(np.radians(c[:, 0]))])
def forma(s, soglia):
    g = (np.arange(N) + .5) / N * 2 * R - R; X, Y = np.meshgrid(g, g); r = np.hypot(X, Y); lat = s * (90 - r); lon = np.degrees(np.arctan2(X, Y))
    px = im[np.clip(((90 - lat) / 180 * H).astype(int), 0, H - 1), ((lon + 180) / 360 * L).astype(int) % L]
    bianco = (px.min(2) > soglia) & (r < R - 1); q = 2 * R / N; out = []
    for i in range(N):  # strisce orizzontali di quadretti bianchi
        d = np.flatnonzero(np.diff(np.r_[0, bianco[i].astype(int), 0])); out += [box(-R + a * q, -R + i * q, -R + b * q, -R + (i + 1) * q) for a, b in zip(d[::2], d[1::2])]
    return unary_union(out)
def liscia(g, r): return g.buffer(r).buffer(-2 * r).buffer(r)
def terre(s, nomi=None):
    return unary_union([polo(s, shapely.segmentize(q, 1)).buffer(0) for f in paesi for q in polys(shape(f["geometry"]).buffer(0)) if (nomi is None or f["properties"]["ADM0_A3"] in nomi) and (q.bounds[3] > 64 if s > 0 else q.bounds[1] < -60)])
def taglia(g, s):  # apre il poligono lungo il meridiano 180 e attorno al polo, poi torna a lon/lat proiettato
    e = .012; w = 60 * math.tan(math.radians(e)); g = g.difference(Polygon([(0, 0), (w, -60), (-w, -60)])).difference(Point(0, 0).buffer(.25, 32)); pz = []
    for q in polys(g):
        if q.area < .6: continue
        def giu(ring):
            c = np.array(shapely.segmentize(LineString(ring), .6).coords); r = np.hypot(c[:, 0], c[:, 1]); return [(float(a), float(s * (90 - (0.02 if b < .27 else b)))) for a, b in zip(np.degrees(np.arctan2(c[:, 0], c[:, 1])), r)]
        pz.append(Polygon(giu(q.exterior.coords), [giu(h.coords) for h in q.interiors if Polygon(h).area > .6]))
    return fw(MultiPolygon(pz))
def aggiungi(k, n, en, g, s, ll):
    v = path(g, 2); x, y = proj(*ll); b = g.bounds
    J["c"].append({"k": k, "n": n, "en": en, "en2": en, "c": "x", "q": False, "d": v, "x": round(x, 2), "y": round(y, 2), "b": [round(t, 1) for t in b], "a": round(g.buffer(0).area, 1), "ll": list(ll)}); print(k, len(v), J["c"][-1]["a"])
a = liscia(unary_union([forma(-1, 150), terre(-1, {"ATA"})]), .12)
aggiungi("AQ", "Antartide", "Antarctica", taglia(a.simplify(.05), -1), -1, (60, -82))
t = terre(1); g = forma(1, 200).difference(t.buffer(.02)); g = liscia(g, .07); g = MultiPolygon([q for q in polys(g) if q.area > 1])
aggiungi("ARTIDE", "Artide", "Arctic ice", taglia(g.simplify(.05), 1), 1, (-160, 87))
next(c for c in J["c"] if c["k"] == "JE")["n"] = "Jersey"
json.dump(J, open("mappa.json", "w"), ensure_ascii=False, separators=(",", ":"))
