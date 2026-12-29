"""Completa acqua.json: laghi, fiumi interi (anche il tratto dentro i laghi) e correzioni a nazioni bagnate, tipi e note.
Poi sistema in mappa.json due confini (Crimea all'Ucraina, Sahara Occidentale separato dal Marocco).
Serve shapely. Dati Natural Earth 1:10m nella cartella passata come argomento.
Uso: python3 crea-laghi.py /cartella/dati
"""
import json, math, re, sys, unicodedata
import shapely
from shapely.geometry import shape, Point, Polygon, MultiPolygon, LineString, MultiLineString, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union, linemerge
D = sys.argv[1]
S, TX, TY = 179.9787040117577, 500, 260  # Natural Earth, come crea-mappa.mjs
def proj(lon, lat):
    l, p = math.radians(lon), math.radians(lat); p2 = p * p; p4 = p2 * p2
    return (TX + S * l * (0.8707 - 0.131979 * p2 + p4 * (-0.013791 + p4 * (0.003971 * p2 - 0.001529 * p4))),
            TY - S * p * (1.007226 + p2 * (0.015085 + p4 * (-0.044475 + 0.028874 * p2 - 0.005916 * p4))))
def inv(x, y):
    Y = (TY - y) / S; p = Y
    for _ in range(30):
        p2 = p * p; p4 = p2 * p2
        p -= (p * (1.007226 + p2 * (.015085 + p4 * (-.044475 + .028874 * p2 - .005916 * p4))) - Y) / (1.007226 + p2 * (.045255 + p4 * (-.311325 + .259866 * p2 - .065076 * p4)))
    p2 = p * p; p4 = p2 * p2
    return [round(math.degrees((x - TX) / S / (.8707 - .131979 * p2 + p4 * (-.013791 + p4 * (.003971 * p2 - .001529 * p4)))), 3), round(math.degrees(p), 3)]
def fw(g): return shapely.transform(g, lambda c: [proj(a, b) for a, b in c])
polys = lambda g: [q for q in (g.geoms if hasattr(g, "geoms") else [g]) if q.geom_type == "Polygon" and q.area > 0]
num = lambda v, d: f"{round(v, d):.{d}f}".rstrip("0").rstrip(".") if d else str(round(v))
def path(g, d):
    out = []
    for p in polys(g):
        p = orient(p, 1.0)
        for r in [p.exterior, *p.interiors]:
            c = []
            for x, y in list(r.coords)[:-1]:
                t = num(x, d) + "," + num(y, d)
                if not c or c[-1] != t: c.append(t)
            if len(c) > 2: out.append("M" + "L".join(c) + "Z")
    return "".join(out)
def voce(g, d, dd=2):
    ps = sorted(polys(g), key=lambda p: -p.area); big = MultiPolygon([p for p in ps if p.area >= ps[0].area / 8]); c = ps[0].centroid
    if not ps[0].contains(c): c = ps[0].representative_point()
    return {"d": path(g, d), "x": round(c.x, dd), "y": round(c.y, dd), "b": [round(v, dd) for v in big.bounds], "a": round(g.area, 4 if g.area < 1 else 2), "ll": inv(c.x, c.y)}
def slug(s):
    s = s.replace("ø", "o").replace("Ø", "O")
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn"); return re.sub(r"^-|-$", "", re.sub(r"[^a-z]+", "-", s.lower()))
leggi = lambda n: json.load(open(f"{D}/{n}.geojson"))["features"]
A = [x for x in json.load(open("acqua.json")) if not x["k"].startswith("l-")]; W = {x["k"]: x for x in A}

