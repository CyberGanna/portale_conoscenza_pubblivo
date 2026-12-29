"""Completa i mari di acqua.json: aggiunge golfi, baie, stretti ed estuari che restavano scoperti (dove il tocco non dava niente).
Usa le funzioni di crea-laghi.py e va lanciato dopo. Si può rilanciare.
Uso: python3 crea-mari.py /cartella/dati
"""
import json, sys
src = open("crea-laghi.py").read(); exec(src[:src.index("A = [x for x")])
A = json.load(open("acqua.json")); W = {x["k"]: x for x in A}
def leggiD(d):
    g = Polygon()
    for q in d.split("M")[1:]:
        q = [tuple(map(float, a.split(","))) for a in q.rstrip("Z").split("L")]
        if len(q) > 2: g = g.symmetric_difference(Polygon(q).buffer(0))
    return g.buffer(0)
NE = {}; SENZA = []
for f in leggi("ne_10m_geography_marine_polys"):
    n = f["properties"]["name"]; g = shape(f["geometry"]).buffer(0)
    if n: NE[n] = NE[n].union(g) if n in NE else g
    else: SENZA.append(g)
def pezzo(n):
    if n[0] != "@": return NE[n]
    p = Point(*map(float, n[1:].split(","))); return min(SENZA, key=lambda g: g.distance(p))
