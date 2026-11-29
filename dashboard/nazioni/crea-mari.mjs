import fs from "fs";
import * as d3 from "d3-geo";
import { topology } from "topojson-server";
import { presimplify, simplify, quantile } from "topojson-simplify";
import { feature } from "topojson-client";
const g = JSON.parse(fs.readFileSync("mar50.geojson"));
const TYPE = { ocean:"Oceano", sea:"Mare", gulf:"Golfo", bay:"Baia", channel:"Canale", strait:"Stretto" };
const SKIP = new Set(["Inner Seas", "Inner Sea", "The North Western Passages", "Bristol Channel", "Cook Inlet", "Bay of Fundy", "Bay of Plenty", "Bristol Bay", "Chesapeake Bay", "Melville Bay", "Ungava Bay", "James Bay"]);
const KEEP_SMALL = new Set(["Strait of Gibraltar", "Strait of Malacca", "Golfe du Lion", "Gulf of Finland", "Gulf of Tonkin", "Golfo de Panamá", "Río de la Plata", "Bay of Biscay"]);
const FIX = { "golfo del Bengala":"Golfo del Bengala", "Oceano antartico":"Oceano Antartico", "Mare dei Ciukci":"Mare dei Ciukci", "la Manica":"Canale della Manica" };
const groups = {};
for (const f of g.features){
  const p = f.properties; if (!TYPE[p.featurecla] || SKIP.has(p.name)) continue;
  if (p.featurecla !== "ocean" && p.featurecla !== "sea" && p.scalerank > 3 && !KEEP_SMALL.has(p.name)) continue;
  let n = FIX[p.name_it] || p.name_it || p.name; n = n[0].toUpperCase() + n.slice(1);
  (groups[n] = groups[n] || { n, en: p.name.replace(/^(North|South) /, ""), t: TYPE[p.featurecla], fs: [] }).fs.push(f);
}
const ids = {}; const slug = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z]+/g, "-").replace(/^-|-$/g, "");
const fc = { type:"FeatureCollection", features: Object.values(groups).map(gr => { const id = "m-" + slug(gr.n); ids[id] = gr;
  return { type:"Feature", id, properties:{}, geometry:{ type:"MultiPolygon", coordinates: gr.fs.flatMap(f => f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates) } }; }) };
let topo = topology({ c: fc }, 1e5); topo = presimplify(topo);
{ const small = new Set(fc.features.filter(f => d3.geoArea(f) < 4e-4).map(f => f.id)); const arcsOf = g => { const s = []; const w = a => Array.isArray(a) ? a.forEach(w) : s.push(a < 0 ? ~a : a); w(g.arcs); return s; };
  for (const geo of topo.objects.c.geometries) if (small.has(geo.id)) for (const ai of arcsOf(geo)) for (const pt of topo.arcs[ai]) pt[2] = Infinity; }
topo = simplify(topo, quantile(topo, 0.3));
const fc2 = feature(topo, topo.objects.c);
const W = 1000, H = 520, proj = d3.geoNaturalEarth1().fitExtent([[4,4],[W-4,H-4]], { type:"Sphere" }), path = d3.geoPath(proj).digits(1);
const order = { Oceano:0, Mare:1, Golfo:2, Baia:2, Canale:3, Stretto:3 };
const out = [];
for (const f of fc2.features){ const gr = ids[f.id], d = path(f); if (!d || path.area(f) < .01) continue; // Luzon, Drake e Scotia nei dati sono solo segnaposto minuscoli
  const polys = f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates;
  let best = null, ba = -1; for (const pc of polys){ const gf = { type:"Polygon", coordinates:pc }, a = path.area(gf); if (a > ba){ ba = a; best = gf; } }
  const big = polys.map(pc => ({ type:"Polygon", coordinates:pc })).filter(gf => path.area(gf) >= ba / 8);
  const bb = path.bounds({ type:"GeometryCollection", geometries:big }), ctr = path.centroid(best), ll = d3.geoCentroid(best);
  out.push({ k:f.id, n:gr.n, en:gr.en, t:gr.t, o:order[gr.t], d, x:+ctr[0].toFixed(1), y:+ctr[1].toFixed(1), b:bb.flat().map(v => +v.toFixed(1)), a:+path.area(f).toFixed(2), ll:ll.map(v => +v.toFixed(2)) });
}
out.sort((a, b) => a.o - b.o || b.a - a.a);
fs.writeFileSync(process.argv[2] || "mari.json", JSON.stringify(out));
console.log(out.length, fs.statSync(process.argv[2] || "mari.json").size); console.log(out.map(o => o.n + "(" + o.a + ")").join(", "));