# ---------- laghi: nome, [punti dentro (lon, lat), uno per pezzo], nazioni, altri nomi, nota ----------
LAGHI = [l.split("|") for l in """
Lago Superiore|-87.8,47.5 -84.7,46.7|US CA|superior
Lago Huron|-82.2,45 -80.8,45.3 -82.9,46.1 -83.5,44|US CA
Lago Michigan|-86.8,44|US
Lago Erie|-81.2,42.2|US CA
Lago Ontario|-77.8,43.7|US CA
Lago Saint Clair|-82.7,42.5|US CA
Grande Lago degli Orsi|-120.9,66|CA|great bear lake,orsi
Grande Lago degli Schiavi|-114,61.7 -110.2,62.8|CA|great slave lake,schiavi
Lago Winnipeg|-97.8,52.6|CA
Lago Winnipegosis|-100.1,52.6|CA
Lago Manitoba|-98.6,50.9|CA
Lago Athabasca|-109.4,59.2|CA
Lago delle Renne|-102.4,57.3|CA|reindeer lake
Lago dei Boschi|-94.7,49.3|US CA|lake of the woods
Lago Nipigon|-88.5,49.8|CA
Lago Nettilling|-70.5,66.5|CA
Lago Dubawnt|-101.4,63.1|CA
Lago Mistassini|-73.5,50.9|CA
Lago Saint-Jean|-72,48.6|CA
Gran Lago Salato|-112.5,41.2|US|great salt lake,grande lago salato||Non ha uscite verso il mare: per questo è salato
Lago Okeechobee|-80.8,26.9|US
Lago Champlain|-73.3,44.6|US CA
Lago Iliamna|-155.1,59.6|US
Lago Tahoe|-120,39.1|US
Lago Mead|-114.4,36.2|US|||Artificiale: è formato dalla diga di Hoover, sul Colorado
Lago Powell|-110.88,37.32|US|||Artificiale, sul fiume Colorado
Lago Yellowstone|-110.4,44.45|US
Lago di Nicaragua|-85.4,11.5|NI
Lago di Managua|-86.4,12.3|NI
Lago di Chapala|-103,20.25|MX
Lago di Izabal|-89.1,15.55|GT
Lago Atitlán|-91.2,14.7|GT|atitlan
Lago Gatún|-79.9,9.2|PA|gatun||Artificiale: fa parte del Canale di Panama
Lago Enriquillo|-71.6,18.5|DO|||È il punto più basso dei Caraibi, sotto il livello del mare
Lago di Maracaibo|M:Lago de Maracaibo|VE|||È collegato al mare: per molti è una laguna
Lago Titicaca|-69.4,-15.9|PE BO|||Il più grande lago d'acqua dolce del Sud America, a circa 3800 metri
Lago Poopó|-67.1,-18.7|BO|poopo||Oggi è quasi sempre asciutto
Lago Buenos Aires|-72,-46.5|AR CL|general carrera,lago general carrera||In Cile si chiama General Carrera
Lago Argentino|-72.7,-50.2|AR
Lago Viedma|-72.6,-49.6|AR
Mar Chiquita|-62.6,-30.7|AR|||Si chiama mare ma è un lago salato
Lago Nahuel Huapi|-71.5,-40.9|AR
Lago Llanquihue|-72.8,-41.1|CL
Laguna Mirim|-53.1,-32.8|BR UY|lagoa mirim
Lagoa dos Patos|M:Lagoa dos Patos|BR|laguna dei patos,patos||È una laguna, collegata al mare
Lago di Itaipú|-54.4,-24.9|BR PY|itaipu||Artificiale: è formato dalla diga di Itaipú, sul Paraná
Lago di Guri|-62.9,7.4|VE|guri||Artificiale
Lago di Sobradinho|-42.1,-10.1|BR|sobradinho||Artificiale, sul fiume São Francisco
Lago Ladoga|31.5,60.9|RU|||Il più grande lago d'Europa
Lago Onega|35.4,61.8|RU
Lago Il'men'|31.3,58.27|RU|ilmen
Lago Bianco|37.6,60.2|RU|beloe
Lago Artificiale di Rybinsk|38.2,58.6|RU|rybinsk||Artificiale, sul Volga
Lago Artificiale di Samara|49.4,54.6|RU|samara,kujbysev||Artificiale, sul Volga: è il più grande d'Europa tra quelli creati dall'uomo
Lago Peipus|27.4,58.7|EE RU|lago dei ciudi,peipsi
Lago Vänern|13.3,58.9|SE|vanern||Il più grande dell'Unione Europea
Lago Vättern|14.5,58.3|SE|vattern
Lago Mälaren|17.3,59.5|SE|malaren
Lago Hjälmaren|15.8,59.2|SE|hjalmaren
Lago Siljan|14.8,60.9|SE
Lago Mjøsa|11,60.7|NO|mjosa
Lago Saimaa|28.4,62|FI
Lago Päijänne|26,62.2|FI|paijanne
Lago Inari|27.9,69|FI
Lago Oulujärvi|27.3,64.3|FI|oulujarvi
IJsselmeer|5.3,52.7|NL|||Era un golfo: è diventato un lago con la grande diga del 1932
Lago Müritz|12.7,53.4|DE|muritz
Lago Śniardwy|21.7,53.75|PL|sniardwy
Lough Neagh|-6.4,54.6|GB-NIR|||Il più grande lago del Regno Unito
Lough Corrib|-9.2,53.45|IE
Lough Derg|-8.3,52.95|IE
Loch Ness|-4.45,57.3|GB-SCT
Loch Lomond|-4.6,56.1|GB-SCT
Lago Balaton|17.8,46.9|HU
Lago di Neusiedl|16.8,47.8|AT HU|neusiedler see,neusiedl,fertö
Lago Lemano|6.5,46.45|CH FR|lago di ginevra,ginevra,leman
Lago di Costanza|9.4,47.6 9,47.7|CH DE AT|bodensee
Lago di Neuchâtel|6.9,46.9|CH|neuchatel
Lago di Bienne|7.17,47.08|CH|biel
Lago di Morat|7.09,46.93|CH|murten
Lago dei Quattro Cantoni|8.5,47|CH|lago di lucerna,lucerna
Lago di Zurigo|8.7,47.25|CH
Lago di Zugo|8.48,47.13|CH
Lago di Walen|9.2,47.12|CH|walensee
Lago di Thun|7.7,46.7|CH
Lago di Brienz|7.97,46.73|CH
Lago Maggiore|8.65,45.95|IT CH|verbano
Lago di Lugano|9,46|CH IT|ceresio
Lago di Como|9.27,46|IT|lario
Lago d'Iseo|10.07,45.72|IT|iseo,sebino
Lago di Garda|10.7,45.6|IT|benaco||Il più grande lago d'Italia
Lago Trasimeno|12.1,43.13|IT
Lago di Bolsena|11.93,42.59|IT
Lago di Bracciano|12.23,42.12|IT
Lago di Lesina|15.45,41.88|IT|||È una laguna costiera
Lago di Varano|15.74,41.88|IT|||È una laguna costiera
Lago del Bourget|5.87,45.73|FR|bourget
Lago di Annecy|6.17,45.86|FR
Lago Chiemsee|12.45,47.88|DE
Lago di Starnberg|11.3,47.9|DE
Lago Attersee|13.55,47.88|AT
Lago Traunsee|13.8,47.87|AT
Lago Wörthersee|14.15,46.63|AT|worthersee
Lago di Scutari|19.3,42.2|AL ME|shkoder,skadar||Il più grande dei Balcani
Lago di Ocrida|20.7,41.03|AL MK|ohrid
Lago Prespa|21,40.9|AL MK GR
Lago Trichonida|21.55,38.55|GR
Lago Van|43,38.6|TR
Lago Tuz|33.4,38.8|TR|lago salato
Lago Beyşehir|31.5,37.8|TR|beysehir
Lago Eğirdir|30.85,38.05|TR|egirdir
Lago Sevan|45.3,40.3|AM
Mar Morto|35.5,31.5 35.45,31.2|IL PS JO|dead sea||Si chiama mare ma è un lago salato, nel punto più basso delle terre emerse
Lago di Tiberiade|35.6,32.8|IL|mare di galilea,kinneret
Lago Tharthar|43.3,34|IQ
Lago di Urmia|45.4,37.7|IR|urmia||Salato, si è ridotto moltissimo
Lago d'Aral|60.7,46.4 58.6,45.2|KZ UZ|aral,mare d'aral,mar d'aral||Era il quarto lago del mondo: dal 1960 si è quasi prosciugato
Lago Balqaš|75.6,46.3|KZ|balkhash,balqas||Metà è di acqua dolce e metà salata
Lago Zajsan|83.8,48.4|KZ|zaysan
Lago Alaköl|81.7,46.1|KZ|alakol
Lago Tengiz|69,50.4|KZ
Lago Ysyk-Köl|77.3,42.4|KG|issyk kul,ysyk kol
Lago Sarygamyš|57.4,41.9|TM UZ|sarygamysh
Lago Bajkal|107.7,53.4|RU|baikal||Il più profondo del mondo, circa 1640 metri
Lago Tajmyr|102.1,74.6|RU|taymyr
Lago Čany|77.4,54.8|RU|chany
Lago Artificiale di Bratsk|102.5,55.4|RU|bratsk||Artificiale, sul fiume Angara
Lago Chanka|132.4,45|CN RU|khanka
Lago Hôvsgôl|100.5,51.1|MN|khovsgol
Lago Uvs|92.7,50.3|MN RU
Lago Hulun|117.4,49|CN
Lago Qinghai|100.2,36.9|CN|||Salato, il più grande della Cina
Lago Namtso|90.6,30.7|CN|nam co
Lago Siling|89,31.8|CN
Lago Manasarovar|81.5,30.7|CN
Lago Pangong|78.8,33.7|CN IN
Lago Poyang|116.3,29.2|CN
Lago Dongting|112.9,29.2 112.4,28.95|CN
Lago Tai|120.2,31.2|CN
Lago Hongze|118.5,33.2|CN
Lago Biwa|136.1,35.3|JP
Tonlé Sap|104.1,12.9|KH|tonle sap
Laguna de Bay|121.25,14.35|PH|laguna di bay
Lago Toba|98.8,2.6|ID|||Riempie il cratere di un antico supervulcano
Lago Vittoria|32.9,-1.1|TZ UG KE|victoria||Il più grande lago dell'Africa
Lago Tanganica|29.9,-6.2|TZ CD BI ZM|tanganyika||Il secondo più profondo del mondo
Lago Malawi|34.5,-12|MW MZ TZ|lago niassa,nyasa
Lago Turkana|36.2,3.6|KE ET
Lago Alberto|30.9,1.6|UG CD|albert
Lago Edoardo|29.6,-0.4|UG CD|edward
Lago Kivu|29.1,-2|CD RW
Lago Kyoga|33,1.5|UG
Lago Mweru|28.7,-9|CD ZM
Lago Bangweulu|29.8,-11.2|ZM
Lago Rukwa|32.1,-7.8|TZ
Lago Eyasi|35.1,-3.6|TZ
Lago Manyara|35.8,-3.6|TZ
Lago Natron|36,-2.4|TZ KE
Lago Abaya|37.9,6.3|ET|margherita
Lago Tana|37.3,12|ET|||Da qui nasce il Nilo Azzurro
Lago Assal|42.4,11.65|DJ|||Il punto più basso dell'Africa
Lago Ciad|14.5,13.1|TD CM NE NG|chad||Si è ridotto moltissimo dagli anni Sessanta
Lago Mai-Ndombe|18.3,-2|CD|mai ndombe
Lago Volta|-0.2,7.5|GH|||Artificiale, tra i più grandi del mondo per superficie
Lago di Kossou|-5.6,7.4|CI|kossou||Artificiale
Lago di Kainji|4.6,10.3|NG|kainji||Artificiale, sul fiume Niger
Lago Kariba|28,-17|ZM ZW|||Artificiale, sullo Zambesi
Lago di Cahora Bassa|31.9,-15.6|MZ|cabora bassa||Artificiale, sullo Zambesi
Lago Nasser|32.3,22.9|EG SD|nubia||Artificiale: è formato dalla diga di Assuan, sul Nilo
Lago Eyre|137.3,-28.5 137.4,-29.3|AU|kati thanda||Salato e quasi sempre asciutto
Lago Torrens|137.8,-31|AU|||Salato e quasi sempre asciutto
Lago Gairdner|136,-31.6|AU|||Salato e quasi sempre asciutto
Lago Mackay|128.8,-22.4|AU|||Salato e quasi sempre asciutto
Lago Argyle|128.8,-16.4|AU|||Artificiale
Lago Murray|141.5,-7|PG
Lago Taupo|175.9,-38.8|NZ|||Riempie il cratere di un vulcano
Lago Te Anau|167.8,-45.2|NZ
Lago Wakatipu|168.6,-45.1|NZ
""".strip().split("\n")]
L10 = []
for fn in ("ne_10m_lakes", "ne_10m_lakes_europe", "ne_10m_lakes_north_america"):
    for f in leggi(fn):
        if f["geometry"]: L10.append((f["properties"].get("name"), shape(f["geometry"]).buffer(0)))
