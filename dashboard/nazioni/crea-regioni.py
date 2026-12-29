"""Prepara i confini aggiunti a mano (serve shapely >= 2.1):
 1. divide il Regno Unito di mappa.json in Inghilterra, Scozia, Galles e Irlanda del Nord (confini interni: Natural Earth 10m, map units);
 2. crea regioni.json con le 20 regioni italiane (confini ISTAT, da openpolis/geojson-italy).
Uso: python3 crea-regioni.py ne_10m_admin_0_map_units.geojson limits_IT_regions.geojson
"""
import json, math, sys
import shapely
from shapely.geometry import shape, Polygon, LineString, MultiPolygon
from shapely.ops import polygonize, unary_union, linemerge, transform, nearest_points

S, TX, TY = 179.9787040117577, 500, 260  # stessa proiezione (Natural Earth) di crea-mappa.mjs
def proj(lon, lat):
    l, p = math.radians(lon), math.radians(lat); p2 = p * p; p4 = p2 * p2
    return (TX + S * l * (0.8707 - 0.131979 * p2 + p4 * (-0.013791 + p4 * (0.003971 * p2 - 0.001529 * p4))),
            TY - S * p * (1.007226 + p2 * (0.015085 + p4 * (-0.044475 + 0.028874 * p2 - 0.005916 * p4))))
def fw(g):
    def f(xs, ys, zs=None):
        r = [proj(a, b) for a, b in zip(xs, ys)]; return [a for a, _ in r], [b for _, b in r]
    return transform(f, g)
def inv(x, y):  # inversa per tentativi, basta per i centri
    lon, lat = 0.0, 0.0
    for _ in range(60):
        a, b = proj(lon, lat); lat += (b - y) / S * 57.3 * .9; lon += (x - a) / S * 57.3 / .7 * .8
    return [round(lon, 2), round(lat, 2)]
polys = lambda g: list(g.geoms) if hasattr(g, "geoms") else [g]
def path(g, d):
    out = []
    for p in polys(g):
        for r in [p.exterior, *p.interiors]:
            c = []
            for x, y in list(r.coords)[:-1]:
                t = f"{round(x, d):g}".rstrip() + "," + f"{round(y, d):g}"
                if not c or c[-1] != t: c.append(t)
            if len(c) > 2: out.append("M" + "L".join(c) + "Z")
    return "".join(out)
def voce(k, n, g, d, **x):
    ps = sorted(polys(g), key=lambda p: -p.area); big = MultiPolygon([p for p in ps if p.area >= ps[0].area / 8]); c = ps[0].centroid
    return {"k": k, "n": n, **x, "d": path(g, d), "x": round(c.x, 2), "y": round(c.y, 2), "b": [round(v, 2) for v in big.bounds], "a": round(g.area, 2), "ll": inv(c.x, c.y)}