# nome | tipo | pezzi di Natural Earth separati da ";" ("@lon,lat" = pezzo senza nome) | altri nomi | mare che lo contiene | nota
MARI = [l.split("|") for l in """
Golfo di Aqaba|Golfo|Gulf of Aqaba|akaba,eilat,golfo di eilat|m-mar-rosso|È il ramo orientale in cima al Mar Rosso, famoso per la barriera corallina
Passaggio a Nord-Ovest|Stretto|The North Western Passages;Liddon Gulf;Prince ALbert Sound;Hadley Bay;Minto Inlet;Wynniatt Bay;Bathurst Inlet;Richard Collinson Inlet;Sherman Basin;Goldsmith Channel;Eclipse Sound;@-106.84,68.3;@-118.18,71.59|passaggio a nord ovest,northwest passage||La rotta tra le isole del Canada che unisce Atlantico e Pacifico
Golfo di Šelichov|Golfo|Shelikhova Gulf|shelikhov,selichov|m-mare-di-ochotsk
Stretto di Makassar|Stretto|Makassar Strait|makasar
Canale McMurdo|Canale|McMurdo Sound|mcmurdo sound
Golfo dell'Anadyr'|Golfo|Gulf of Anadyr'|anadyr|m-mare-di-bering
Golfo di Amundsen|Golfo|Amundsen Gulf;Darnley Bay;Franklin Bay|
Golfo della Jana|Golfo|Gulf of Yana|yana|m-mare-di-laptev
Stretto di Bransfield|Stretto|Bransfield Strait|
Stretto di Viscount Melville|Stretto|Viscount Melville Sound|
Mar di Flores|Mare|Flores Sea|
Mare di Lincoln|Mare|Lincoln Sea|
Stretto di Corea|Stretto|Korea Strait|tsushima
Mare di Savu|Mare|Savu Sea|
Baia di Bristol|Baia|Bristol Bay||m-mare-di-bering
Golfo del Maine|Golfo|Gulf of Maine|
Stretto di McClure|Stretto|M'Clure Strait|
Stretto di Nares|Stretto|Kane Basin;Kennedy Channel;Hall Basin;Robeson Channel|
Canale Giorgio VI|Canale|George VI Sound;Ronne Entrance|canale re giorgio vi
Baia di Melville|Baia|Melville Bay|
Mare delle Ebridi|Mare|Inner Seas|ebridi
Golfo di Tomini|Golfo|Gulf of Tomini|
Stretto di Jones|Stretto|Jones Sound|
Baia di Sulzberger|Baia|Sulzberger Bay|
Estuario del San Lorenzo|Estuario|Saint Lawrence River|san lorenzo||È uno dei più grandi estuari del mondo
Golfo di Saint Vincent|Golfo|Gulf St. Vincent|san vincenzo
Golfo di Karaginskij|Golfo|Karaginskiy Gulf|karaginsky|m-mare-di-bering
Mar di Bali|Mare|Bali Sea|
Stretto della Regina Carlotta|Stretto|Queen Charlotte Sound;Queen Charlotte Strait;Smith Sound|queen charlotte
Baia di Norton|Baia|Norton Sound|norton sound|m-mare-di-bering
Baia di Marguerite|Baia|Marguerite Bay|
Mare di Halmahera|Mare|Halmahera Sea;Gulf of Buli;Gulf of Kau|
Golfo di Cumberland|Golfo|Cumberland Sound|cumberland sound
Mar di Bohol|Mare|Bohol Sea|mare di mindanao
Stretto di Hecate|Stretto|Hecate Strait;@-132.28,53.79|
Passaggio Interno|Canale|@-133.95,57.16;@-128.76,52.99;@-130.12,55.07;Cordova Bay|inside passage||È la rotta riparata tra le isole dell'Alaska e del Canada
Golfo di Mannar|Golfo|Gulf of Mannar|
Stretto Peacock|Stretto|Peacock Sound|
Golfo di San Jorge|Golfo|Golfo San Jorge|
Golfo dell'Uda|Golfo|Uda Bay|uda|m-mare-di-ochotsk
Golfo del Biafra|Golfo|Bight of Biafra|biafra|m-golfo-di-guinea
Baia di Uchiura|Baia|Uchiura Bay|
Golfo della Chatanga|Golfo|Khatanga Gulf|khatanga|m-mare-di-laptev
Golfo di Corcovado|Golfo|Golfo Corcovado|
Mar di Sibuyan|Mare|Sibuyan Sea;Tayabas Bay;Ragay Gulf|
Golfo dell'Enisej|Golfo|Yenisey Gulf|yenisei|m-mare-di-kara
Baia di Cook|Baia|Cook Inlet|cook inlet,insenatura di cook|m-golfo-dell-alaska
Canale di Bristol|Canale|Bristol Channel|
Mare Interno di Seto|Mare|Inner Sea|seto,mare interno
Stretto di Vil'kickij|Stretto|Vil'kitskogo Strait|vilkickij,vilkitsky
Storfjorden|Fiordo|Storfjorden|
Scoresby Sund|Fiordo|Kangertittivaq|kangertittivaq,scoresby||È il sistema di fiordi più grande del mondo
Mare dei Salish|Mare|Salish Sea|salish sea,puget sound
Golfo di Khambhat|Golfo|Gulf of Khambhät|cambay|m-mar-arabico
Vestfjorden|Fiordo|Vestfjorden||m-mare-di-norvegia
Baia di Disko|Baia|Disko Bay|
Golfo di San Matías|Golfo|Golfo San Matías|san matias
Grande e Piccolo Belt|Stretto|@10.65,55.27|grande belt,piccolo belt,store baelt||Uniscono il Mar Baltico al Kattegat, passando tra le isole danesi
Øresund|Stretto|Øresund|oresund,sund||Separa la Danimarca dalla Svezia
Kara-Bogaz-Gol|Laguna|Garabogaz Bay|garabogaz,kara bogaz gol||È una laguna salatissima collegata al Mar Caspio
Baia Géographe|Baia|Geographe Bay|geographe
Baia di Kotzebue|Baia|Kotzebue Sound|kotzebue sound|m-mare-dei-ciukci
Baia di Fundy|Baia|Bay of Fundy||m-golfo-del-maine|Ha le maree più alte del mondo
Golfo di Sachalin|Golfo|Gulf of Sakhalin|sakhalin|m-mare-di-ochotsk
Mar di Visayan|Mare|Visayan Sea;@123.43,10.16|visayas
Golfo dell'Olenëk|Golfo|Gulf of Olen‘k|olenek|m-mare-di-laptev
Bahía Grande|Baia|Bahía Grande|bahia grande,baia grande
Baia di Mackenzie|Baia|Mackenzie Bay;Husky Lakes||m-mare-di-beaufort
Fiordo di Uummannaq|Fiordo|Uummannaq Fjord|
Baia dell'Abbondanza|Baia|Bay of Plenty|bay of plenty
Stretto del Principe di Galles|Stretto|Prince of Wales Strait|
Stretto di Palk|Stretto|Palk Strait|||Separa l'India dallo Sri Lanka
Baia di Prince William|Baia|Prince William Sound|prince william sound|m-golfo-dell-alaska
Baia di Chesapeake|Baia|Chesapeake Bay|||È il più grande estuario degli Stati Uniti
Baia della Čaun|Baia|Chaun Bay|chaun|m-mare-della-siberia-orientale
Mar di Samar|Mare|Samar Sea|
Stretto di Dmitrij Laptev|Stretto|Dmitriy Laptev Strait;Guba Gusinaya|laptev
Stretto di Dampier|Stretto|Selat Dampier|
Golfo di Penas|Golfo|Golfo de Penas|
Golfo di Kronockij|Golfo|Kronotskiy Gulf|kronotsky
Golfo della Kamčatka|Golfo|Gulf of Kamchatka|kamchatka
Foce del Rio delle Amazzoni|Estuario|Amazon River;Canal do Norte;Canal do Sul;Canal Perigoso;@-50.16,0.32|amazzoni,foce delle amazzoni
Baia di Marajó|Baia|Baía de Marajó|marajo
Baia della Corea Orientale|Baia|East Korea Bay|
Golfo di Masira|Golfo|Gulf of Masira||m-mar-arabico
Baia degli Squali|Baia|Shark Bay|shark bay
Baia di Meclemburgo|Baia|Mecklenburger Bucht|meclemburgo|m-mar-baltico
Golfo di Kutch|Golfo|Gulf of Kutch|kachchh|m-mar-arabico
Stretto dei Tartari|Stretto|Tatar Strait|tartaria
Laguna di Pamlico|Laguna|Pamlico Sound|pamlico sound
Laguna di Albemarle|Laguna|Albemarle Sound|albemarle sound
Baia di São Marcos|Baia|Baía de São Marcos|sao marcos
Stretto di Tsugaru|Stretto|Tsugaru Strait|||Separa Honshū da Hokkaidō: sotto passa il tunnel Seikan
Golfo di Davao|Golfo|Davao Gulf|
Stretto di Dixon|Stretto|Dixon Entrance|
Stretto di Cook|Stretto|Cook Strait|||Separa le due isole principali della Nuova Zelanda
Stretto di Fury e Hecla|Stretto|Fury and Hecla Strait|
Stretto di Belle Isle|Stretto|Strait of Belle Isle|
Golfo di Leyte|Golfo|Leyte Gulf|||Qui nel 1944 si combatté una delle più grandi battaglie navali della storia
Baia del Massachusetts|Baia|Massachusetts Bay||m-golfo-del-maine
Stretto di Singapore|Stretto|Strait of Singapore|
Fiordo di Trondheim|Fiordo|Trondheimsfjorden|trondheimsfjord
Stretto di Long Island|Stretto|Long Island Sound|long island sound
Bahía Blanca|Baia|Bahía Blanca|bahia blanca,baia blanca
Stretto di Bali|Stretto|Selat Bali|
Stretto di Surigao|Stretto|Surigao Strait;@125.87,9.79|
Baia di Antongil|Baia|Antongila Bay|
Stretto di Hainan|Stretto|Qiongzhou Strait|qiongzhou
Mare dei Wadden|Mare|Waddenzee|wadden||Con la bassa marea si può attraversare a piedi
Baia del Delaware|Baia|Delaware Bay|
Sognefjord|Fiordo|Sognefjorden|sognefjorden||Il fiordo più lungo e profondo della Norvegia
Boknafjord|Fiordo|Boknafjorden|boknafjorden
Laguna dei Curi|Laguna|Kaliningrad|curi,curonian lagoon
Laguna di Stettino|Laguna|Stettiner Haff|stettino
Golfo di Urabá|Golfo|Golfo de Urabá|uraba|m-mare-caraibico
Baia di San Francisco|Baia|San Francisco Bay|
Baia di Monterey|Baia|Monterey Bay|
Stretto di Matočkin|Stretto|Matochkin Shar Strait|matockin
Lago Pontchartrain|Laguna|Lake Pontchartrain|pontchartrain||È una laguna costiera, accanto a New Orleans
Lago Bras d'Or|Laguna|Bras d'Or Lake|bras d or
Baia di Prydz|Baia|Prydz Bay||m-oceano-antartico
Mare di Davis|Mare|Davis Sea||m-oceano-antartico
Baia di Maputo|Baia|Baia de Maputo|
""".strip().split("\n")]
# pezzi rimasti senza una voce propria: entrano nel mare di cui fanno parte
UNISCI = {"m-stretto-di-magellano": ["Bay Inútil", "Seno Otway", "Seno de Skyring"], "m-mare-della-siberia-orientale": ["Ozero Mogotoyevo"], "m-mare-di-bering": ["Baird Inlet"], "m-baia-di-hudson": ["Wager Bay"],
          "m-bacino-di-foxe": ["@-80.52,69.91"], "m-baia-di-baffin": ["Murchison Sound"], "m-mare-del-labrador": ["Hamilton Inlet"], "m-mar-cinese-orientale": ["Yangtze River"], "m-oceano-atlantico": ["Boca Grande", "St. Helena Bay"],
          "m-oceano-pacifico": ["Columbia River"], "m-mare-di-scotia": ["Scotia Sea"]}