g_grande = lambda i: L10[i][1].area > .15  # i laghi lunghi e stretti hanno il centro sulla riva
mare = {f["properties"]["name"]: shape(f["geometry"]).buffer(0) for f in leggi("ne_10m_geography_marine_polys") if f["properties"]["name"]}
for r in LAGHI:
    r += [""] * (6 - len(r)); n, pts, p, al, nota = r[0], r[1], r[2].split(), [a for a in r[3].split(",") if a], r[5] or r[4]
    if pts.startswith("M:"): g = mare[pts[2:]]; en = pts[2:]
    else:
        gs = []; en = None
        for q in pts.split():
            q = Point(*map(float, q.split(","))); d, i = min((g.distance(q), i) for i, (_, g) in enumerate(L10))
            if d > (.3 if g_grande(i) else .13): sys.exit(f"{n}: nessun lago a {q} ({d:.2f})")
            if en is None: en = L10[i][0]
            if not any(g is L10[i][1] for g in gs): gs.append(L10[i][1])
        g = unary_union([x.buffer(.004) for x in gs]) if len(gs) > 1 else gs[0]
    kmq = g.area * 12364 * math.cos(math.radians(g.centroid.y))
    g = fw(g); tol = min(.09, math.sqrt(g.area) / 34); g = g.simplify(tol).buffer(0)
    g = MultiPolygon([Polygon(q.exterior, [h for h in q.interiors if Polygon(h).area > g.area * .012]) for q in polys(g) if q.area > g.area * .004])
    k = "l-" + slug(n.replace("Lago Artificiale di ", "")); base = re.sub(r"^(Grande |Gran )?(Lago|Lough|Loch) (d'|di |del |dei |delle )?", "", n)
    n = n.replace("Lago Artificiale di", "Lago di")
    W[k] = {"k": k, "n": n, **({"en": en.title() if en.isupper() else en} if en and n != "Lago di Como" and n != "Lago Maggiore" else {"en": n}), "t": "Laguna" if n.startswith("Laguna M") or n.startswith("Lagoa") else "Lago", "lg": 1, **voce(g, 2 if g.area > 6 else 3, 3), "p": p,
            "al": sorted({*al, base.lower(), "lago " + base.lower()}), **({"nt": nota} if nota else {})}
    print(k, int(kmq), "km²", len(W[k]["d"]))

