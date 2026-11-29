// Crea acqua.json (oceani, mari, golfi, stretti, fiumi e canali) per la sezione Acqua.
// Dati: Natural Earth 1:10m (marine polys + rivers), preparati da prepara-acqua.py -> acqua-src.geojson.
// Uso: node crea-acqua.mjs [quantile] [uscita]
import fs from "fs";
import * as d3 from "d3-geo";
import { topology } from "topojson-server";
import { presimplify, simplify, quantile } from "topojson-simplify";
import { feature } from "topojson-client";
const src = JSON.parse(fs.readFileSync("acqua-src.geojson"));
const isLine = f => /LineString/.test(f.geometry.type);
const seas = { type:"FeatureCollection", features: src.features.filter(f => !isLine(f)) };
const rivs = { type:"FeatureCollection", features: src.features.filter(isLine) };
let topo = topology({ s: seas, r: rivs }, 1e5); topo = presimplify(topo);
{ /* i mari piccoli e gli stretti tengono tutti i punti */
  const small = new Set(seas.features.filter(f => d3.geoArea(f) < 4e-4).map(f => f.id));
  const arcsOf = g => { const s = []; const w = a => Array.isArray(a) ? a.forEach(w) : s.push(a < 0 ? ~a : a); w(g.arcs); return s; };
  for (const geo of topo.objects.s.geometries) if (small.has(geo.id)) for (const ai of arcsOf(geo)) for (const pt of topo.arcs[ai]) pt[2] = Infinity; }
topo = simplify(topo, quantile(topo, +process.argv[2] || 0.2));
const W = 1000, H = 520, proj = d3.geoNaturalEarth1().fitExtent([[4,4],[W-4,H-4]], { type:"Sphere" }), path = d3.geoPath(proj).digits(1);
const order = { Oceano:0, Mare:1, Golfo:2, Baia:2, Canale:3, Stretto:3, Fiume:4 };
const out = [];
const P = id => src.features.find(f => f.id === id).properties;
for (const f of feature(topo, topo.objects.s).features){
  /* dopo la semplificazione un anellino può "rovesciarsi" e coprire tutto il mondo: lo tolgo */
  const polys = (f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates).filter(pc => d3.geoArea({ type:"Polygon", coordinates:pc }) < 2 * Math.PI);
  f.geometry = { type:"MultiPolygon", coordinates:polys };
  const pr = P(f.id), d = path(f); if (!polys.length || !d || path.area(f) < .01) continue;
  let best = null, ba = -1; for (const pc of polys){ const gf = { type:"Polygon", coordinates:pc }, a = path.area(gf); if (a > ba){ ba = a; best = gf; } }
  const big = polys.map(pc => ({ type:"Polygon", coordinates:pc })).filter(gf => path.area(gf) >= ba / 8);
  const bb = path.bounds({ type:"GeometryCollection", geometries:big }), ctr = path.centroid(best), ll = d3.geoCentroid(best);
  out.push({ k:f.id, n:pr.n, en:pr.en, t:pr.t, d, x:+ctr[0].toFixed(1), y:+ctr[1].toFixed(1), b:bb.flat().map(v => +v.toFixed(1)), a:+path.area(f).toFixed(2), ll:ll.map(v => +v.toFixed(2)), p:pr.p, ...(pr.sub && pr.sub.length ? { sub:pr.sub } : {}) });
}
for (const f of feature(topo, topo.objects.r).features){
  const pr = P(f.id), d = path(f); if (!d) continue;
  /* punto per l'etichetta: a metà del tratto più lungo */
  const parts = f.geometry.type === "LineString" ? [f.geometry.coordinates] : f.geometry.coordinates;
  const len = c => d3.geoLength({ type:"LineString", coordinates:c });
  const main = parts.reduce((a, c) => len(c) > len(a) ? c : a);
  let half = len(main) / 2, mid = main[0];
  for (let i = 1; i < main.length; i++){ const s = d3.geoDistance(main[i - 1], main[i]); if (half <= s){ mid = d3.geoInterpolate(main[i - 1], main[i])(half / s); break; } half -= s; }
  const xy = proj(mid), bb = path.bounds(f);
  out.push({ k:f.id, n:pr.n, en:pr.en, t:pr.t, ln:1, d, x:+xy[0].toFixed(1), y:+xy[1].toFixed(1), b:bb.flat().map(v => +v.toFixed(1)), a:+((bb[1][0] - bb[0][0]) * (bb[1][1] - bb[0][1])).toFixed(2), ll:mid.map(v => +v.toFixed(2)), p:pr.p, ...(pr.al && pr.al.length ? { al:pr.al } : {}) });
}
out.sort((a, b) => order[a.t] - order[b.t] || b.a - a.a);
const file = process.argv[3] || "acqua.json";
fs.writeFileSync(file, JSON.stringify(out));
console.log(out.length, fs.statSync(file).size);
