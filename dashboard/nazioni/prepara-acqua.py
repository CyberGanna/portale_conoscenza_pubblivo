# Prepara i dati della sezione Acqua: oceani, mari, golfi, stretti, fiumi principali e canali,
# (poi crea-laghi.py aggiunge i laghi, rifà i fiumi interi e corregge)
# con l'elenco delle nazioni che toccano / attraversano. Esce acqua-src.geojson (poi crea-acqua.mjs lo proietta).
import json, re, unicodedata, sys
from shapely.geometry import shape, box
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from shapely.geometry import MultiPolygon, Polygon
from shapely.prepared import prep

mar = json.load(open("mar10.geojson"))
riv = json.load(open("ne_10m_rivers_lake_centerlines.geojson"))
ne = json.load(open("ne50.geojson"))
mappa = json.load(open(sys.argv[1]))
QUIZ = {c["k"] for c in mappa["c"] if c.get("q")}

def slug(s):
    s = unicodedata.normalize("NFD", s); s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z]+", "-", s.lower()))

# ---------- nazioni (stesse chiavi di mappa.json) ----------
geo = {}
for f in ne["features"]:
    p = f["properties"]; a = p["ADM0_A3"]
    if a == "SOL": p["ISO_A2_EH"] = "SO"
    if a == "CYN": p["ISO_A2_EH"] = "CY"
    if a == "KAS": p["ISO_A2_EH"] = "IN"
    k = p["ISO_A2_EH"]
    if a == "ATA" or k == "-99" or k not in QUIZ: continue
    geo.setdefault(k, []).append(shape(f["geometry"]).buffer(0))
CT = {k: unary_union(v) for k, v in geo.items()}
CTB = {k: g.buffer(0.3 if g.area > 1 else 0.06) for k, g in CT.items()}       # le coste dei mari 1:10m e quelle dei paesi 1:50m non coincidono
CTP = {k: prep(g) for k, g in CTB.items()}
CTP0 = {k: prep(g) for k, g in CT.items()}

# ---------- mari ----------
TYPE = {"ocean": "Oceano", "sea": "Mare", "gulf": "Golfo", "bay": "Baia", "channel": "Canale", "strait": "Stretto", "fjord": "Stretto"}
SKIP = {"Inner Seas", "Inner Sea", "The North Western Passages", "Bristol Channel", "Cook Inlet", "Bristol Bay", "Melville Bay", "Bay of Plenty",
        "Golfo San Jorge", "Shelikhova Gulf", "Gulf of Kutch", "Gulf of Mannar", "Makassar Strait", "Strait of Singapore", "Luzon Strait", "Korea Strait",
        "Chesapeake Bay", "Bay of Fundy", "Gulf of Maine", "Amundsen Gulf"}
EXTRA = {"Sea of Azov", "Yucatan Channel", "East Siberian Sea", "Bass Strait", "Torres Strait", "Gulf of Riga", "Gulf of Sidra", "Ligurian Sea",
         "Sea of Crete", "Bosporus", "Skagerrak", "Kattegat", "Foxe Basin", "Gulf of Boothia", "Estrecho de Magellanes", "Gulf of Suez", "Gulf of Ob",
         "Sea of Marmara", "Denmark Strait", "Gulf of Gabès", "Gulf of Papua", "Dardanelles", "Bab el Mandeb", "Alboran Sea", "Bight of Benin",
         "Frobisher Bay", "La Pérouse Strait", "Hangzhou Bay", "Gulf of Martaban", "Golfo de Guayaquil", "Golfo de Tehuantepec", "Joseph Bonaparte Gulf"}
FIX = {"La Manica": "Canale della Manica", "Oceano antartico": "Oceano Antartico", "Mare di Alborán": "Mare di Alborán", "Baia di James": "Baia di James",
       "Golfo del Benin": "Golfo del Benin", "Golfo di Botnia": "Golfo di Botnia", "Skagerrak": "Skagerrak", "Bacino di Foxe": "Bacino di Foxe",
       "Kara-Bogaz-Gol": None, "Stretti della Florida": "Stretto della Florida", "Golfo di Šelichov": None, "Mare dei Ciukci": "Mare dei Ciukci",
       "Baia di frobisher": "Baia di Frobisher", "Golfo di Penas": None}
PARENT = {"Mar Mediterraneo": ["Mar Tirreno", "Mar Ionio", "Mare Adriatico", "Mar Egeo", "Mare delle Baleari", "Mar Ligure", "Mare di Creta",
                               "Mare di Alborán", "Golfo del Leone", "Golfo della Sirte", "Golfo di Gabès"],
          "Mar Baltico": ["Golfo di Botnia", "Golfo di Finlandia", "Golfo di Riga"],
          "Baia di Hudson": ["Baia di James"],
          "Mar Arabico": [], "Mar Nero": []}