# ---------- fiumi rifatti interi ----------
src = open("prepara-acqua.py").read(); ns = {}
exec(src[src.index("EU = (-12"):src.index("def lines_of")], ns)
per = {}
for f in leggi("ne_10m_rivers_lake_centerlines"):
    if f["geometry"] and f["geometry"]["coordinates"]:
        g = shape(f["geometry"]); per.setdefault(f["properties"]["name"], []).extend(g.geoms if g.geom_type == "MultiLineString" else [g])
near = lambda l, q: l.project(Point(q))
from shapely.ops import substring
mur = max(per["Mur"], key=lambda l: l.length)
DRAVA = [substring(mur, near(mur, (16.9, 46.3)), mur.length)]
TISZA = [l for l in per[None] if 20 <= l.bounds[0] and l.bounds[2] <= 25 and 46.2 <= l.bounds[1] and l.bounds[3] <= 48.5 and l.length > .1]
NEMAN = [LineString([(27.05, 53.27), (26.73, 53.47), (26.35, 53.45), (26.05, 53.75), (25.75, 53.88), (25.35, 53.66), (24.95, 53.57), (24.54, 53.42), (24.1, 53.47), (23.83, 53.68), (23.72, 53.9), (23.97, 54.01), (24.1, 54.22), (24.05, 54.4), (24.0, 54.6), (24.15, 54.68), (23.95, 54.83), (23.84, 54.9)])]
SLOR = [LineString([(-76.45, 44.22), (-76.1, 44.35), (-75.8, 44.5)]), LineString([(-74.7, 45), (-74.3, 45.17), (-73.95, 45.35), (-73.55, 45.45), (-73.45, 45.7), (-73.1, 46.05), (-72.75, 46.2), (-72.5, 46.35), (-72.0, 46.6), (-71.5, 46.7), (-71.2, 46.82), (-70.8, 47.0), (-70.3, 47.4), (-69.8, 47.85), (-69.2, 48.25), (-68.5, 48.65), (-67.6, 49.05)])]
ADD = {"Drava": DRAVA, "Tibisco": TISZA, "Neman": NEMAN, "San Lorenzo": SLOR}
def km(a, b):
    r = math.radians; h = math.sin(r(b[1] - a[1]) / 2) ** 2 + math.cos(r(a[1])) * math.cos(r(b[1])) * math.sin(r(b[0] - a[0]) / 2) ** 2; return 12742 * math.asin(math.sqrt(h))