# stretti famosi che in Natural Earth non hanno un poligono: ritagliati dal mare con un riquadro. nome | tipo | contorno | altri nomi | mari che lo contengono | nota
RITAGLI = [l.split("|") for l in """
Stretto di Bering|Stretto|-170.6,65.2 -167,65.2 -167,66.4 -170.6,66.4|||Separa l'Asia dall'America: nel punto più stretto sono circa 85 km
Stretto di Messina|Stretto|15.35,37.85 15.75,37.85 15.8,38.3 15.5,38.32|messina||Separa la Sicilia dalla Calabria: nel punto più stretto sono circa 3 km
Canale d'Otranto|Canale|18.3,39.75 20.1,39.75 19.6,40.9 18.3,40.4|otranto,stretto di otranto||Unisce il Mare Adriatico al Mar Ionio
Canale di Sicilia|Canale|10.9,37.1 12.5,38 13.3,37 12.6,36.2 11.1,36.6|stretto di sicilia,sicilia||Separa la Sicilia dalla Tunisia
Bocche di Bonifacio|Stretto|8.9,41.2 9.5,41.15 9.5,41.42 8.9,41.42|stretto di bonifacio,bonifacio||Separano la Sardegna dalla Corsica
Golfo di Taranto|Golfo|16.4,39.6 17.15,39.6 18.4,39.8 18,40.6 16.4,40.6|taranto|m-mar-ionio
Stretto di Dover|Stretto|1.0,50.7 1.6,50.7 1.95,51 1.5,51.25 1.0,51.1|passo di calais,calais,manica||È il punto più stretto della Manica: circa 33 km
Stretto di Kerč'|Stretto|36.4,45 36.8,45 36.9,45.45 36.4,45.45|kerch,kerc||Unisce il Mar Nero al Mar d'Azov
Stretto della Sonda|Stretto|104.6,-6.6 105.4,-6.7 106.1,-5.85 105.6,-5.6 104.6,-5.8|sonda,sunda||Separa Giava da Sumatra: qui c'è il vulcano Krakatoa
Passaggio di Drake|Stretto|-68,-55.6 -66,-55 -64,-54.9 -56.5,-61 -62,-62.4 -66.5,-64.3|drake,canale di drake||Separa il Sud America dall'Antartide
Canale dello Yucatán|Canale|-87.2,21 -84.9,21.7 -84.7,22.2 -87.2,22|yucatan||Separa il Messico da Cuba
Stretto di Luzon|Stretto|120.6,18.4 122.3,18.4 122.3,22 120.7,22|luzon||Separa Taiwan dalle Filippine
Stretto di Kara|Stretto|56.5,70.2 59,70.2 59,70.9 56.5,70.9|kara||Unisce il Mare di Barents al Mare di Kara
Stretto di Gibilterra|Stretto|-6.1,35.7 -5.2,35.7 -5.2,36.25 -6.1,36.25|gibraltar||Separa l'Europa dall'Africa: nel punto più stretto sono circa 14 km
Bab el-Mandeb|Stretto|42.6,12.4 43.2,11.9 43.7,12.5 43.3,13.1 42.8,13.1|bab el mandeb||Unisce il Mar Rosso al Golfo di Aden
Stretto di La Pérouse|Stretto|141.6,45.3 142.6,45.1 142.8,46.7 142,46.1|la perouse,soya||Separa Hokkaidō (Giappone) da Sachalin (Russia)
""".strip().split("\n")]
tutto = unary_union(list(NE.values()) + SENZA)
mappa = {c["k"]: leggiD(c["d"]) for c in json.load(open("mappa.json"))["c"] if c["k"] != "GB"}
FIX = {"m-mare-delle-ebridi": ["GB-NIR", "GB-SCT"], "m-estuario-del-san-lorenzo": ["CA"], "m-stretto-di-hecate": ["CA"], "m-kara-bogaz-gol": ["TM"], "m-bahia-grande": ["AR"], "m-mare-dei-wadden": ["DE", "DK", "NL"], "m-stretto-di-luzon": ["PH", "TW"], "m-passaggio-di-drake": ["CL"]}
def nazioni(g):
    lim = .3 if g.area > 3 else .22
    return sorted(k for k, c in mappa.items() if c.distance(g) < lim)