groups = {}
for f in mar["features"]:
    p = f["properties"]; cl = p["featurecla"]; nm = p["name"]
    if cl not in TYPE or nm in SKIP or not p.get("name_it"): continue
    if cl not in ("ocean",) and (p["scalerank"] or 9) > 4 and nm not in EXTRA: continue
    n = p["name_it"]; n = n[0].upper() + n[1:]
    if n in FIX:
        if FIX[n] is None: continue
        n = FIX[n]
    t = TYPE[cl]
    if n.startswith("Bacino") or n.startswith("Baia"): t = "Baia"
    if n.startswith("Golfo"): t = "Golfo"
    if n.startswith("Stretto") or n in ("Bosforo", "Dardanelli", "Bab el-Mandeb", "Skagerrak", "Kattegat"): t = "Stretto"
    if n.startswith("Mar") or n.startswith("Mare"): t = "Mare"
    if cl == "ocean": t = "Oceano"
    if n.startswith("Canale"): t = "Canale"
    en = re.sub(r"^(North|South) (?=(Atlantic|Pacific))", "", nm.title() if nm.isupper() else nm)
    g = groups.setdefault(n, {"n": n, "en": en, "t": t, "geo": []})
    g["geo"].append(shape(f["geometry"]).buffer(0))

out = []
for n, g in groups.items():
    gm = unary_union(g["geo"])
    # d3-geo vuole l'anello esterno in senso orario: altrimenti il poligono diventa "tutto il mondo tranne lui"
    gm = MultiPolygon([orient(q, -1.0) for q in (gm.geoms if gm.geom_type == "MultiPolygon" else [gm]) if q.geom_type == "Polygon" and q.area > 0.0002])
    p = sorted(k for k, pg in CTP.items() if pg.intersects(gm))
    out.append({"type": "Feature", "id": "m-" + slug(n), "properties": {"n": n, "en": g["en"], "t": g["t"], "p": p}, "geometry": gm.__geo_interface__})
names = {f["properties"]["n"]: f["id"] for f in out}
for par, ch in PARENT.items():
    for f in out:
        if f["properties"]["n"] == par: f["properties"]["sub"] = [names[c] for c in ch if c in names]
# negli oceani metto solo i paesi che ci si affacciano davvero (non quelli che toccano solo un mare interno)
print("mari", len(out), file=sys.stderr)