for n, srcs, bb, al in ns["R"]:
    k = "f-" + slug(n)
    if k not in W: print("senza dati:", n); continue
    o = W[k]; bx = box(*bb); parts = [l for s in srcs for l in per.get(s, []) if l.intersects(bx)] + ADD.get(n, [])
    ls = [list(l.coords) for l in parts]
    m = linemerge([LineString([c[:2] for c in l]) for l in ls]) if len(ls) > 1 else LineString([c[:2] for c in ls[0]]); m = list(m.geoms) if hasattr(m, "geoms") else [m]
    lung = sum(km(a, b) for l in m for a, b in zip(l.coords, l.coords[1:]))
    # piccoli buchi (una diga, un lago senza linea): un tratto diritto tra le due estremità vicine
    while len(m) > 1:
        best = None
        for i in range(len(m)):
            for j in range(i):
                for a in (m[i].coords[0], m[i].coords[-1]):
                    for b in (m[j].coords[0], m[j].coords[-1]):
                        d = km(a, b)
                        if 0 < d < 60 and (not best or d < best[0]) and all(x.distance(Point(q)) > 1e-6 for q, me in ((a, i), (b, j)) for z, x in enumerate(m) if z != me): best = (d, i, j, a, b)
        if not best: break
        _, i, j, a, b = best; u = linemerge([m[i], LineString([a, b]), m[j]]); m = [x for z, x in enumerate(m) if z not in (i, j)] + (list(u.geoms) if hasattr(u, "geoms") else [u])
    main = max(m, key=lambda l: l.length); mid = main.interpolate(.5, normalized=True)
    g = [fw(l).simplify(.11) for l in m if l.length > .03]; xs = [c for l in g for c in l.coords]; b = [min(x for x, _ in xs), min(y for _, y in xs), max(x for x, _ in xs), max(y for _, y in xs)]; xy = proj(mid.x, mid.y)
    o.update({"d": "".join("M" + "L".join(num(x, 2) + "," + num(y, 2) for x, y in l.coords) for l in g), "x": round(xy[0], 2), "y": round(xy[1], 2), "b": [round(v, 2) for v in b], "a": round((b[2] - b[0]) * (b[3] - b[1]), 2), "ll": [round(mid.x, 3), round(mid.y, 3)], "km": round(lung)})
    if al: o["al"] = al
    print(n, round(lung), "km", len(g), "pezzi")