def metti(n, t, g, al, sup, nota, en):
    k = "m-" + slug(n); g = fw(g).buffer(0); tol = min(.08, math.sqrt(g.area) / 45); ar = g.area
    g = g.simplify(tol).buffer(0); g = MultiPolygon([q for q in polys(g) if q.area > ar * .002])
    W[k] = {"k": k, "n": n, "en": en, "t": t, **voce(g, 2), "p": FIX.get(k) or nazioni(g), "al": sorted({a for a in al.split(",") if a})}
    if nota: W[k]["nt"] = nota.strip()
    for s in sup.split():
        W[s]["sub"] = sorted({*W[s].get("sub", []), k})
    return k
nuovi = []
for r in MARI:
    r += [""] * (6 - len(r)); ps = r[2].split(";"); nuovi.append(metti(r[0], r[1], unary_union([pezzo(p) for p in ps]).buffer(.002), r[3], r[4], r[5], r[0] if ps[0][0] == "@" or len(ps) > 1 and r[0] != "Golfo di Amundsen" else ps[0]))
for r in RITAGLI:
    r += [""] * (6 - len(r)); q = Polygon([tuple(map(float, a.split(","))) for a in r[2].split()]); nuovi.append(metti(r[0], r[1], tutto.intersection(q), r[3], r[4], r[5], r[0]))