# ---------- fiumi ----------
EU = (-12, 34, 66, 72); AF = (-20, -36, 55, 38); NA = (-170, 5, -50, 75); SA = (-85, -56, -30, 13); AS = (25, -12, 180, 80); OC = (110, -48, 180, 0)
R = [  # nome, nomi nei dati, area, altri nomi accettati
 ("Danubio", ["Danube", "Donau", "Borcea", "Bratul Chillia", "Bratul Sfintu Gheorghe", "Bratul Sulina"], EU, ["danube", "donau"]),
 ("Reno", ["Rhein", "Rhine", "Rhin", "Nederrijn", "Lek", "Waal"], EU, ["rhein", "rhine"]),
 ("Volga", ["Volga"], EU, []), ("Dnepr", ["Dnipro", "Dnepre"], EU, ["dnipro", "dnieper", "nipro"]),
 ("Don", ["Don"], (30, 44, 46, 56), []), ("Elba", ["Elbe"], EU, ["elbe"]), ("Oder", ["Oder"], EU, ["odra"]),
 ("Vistola", ["Vistula"], EU, ["wisla", "vistula"]), ("Senna", ["Seine"], EU, ["seine"]), ("Loira", ["Loire"], EU, ["loire"]),
 ("Rodano", ["Rhône"], EU, ["rhone"]), ("Garonna", ["Garonne"], EU, ["garonne"]), ("Po", ["Po"], EU, []),
 ("Tevere", ["Tevere"], EU, []), ("Adige", ["Adige"], EU, []), ("Tago", ["Tajo", "Tejo"], EU, ["tajo", "tejo"]),
 ("Ebro", ["Ebro"], EU, []), ("Duero", ["Duero"], EU, ["douro"]), ("Guadalquivir", ["Guadalquivir"], EU, []),
 ("Tamigi", ["Thames"], EU, ["thames"]), ("Ural", ["Ural"], (45, 44, 65, 58), []), ("Dnestr", ["Dniester"], EU, ["dniester", "nistru"]),
 ("Tibisco", ["Tisa"], EU, ["tisza", "tisa"]), ("Sava", ["Sava"], EU, []), ("Drava", ["Drau"], (9, 44, 20, 48), ["drau"]),
 ("Daugava", ["Daugava"], EU, ["dvina occidentale"]), ("Dvina Settentrionale", ["Severnaya Dvina", "Sukhona"], EU, ["dvina"]),
 ("Pečora", ["Pechora"], EU, ["pecora", "pechora"]), ("Kama", ["Kama"], EU, []), ("Neva", ["Neva"], EU, []),
 ("Neman", ["Neman"], EU, ["nemunas", "niemen"]), ("Shannon", ["Shannon"], EU, []), ("Mosa", ["Maas", "Meuse"], EU, ["meuse", "maas"]),
 ("Weser", ["Weser"], EU, []), ("Meno", ["Main"], EU, ["main"]),
 ("Fiume Azzurro", ["Yangtze", "Chang Jiang", "Jinsha", "Tongtian", "Tuotuo"], AS, ["yangtze", "chang jiang", "azzurro", "yangtze kiang"]),
 ("Fiume Giallo", ["Huang"], AS, ["huang he", "huang", "giallo"]), ("Mekong", ["Mekong", "Lancang", "Za"], AS, []),
 ("Gange", ["Ganges"], AS, ["ganga", "ganges"]), ("Indo", ["Indus", "Shiquan"], AS, ["indus"]),
 ("Brahmaputra", ["Brahmaputra", "Yarlung", "Dihang", "Maquan"], AS, []), ("Eufrate", ["Euphrates", "Firat", "Al Furat"], AS, ["euphrates"]),
 ("Tigri", ["Tigris", "Dicle"], AS, ["tigris"]), ("Ob", ["Ob"], AS, []), ("Irtyš", ["Irtysh", "Ertis", "Ertix"], AS, ["irtysh", "irtys", "irtish"]),
 ("Enisej", ["Yenisey", "Verkhniy Yenisey", "Malyy Yenisey"], AS, ["yenisei", "jenisej", "yenisey"]), ("Lena", ["Lena"], AS, []),
 ("Amur", ["Amur", "Heilong Jiang"], AS, []), ("Irrawaddy", ["Ayeyarwady", "Irrawaddy Delta", "Nmai"], AS, ["ayeyarwady", "irawadi"]),
 ("Salween", ["Salween", "Nu"], AS, ["saluen"]), ("Kolyma", ["Kolyma"], AS, []), ("Angara", ["Angara"], AS, []),
 ("Amu Darya", ["Amu  Darya", "Panj"], AS, ["amudarya", "amu daria"]), ("Syr Darya", ["Syr  Darya", "Naryn"], AS, ["syrdarya", "syr daria"]),
 ("Fiume delle Perle", ["Xi", "Xun", "Hongshui"], (100, 20, 116, 27), ["xi", "xi jiang", "perle"]), ("Giordano", ["Jordan"], AS, ["jordan"]),
 ("Selenga", ["Selenga", "Ideriyn"], AS, []), ("Godavari", ["Godävari"], AS, []), ("Krishna", ["Krishna"], AS, []),
 ("Chao Phraya", ["Chao Phraya"], AS, []), ("Fiume Rosso", ["Hong"], (100, 18, 110, 25), ["hong", "song hong"]), ("Narmada", ["Narmada"], AS, []),
 ("Aldan", ["Aldan"], AS, []), ("Songhua", ["Songhua"], AS, []), ("Indigirka", ["Indigirka"], AS, []),
 ("Nilo", ["Nile", "El Bahr el Abyad", "Bahr el Jebel", "Albert Nile", "Victoria Nile", "Rosetta Branch", "Damietta Branch"], AF, ["nile", "nilo bianco"]),
 ("Nilo Azzurro", ["El Bahr el Azraq", "Abay"], AF, ["abbai"]), ("Congo", ["Congo", "Lualaba"], AF, ["zaire"]), ("Niger", ["Niger"], AF, []),
 ("Zambesi", ["Zambezi"], AF, ["zambezi"]), ("Orange", ["Orange"], AF, ["orange"]), ("Limpopo", ["Limpopo"], AF, []),
 ("Senegal", ["Sénégal", "Bafing"], AF, []), ("Volta", ["Volta", "Mouhoun"], AF, []), ("Okavango", ["Okavango", "Cubango"], AF, []),
 ("Ubangi", ["Ubangi", "Uele"], AF, []), ("Benue", ["Benue", "Bénoué"], AF, []), ("Kasai", ["Kasai"], AF, []), ("Gambia", ["Gambia"], AF, []),
 ("Giuba", ["Jubba"], AF, ["jubba", "juba"]), ("Rufiji", ["Rufiji"], AF, []), ("Ruvuma", ["Ruvuma"], AF, ["rovuma"]), ("Cuanza", ["Cuanza"], AF, ["kwanza"]),
 ("Mississippi", ["Mississippi"], NA, []), ("Missouri", ["Missouri"], NA, []), ("Ohio", ["Ohio"], NA, []),
 ("San Lorenzo", ["St. Lawrence"], NA, ["saint lawrence", "st lawrence", "saint laurent"]), ("Mackenzie", ["Mackenzie"], (-140, 55, -100, 72), []),
 ("Yukon", ["Yukon"], NA, []), ("Columbia", ["Columbia"], NA, []), ("Colorado", ["Colorado"], (-120, 28, -100, 45), []),
 ("Rio Grande", ["Rio Grande"], NA, ["rio bravo"]), ("Nelson", ["Nelson"], NA, []),
 ("Saskatchewan", ["Saskatchewan", "North Saskatchewan", "South Saskatchewan"], NA, []), ("Fraser", ["Fraser"], (-130, 48, -115, 56), []),
 ("Hudson", ["Hudson"], (-80, 40, -70, 45), []), ("Arkansas", ["Arkansas"], NA, []), ("Tennessee", ["Tennessee"], NA, []),
 ("Churchill", ["Churchill"], (-110, 52, -93, 60), []), ("Snake", ["Snake"], NA, []),
 ("Rio delle Amazzoni", ["Amazonas"], SA, ["amazzoni", "rio delle amazzoni", "amazon", "amazonas", "rio amazonas"]),
 ("Ucayali", ["Ucayali"], SA, []), ("Paraná", ["Paraná"], (-65, -35, -45, -15), ["parana"]), ("Orinoco", ["Orinoco"], SA, []),
 ("Madeira", ["Madeira", "Mamoré"], SA, []), ("São Francisco", ["São  Francisco"], SA, ["sao francisco", "san francisco"]),
 ("Tocantins", ["Tocantins"], SA, []), ("Araguaia", ["Araguaia"], SA, []), ("Uruguay", ["Uruguay"], SA, ["uruguai"]),
 ("Magdalena", ["Magdalena"], SA, []), ("Xingu", ["Xingu"], SA, []), ("Tapajós", ["Tapajós"], SA, ["tapajos"]),
 ("Japurá", ["Japurá", "Caquetá"], SA, ["japura", "caqueta"]), ("Purús", ["Purús"], SA, ["purus"]),
 ("Rio Negro", ["Negro"], (-70, -5, -58, 3), ["negro"]), ("Pilcomayo", ["Pilcomayo"], SA, []), ("Biobío", ["Bío-Bío"], SA, ["bio bio", "biobio"]),
 ("Murray", ["Murray"], OC, []), ("Darling", ["Darling", "Barwon"], OC, []), ("Waikato", ["Waikato"], OC, []),
]
CANALI = [("Canale di Suez", ["Suez Canal"], AF, ["suez"]), ("Canale di Panama", ["Panama Canal"], NA, ["panama"])]