# ---------- i fiumi si interrompono dove c'è un lago, così il lago si può toccare ----------
def leggiD(d):
    g = Polygon()
    for q in d.split("M")[1:]:
        q = [tuple(map(float, a.split(","))) for a in q.rstrip("Z").split("L")]
        if len(q) > 2: g = g.symmetric_difference(Polygon(q).buffer(0))
    return g
laghi = unary_union([Polygon(q.exterior) for x in W.values() if x.get("lg") for q in polys(leggiD(x["d"]).buffer(.12))])
for x in W.values():
    if not x.get("ln") or x["t"] != "Fiume": continue
    l = unary_union([LineString([tuple(map(float, a.split(","))) for a in q.split("L")]) for q in x["d"].split("M")[1:] if "L" in q])
    if not l.intersects(laghi): continue
    r = l.difference(laghi); r = linemerge(r) if hasattr(r, "geoms") else r
    r = [q for q in (r.geoms if hasattr(r, "geoms") else [r]) if q.length > .5 or q.distance(laghi) > .01]  # via i moncherini tra un ramo e l'altro del lago
    if not r: print("resta intero", x["n"]); continue
    m = max(r, key=lambda q: q.length); c = min(r, key=lambda q: q.distance(Point(x["x"], x["y"])))
    if c.distance(Point(x["x"], x["y"])) > .1: c = m.interpolate(.5, normalized=True); x.update(x=round(c.x, 2), y=round(c.y, 2), ll=inv(c.x, c.y))
    x["d"] = "".join("M" + "L".join(num(a, 2) + "," + num(b, 2) for a, b in q.coords) for q in r); print("tagliato", x["n"], round(l.length, 1), "->", round(sum(q.length for q in r), 1), len(r), "pezzi")