# ---------- Regno Unito ----------
units = {f["properties"]["GU_A3"]: fw(shape(f["geometry"]).buffer(0)) for f in json.load(open(sys.argv[1]))["features"] if f["properties"]["GU_A3"] in ("ENG", "SCT", "WLS", "NIR")}
M = json.load(open("mappa.json")); i = next((i for i, c in enumerate(M["c"]) if c["k"] == "GB"), None)
if i is not None:
    gb = M["c"][i]; ps = []
    for s in gb["d"].split("M")[1:]:
        p = Polygon([tuple(map(float, q.split(","))) for q in s.rstrip("Z").split("L")]) if s.count("L") > 1 else None
        if p and p.area > 0: ps.append(p.buffer(0))
    cuts = []
    for o in ("SCT", "WLS"):
        l = units["ENG"].boundary.intersection(units[o].buffer(.004)); l = linemerge([x for x in polys(l) if x.geom_type == "LineString" and x.length > 0]); l = max(polys(l), key=lambda x: x.length) if hasattr(l, "geoms") else l
        c = list(l.simplify(.04).coords)
        # le due estremità arrivano fino al mare della carta (che è più semplificata) e lo superano di poco
        main = max(ps, key=lambda p: p.area)
        def fuori(q):
            n = nearest_points(main.exterior, shapely.Point(q))[0]; d = math.hypot(n.x - q[0], n.y - q[1]) or 1; print(o, "estremità a", round(d, 2)); return (n.x + (n.x - q[0]) / d * .05, n.y + (n.y - q[1]) / d * .05)
        cuts.append(LineString([*([fuori(c[0])] if main.contains(shapely.Point(c[0])) else []), *c, *([fuori(c[-1])] if main.contains(shapely.Point(c[-1])) else [])])); print(o, "confine", round(cuts[-1].length, 1), c[0], c[-1])
    parts = {k: [] for k in units}
    for p in ps:
        for f in polygonize(unary_union([p.boundary, *cuts])):
            if p.contains(f.representative_point()): parts[max(units, key=lambda k: (units[k].intersection(f).area, -units[k].distance(f)))].append(f)
    N = {"ENG": ("Inghilterra", "England", 56286961), "SCT": ("Scozia", "Scotland", 5463300), "WLS": ("Galles", "Wales", 3153000), "NIR": ("Irlanda del Nord", "Northern Ireland", 1893700)}
    new = []
    for k, (n, en, pop) in N.items():
        g = unary_union(parts[k]); print(k, round(g.area, 1), "vero", round(units[k].area, 1), "pezzi", len(polys(g)))
        new.append(voce("GB-" + k, n, g, 2, en=en, en2=en, c="eu", q=True, sub="Northern Europe", pop=pop))
    print("somma", round(sum(x["a"] for x in new), 1), "era", gb["a"]); M["c"][i:i + 1] = new
    json.dump(M, open("mappa.json", "w"), ensure_ascii=False, separators=(",", ":"))
    # mari e fiumi: quale delle quattro toccano
    T = {"m-oceano-atlantico": "ENG SCT WLS NIR", "m-mare-di-norvegia": "SCT", "m-mare-del-nord": "ENG SCT", "m-mare-d-irlanda": "ENG SCT WLS NIR", "m-canale-della-manica": "ENG", "f-tamigi": "ENG"}
    A = json.load(open("acqua.json"))
    for x in A:
        if "GB" in (x.get("p") or []): x["p"] = [y for y in x["p"] if y != "GB"] + ["GB-" + y for y in T[x["k"]].split()]
    json.dump(A, open("acqua.json", "w"), ensure_ascii=False, separators=(",", ":"))

# ---------- regioni italiane ----------
R = {21: ("Piemonte", "nord"), 23: ("Valle d'Aosta", "nord"), 25: ("Lombardia", "nord"), 32: ("Trentino-Alto Adige", "nord"), 34: ("Veneto", "nord"), 36: ("Friuli-Venezia Giulia", "nord"), 42: ("Liguria", "nord"), 45: ("Emilia-Romagna", "nord"),
     52: ("Toscana", "centro"), 55: ("Umbria", "centro"), 57: ("Marche", "centro"), 62: ("Lazio", "centro"),
     65: ("Abruzzo", "sud"), 67: ("Molise", "sud"), 72: ("Campania", "sud"), 75: ("Puglia", "sud"), 77: ("Basilicata", "sud"), 78: ("Calabria", "sud"), 82: ("Sicilia", "sud"), 88: ("Sardegna", "sud")}
F = json.load(open(sys.argv[2]))["features"]; ks = [f["properties"]["reg_iso_3166_2"] for f in F]
gs = shapely.coverage_simplify([fw(shape(f["geometry"])) for f in F], .03)
out = []
for k, g in zip(ks, gs):
    n, z = R[int(k[3:])]; ps = polys(g); mx = max(p.area for p in ps); g = MultiPolygon([p for p in ps if p.area > .002 or p.area == mx])
    out.append(voce(k, n, g, 3, c=z, q=True)); print(k, n, out[-1]["a"], out[-1]["ll"], len(polys(g)))
json.dump(out, open("regioni.json", "w"), ensure_ascii=False, separators=(",", ":")); print(len(out), "regioni,", sum(len(x["d"]) for x in out), "caratteri")