# i fiumi si fermano dove comincia un estuario, una laguna o una baia nuova, così si può toccare l'acqua
acqua = unary_union([leggiD(W[k]["d"]).buffer(.05) for k in nuovi])
for x in W.values():
    if not x.get("ln") or x["t"] != "Fiume": continue
    l = unary_union([LineString([tuple(map(float, a.split(","))) for a in q.split("L")]) for q in x["d"].split("M")[1:] if "L" in q])
    if l.intersection(acqua).length < .15: continue
    r = l.difference(acqua); r = linemerge(r) if hasattr(r, "geoms") else r; r = [q for q in (r.geoms if hasattr(r, "geoms") else [r]) if q.length > .4]
    if sum(q.length for q in r) < l.length * .5: print("resta intero", x["n"]); continue
    m = max(r, key=lambda q: q.length); P = Point(x["x"], x["y"])
    if min(q.distance(P) for q in r) > .1: c = m.interpolate(.5, normalized=True); x.update(x=round(c.x, 2), y=round(c.y, 2), ll=inv(c.x, c.y))
    x["d"] = "".join("M" + "L".join(num(a, 2) + "," + num(b, 2) for a, b in q.coords) for q in r); print("tagliato", x["n"], round(l.length, 1), "->", round(sum(q.length for q in r), 1))
for k, ps in UNISCI.items():
    g = leggiD(W[k]["d"]); u = fw(unary_union([pezzo(p) for p in ps])).buffer(.04).simplify(.05); d = u.difference(g)
    if d.area > .05: W[k]["d"] += path(MultiPolygon([q for q in polys(d) if q.area > .02]), 2); print("unito a", W[k]["n"], round(d.area, 1))
for k in nuovi: print(W[k]["n"], W[k]["a"], *W[k]["p"])
for k, x in W.items():
    if x.get("sub"): assert all(s in W for s in x["sub"]), k