# ---------- mare di Scotia: in Natural Earth è solo un segnaposto ----------
sc = [(-65, -55.1), (-61, -54), (-54, -53.6), (-48, -53.4), (-42, -53.6), (-38.2, -54.1), (-36, -54.95), (-31, -55.3), (-27.6, -56.2), (-26.3, -57.7), (-26.6, -59.3), (-30, -60.3), (-37, -60.6), (-45.5, -60.6), (-50, -60.8), (-55, -61.1), (-60, -62.3), (-64, -62.6)]
pts = [((a[0] + (b[0] - a[0]) * t / 6), (a[1] + (b[1] - a[1]) * t / 6)) for a, b in zip(sc, sc[1:] + sc[:1]) for t in range(6)]
W["m-mare-di-scotia"].update(voce(fw(Polygon(pts)), 1, 1))

# ---------- correzioni: "+" aggiunge, "-" toglie, "=" sostituisce ----------
FIX = """m-baia-di-baffin +GL|m-stretto-di-davis +GL|m-mare-del-labrador +GL|m-stretto-di-danimarca +GL|m-mare-di-groenlandia +GL|m-mar-glaciale-artico +GL
m-canale-del-mozambico -TZ -ZA|m-golfo-del-siam -MM|m-golfo-dell-alaska =US|m-golfo-di-aden -ER|m-golfo-di-guinea +BJ +TG|m-mar-cinese-meridionale -TH +SG
m-mar-egeo -BG|m-mar-ligure +MC|m-mar-mediterraneo +SI +HR +BA +ME +AL|m-mar-dei-coralli +NC|m-mar-dei-sargassi +BM|m-mar-del-giappone -CN|m-mare-adriatico -GR
m-mare-caraibico +GT +PR|m-mare-d-irlanda +IM|m-mare-di-creta -TR|m-mare-di-norvegia +FO|m-mare-delle-filippine +GU +MP|m-stretto-di-torres -ID|m-stretto-di-malacca +SG
m-oceano-pacifico -AR +AU +PH +TW|m-oceano-indiano -NZ +IN +MV +KM +BD +MM +PK +IR +OM +YE +TH|m-oceano-atlantico +GL +GQ +CM +NG +BJ +TG +GH +AG +BB +DM +LC +VC +GD +TT +KN
m-mare-di-scotia +GS|f-congo +AO|f-danubio +MD|f-drava =IT,AT,SI,HR,HU|f-enisej +MN|f-giordano +SY|f-irrawaddy =MM|f-neman =BY,LT,RU|f-reno +LI|f-tibisco =UA,RO,SK,HU,RS|f-tigri +SY|f-zambesi +BW"""
mp = {c["k"] for c in json.load(open("mappa.json"))["c"]}
for r in re.split(r"[|\n]", FIX):
    k, *op = r.split(); p = set(W[k]["p"])
    for o in op:
        v = set(o[1:].split(",")); p = v if o[0] == "=" else p | v if o[0] == "+" else p - v
    W[k]["p"] = sorted(p)