def lines_of(g):
    return [g] if g.geom_type == "LineString" else list(g.geoms)
byname = {}
for f in riv["features"]:
    p = f["properties"]
    if not f["geometry"] or not f["geometry"]["coordinates"] or (p.get("featurecla") or "").startswith("Lake"): continue
    byname.setdefault(p["name"], []).append(shape(f["geometry"]))
for n, srcs, bb, al in R + CANALI:
    bx = box(*bb); parts = []
    for s in srcs:
        for g in byname.get(s, []):
            if g.intersects(bx): parts.extend(lines_of(g))
    if not parts: print("MANCA", n, file=sys.stderr); continue
    from shapely.geometry import MultiLineString
    ml = MultiLineString(parts); L = ml.length
    p = sorted(k for k, pg in CTP0.items() if pg.intersects(ml) and CT[k].intersection(ml).length > min(.25, L * .03))
    if not p: p = sorted(k for k, pg in CTP.items() if pg.intersects(ml))[:2]
    t = "Canale" if n.startswith("Canale") else "Fiume"
    out.append({"type": "Feature", "id": ("m-" if t == "Canale" else "f-") + slug(n), "properties": {"n": n, "en": srcs[0], "t": t, "p": p, "al": al}, "geometry": ml.__geo_interface__})
print("totale", len(out), file=sys.stderr)
json.dump({"type": "FeatureCollection", "features": out}, open("acqua-src.geojson", "w"))
for f in out: print(f["properties"]["t"], f["properties"]["n"], ",".join(f["properties"]["p"])[:120])