# Oceano Antartico rifatto: la semplificazione lo aveva rovinato. E un punto giusto per le etichette dei due oceani polari
so = next(v for n, v in NE.items() if n.lower() == "southern ocean")
ata = unary_union([shape(f["geometry"]).buffer(0) for f in leggi("ne_10m_admin_0_countries") if f["properties"]["ADM0_A3"] == "ATA"])
buco = box(-180, -84, 180, -60).difference(ata).difference(tutto)  # acqua senza nome attorno all'Antartide
so = unary_union([so, *[q.buffer(.02) for q in polys(buco) if q.area > .3]]).intersection(box(-179.85, -86, 179.85, -50))
W["m-oceano-antartico"].update(voce(fw(shapely.segmentize(so.simplify(.12), 2)).buffer(0), 2, 1))
for k, q in (("m-mar-glaciale-artico", (-172, 85)), ("m-oceano-antartico", (105, -62.5))):
    x, y = proj(*q); W[k].update(x=round(x, 1), y=round(y, 1), ll=list(q)); print(W[k]["n"], W[k]["a"], len(W[k]["d"]), leggiD(W[k]["d"]).contains(Point(x, y)))
# i confini lungo un parallelo hanno bisogno di punti intermedi, se no sul globo tagliano dritto
def fitto(d):
    out = []
    for q in d.split("M")[1:]:
        p = [tuple(map(float, a.split(","))) for a in q.rstrip("Z").split("L")]; r = []
        for a, b in zip(p, p[1:] + p[:1]):
            n = max(1, math.ceil(abs(b[0] - a[0]) / 6)) if abs(b[1] - a[1]) < .3 else 1
            r += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
        out.append("M" + "L".join(num(x, 2) + "," + num(y, 2) for x, y in r) + "Z")
    return "".join(out)
for x in W.values():
    if not x.get("ln") and not x.get("lg"): x["d"] = fitto(x["d"])
# ultimo giro attorno all'Antartide: l'acqua ancora scoperta va all'Oceano Antartico
sud = fw(shapely.segmentize(box(-179.85, -84, 179.85, -60.6).difference(ata.simplify(.05)), 2)).buffer(0)
resto = sud.difference(unary_union([leggiD(x["d"]) for x in W.values() if not x.get("ln") and x["b"][3] > 440]))
r = [q.buffer(.03) for q in polys(resto) if q.area > .5]; print("resto antartico", round(sum(q.area for q in r), 1))
if r: W["m-oceano-antartico"]["d"] = fitto(path(unary_union([leggiD(W["m-oceano-antartico"]["d"]), *r]).buffer(0), 2))
ordine = {"Oceano": 0, "Mare": 1, "Golfo": 2, "Baia": 2, "Estuario": 2, "Canale": 3, "Stretto": 3, "Fiordo": 3, "Fiume": 4, "Lago": 5, "Laguna": 5}
out = sorted(W.values(), key=lambda x: (ordine[x["t"]], -x["a"])); json.dump(out, open("acqua.json", "w"), ensure_ascii=False, separators=(",", ":")); print(len(out), "voci", len(nuovi), "nuove")

# ---------- isole che mancavano in mappa.json: senza contorno non si potevano toccare ----------
J = json.load(open("mappa.json")); C = {c["k"]: c for c in J["c"]}; T = unary_union(list(mappa.values())).buffer(.06); n = 0
from shapely.prepared import prep
TP = prep(T); tocc = {}
for f in leggi("ne_10m_admin_0_countries"):
    p = f["properties"]; iso = p["ISO_A2_EH"]
    if p["ADM0_A3"] == "ATA": continue
    for q in polys(fw(shape(f["geometry"]).buffer(0)).buffer(0)):
        if q.area < .07 or TP.intersects(q): continue
        # i territori lontani hanno una voce loro: vince la terra già in mappa più vicina, se è a due passi; altrimenti lo stato
        v = min(mappa, key=lambda k: mappa[k].distance(q)); k = iso if iso in mappa and iso not in ("FR", "NL", "NO", "US") else v
        if k == "EH" or k not in C: print("saltata", p["NAME"], inv(q.centroid.x, q.centroid.y)); continue
        C[k]["d"] += path(q.simplify(.05), 2); n += 1; tocc.setdefault(k, []).append(inv(q.centroid.x, q.centroid.y))
print("isole aggiunte", n, {k: len(v) for k, v in tocc.items()}); print({k: tocc.get(k) for k in ("FR", "NL", "NO", "US", "MF", "GP", "GB-ENG", "GB-SCT", "SO", "CY")})
json.dump(J, open("mappa.json", "w"), ensure_ascii=False, separators=(",", ":"))