for x in W.values():
    m = [q for q in x["p"] if q not in mp]
    if m: sys.exit(f"{x['k']}: chiavi sconosciute {m}")
W["m-golfo-di-guinea"]["sub"] = ["m-golfo-del-benin"]; W["m-mar-cinese-meridionale"]["sub"] = ["m-golfo-del-tonchino"]; W["m-oceano-atlantico"]["sub"] = ["m-mar-dei-sargassi"]
W["m-oceano-antartico"]["sub"] = ["m-mare-di-ross", "m-mare-di-weddell", "m-mare-di-amundsen", "m-mare-di-bellingshausen"]
W["m-grande-baia-australiana"]["t"] = "Baia"; W["m-rio-de-la-plata"]["t"] = "Estuario"; W["m-mar-caspio"]["nt"] = "Si chiama mare ma non tocca nessun oceano: è il lago più grande del mondo"
ordine = {"Oceano": 0, "Mare": 1, "Golfo": 2, "Baia": 2, "Estuario": 2, "Canale": 3, "Stretto": 3, "Fiume": 4, "Lago": 5, "Laguna": 5}
out = sorted(W.values(), key=lambda x: (ordine[x["t"]], -x["a"])); json.dump(out, open("acqua.json", "w"), ensure_ascii=False, separators=(",", ":")); print(len(out), "voci")

# ---------- mappa: Crimea e Sahara Occidentale ----------
J = json.load(open("mappa.json")); C = {c["k"]: c for c in J["c"]}
def leggiP(k):
    g = Polygon()
    for s in C[k]["d"].split("M")[1:]:
        q = [tuple(map(float, a.split(","))) for a in s.rstrip("Z").split("L")]
        if len(q) > 2: g = g.symmetric_difference(Polygon(q).buffer(0))
    return g
def salva(k, g): v = voce(g, 1, 1); C[k].update({a: v[a] for a in ("d", "b", "a", "x", "y")}); C[k].get("ll") and C[k].update(ll=v["ll"])
ru, ua, ma, eh = map(leggiP, ("RU", "UA", "MA", "EH")); q = Point(proj(34.2, 45.2))
cr = [p for p in polys(ru) if p.contains(q)]
if cr and cr[0].area < 40:
    u = ua.union(cr[0].buffer(.03)).buffer(0); salva("UA", u)
    r = MultiPolygon([p for p in polys(ru) if p is not cr[0] and not p.contains(q)]); C["RU"]["d"] = path(r, 1); print("Crimea spostata", round(cr[0].area, 2))
lim = proj(-13, 27.667)[1]; sud = ma.intersection(box(0, lim, 1000, 520))
if sud.area > 5:
    salva("EH", eh.union(sud).buffer(.03).buffer(-.03)); salva("MA", ma.difference(box(0, lim, 1000, 520))); print("Sahara Occidentale", round(sud.area, 1), C["MA"]["a"], C["EH"]["a"])
C["NR"]["n"] = "Naoero (Nauru)"  # nome ufficiale dal 2026
json.dump(J, open("mappa.json", "w"), ensure_ascii=False, separators=(",", ":"))
