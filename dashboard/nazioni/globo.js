/* earcut 2.2.4, (c) Mapbox, licenza ISC: divide i poligoni in triangoli */
!function(e){"object"==typeof exports&&"undefined"!=typeof module?module.exports=e():"function"==typeof define&&define.amd?define([],e):("undefined"!=typeof window?window:"undefined"!=typeof global?global:"undefined"!=typeof self?self:this).earcut=e()}(function(){return function r(x,i,u){function f(n,e){if(!i[n]){if(!x[n]){var t="function"==typeof require&&require;if(!e&&t)return t(n,!0);if(o)return o(n,!0);throw(e=new Error("Cannot find module '"+n+"'")).code="MODULE_NOT_FOUND",e}t=i[n]={exports:{}},x[n][0].call(t.exports,function(e){return f(x[n][1][e]||e)},t,t.exports,r,x,i,u)}return i[n].exports}for(var o="function"==typeof require&&require,e=0;e<u.length;e++)f(u[e]);return f}({1:[function(e,n,t){"use strict";function r(e,n,t){t=t||2;var r,x,i,u,f,o=n&&n.length,v=o?n[0]*t:e.length,p=s(e,0,v,t,!0),y=[];if(p&&p.next!==p.prev){if(o&&(p=function(e,n,t,r){var x,i,u,f,o=[];for(x=0,i=n.length;x<i;x++)f=n[x]*r,u=x<i-1?n[x+1]*r:e.length,(f=s(e,f,u,r,!1))===f.next&&(f.steiner=!0),o.push(function(e){var n=e,t=e;for(;(n.x<t.x||n.x===t.x&&n.y<t.y)&&(t=n),n=n.next,n!==e;);return t}(f));for(o.sort(c),x=0;x<o.length;x++)t=function(e,n){var t=function(e,n){var t,r=n,x=e.x,i=e.y,u=-1/0;do{if(i<=r.y&&i>=r.next.y&&r.next.y!==r.y){var f=r.x+(i-r.y)*(r.next.x-r.x)/(r.next.y-r.y);if(f<=x&&u<f&&(u=f,t=r.x<r.next.x?r:r.next,f===x))return t}}while(r=r.next,r!==n);if(!t)return null;var o,v=t,p=t.x,y=t.y,a=1/0;r=t;for(;x>=r.x&&r.x>=p&&x!==r.x&&D(i<y?x:u,i,p,y,i<y?u:x,i,r.x,r.y)&&(o=Math.abs(i-r.y)/(x-r.x),_(r,e)&&(o<a||o===a&&(r.x>t.x||r.x===t.x&&function(e,n){return E(e.prev,e,n.prev)<0&&E(n.next,e,e.next)<0}(t,r)))&&(t=r,a=o)),r=r.next,r!==v;);return t}(e,n);if(!t)return n;n=j(t,e);return q(n,n.next),q(t,t.next)}(o[x],t);return t}(e,n,p,t)),e.length>80*t){for(var a=r=e[0],l=x=e[1],h=t;h<v;h+=t)(i=e[h])<a&&(a=i),(u=e[h+1])<l&&(l=u),r<i&&(r=i),x<u&&(x=u);f=0!==(f=Math.max(r-a,x-l))?32767/f:0}O(p,y,t,a,l,f,0)}return y}function s(e,n,t,r,x){var i,u;if(x===0<d(e,n,t,r))for(i=n;i<t;i+=r)u=f(i,e[i],e[i+1],u);else for(i=t-r;n<=i;i-=r)u=f(i,e[i],e[i+1],u);return u&&N(u,u.next)&&(C(u),u=u.next),u}function q(e,n){if(!e)return e;n=n||e;var t,r=e;do{if(t=!1,r.steiner||!N(r,r.next)&&0!==E(r.prev,r,r.next))r=r.next;else{if(C(r),(r=n=r.prev)===r.next)break;t=!0}}while(t||r!==n);return n}function O(e,n,t,r,x,i,u){if(e){if(!u&&i){for(var f=e,o=r,v=x,p=i,y=f;0===y.z&&(y.z=k(y.x,y.y,o,v,p)),y.prevZ=y.prev,y.nextZ=y.next,(y=y.next)!==f;);y.prevZ.nextZ=null,y.prevZ=null;var a,l,h,s,c,d,Z,g,w=y,M=1;do{for(l=w,c=w=null,d=0;l;){for(d++,h=l,a=Z=0;a<M&&(Z++,h=h.nextZ);a++);for(g=M;0<Z||0<g&&h;)0!==Z&&(0===g||!h||l.z<=h.z)?(l=(s=l).nextZ,Z--):(h=(s=h).nextZ,g--),c?c.nextZ=s:w=s,s.prevZ=c,c=s;l=h}}while(c.nextZ=null,M*=2,1<d)}for(var b,m,z=e;e.prev!==e.next;)if(b=e.prev,m=e.next,i?function(e,n,t,r){var x=e.prev,i=e,u=e.next;if(0<=E(x,i,u))return;var f=x.x,o=i.x,v=u.x,p=x.y,y=i.y,a=u.y,l=f<o?f<v?f:v:o<v?o:v,h=p<y?p<a?p:a:y<a?y:a,s=o<f?v<f?f:v:v<o?o:v,c=y<p?a<p?p:a:a<y?y:a,d=k(l,h,n,t,r),Z=k(s,c,n,t,r),g=e.prevZ,w=e.nextZ;for(;g&&g.z>=d&&w&&w.z<=Z;){if(g.x>=l&&g.x<=s&&g.y>=h&&g.y<=c&&g!==x&&g!==u&&D(f,p,o,y,v,a,g.x,g.y)&&0<=E(g.prev,g,g.next))return;if(g=g.prevZ,w.x>=l&&w.x<=s&&w.y>=h&&w.y<=c&&w!==x&&w!==u&&D(f,p,o,y,v,a,w.x,w.y)&&0<=E(w.prev,w,w.next))return;w=w.nextZ}for(;g&&g.z>=d;){if(g.x>=l&&g.x<=s&&g.y>=h&&g.y<=c&&g!==x&&g!==u&&D(f,p,o,y,v,a,g.x,g.y)&&0<=E(g.prev,g,g.next))return;g=g.prevZ}for(;w&&w.z<=Z;){if(w.x>=l&&w.x<=s&&w.y>=h&&w.y<=c&&w!==x&&w!==u&&D(f,p,o,y,v,a,w.x,w.y)&&0<=E(w.prev,w,w.next))return;w=w.nextZ}return 1}(e,r,x,i):function(e){var n=e.prev,t=e,e=e.next;if(0<=E(n,t,e))return;var r=n.x,x=t.x,i=e.x,u=n.y,f=t.y,o=e.y,v=r<x?r<i?r:i:x<i?x:i,p=u<f?u<o?u:o:f<o?f:o,y=x<r?i<r?r:i:i<x?x:i,a=f<u?o<u?u:o:o<f?f:o,l=e.next;for(;l!==n;){if(l.x>=v&&l.x<=y&&l.y>=p&&l.y<=a&&D(r,u,x,f,i,o,l.x,l.y)&&0<=E(l.prev,l,l.next))return;l=l.next}return 1}(e))n.push(b.i/t|0),n.push(e.i/t|0),n.push(m.i/t|0),C(e),e=m.next,z=m.next;else if((e=m)===z){u?1===u?O(e=function(e,n,t){var r=e;do{var x=r.prev,i=r.next.next}while(!N(x,i)&&U(x,r,r.next,i)&&_(x,i)&&_(i,x)&&(n.push(x.i/t|0),n.push(r.i/t|0),n.push(i.i/t|0),C(r),C(r.next),r=e=i),r=r.next,r!==e);return q(r)}(q(e),n,t),n,t,r,x,i,2):2===u&&function(e,n,t,r,x,i){var u=e;do{for(var f,o=u.next.next;o!==u.prev;){if(u.i!==o.i&&function(e,n){return e.next.i!==n.i&&e.prev.i!==n.i&&!function(e,n){var t=e;do{if(t.i!==e.i&&t.next.i!==e.i&&t.i!==n.i&&t.next.i!==n.i&&U(t,t.next,e,n))return 1}while(t=t.next,t!==e);return}(e,n)&&(_(e,n)&&_(n,e)&&function(e,n){var t=e,r=!1,x=(e.x+n.x)/2,i=(e.y+n.y)/2;for(;t.y>i!=t.next.y>i&&t.next.y!==t.y&&x<(t.next.x-t.x)*(i-t.y)/(t.next.y-t.y)+t.x&&(r=!r),t=t.next,t!==e;);return r}(e,n)&&(E(e.prev,e,n.prev)||E(e,n.prev,n))||N(e,n)&&0<E(e.prev,e,e.next)&&0<E(n.prev,n,n.next))}(u,o))return f=j(u,o),u=q(u,u.next),f=q(f,f.next),O(u,n,t,r,x,i,0),O(f,n,t,r,x,i,0);o=o.next}}while(u=u.next,u!==e)}(e,n,t,r,x,i):O(q(e),n,t,r,x,i,1);break}}}function c(e,n){return e.x-n.x}function k(e,n,t,r,x){return(e=1431655765&((e=858993459&((e=252645135&((e=16711935&((e=(e-t)*x|0)|e<<8))|e<<4))|e<<2))|e<<1))|(n=1431655765&((n=858993459&((n=252645135&((n=16711935&((n=(n-r)*x|0)|n<<8))|n<<4))|n<<2))|n<<1))<<1}function D(e,n,t,r,x,i,u,f){return(e-u)*(i-f)<=(x-u)*(n-f)&&(t-u)*(n-f)<=(e-u)*(r-f)&&(x-u)*(r-f)<=(t-u)*(i-f)}function E(e,n,t){return(n.y-e.y)*(t.x-n.x)-(n.x-e.x)*(t.y-n.y)}function N(e,n){return e.x===n.x&&e.y===n.y}function U(e,n,t,r){var x=v(E(e,n,t)),i=v(E(e,n,r)),u=v(E(t,r,e)),f=v(E(t,r,n));return x!==i&&u!==f||(0===x&&o(e,t,n)||(0===i&&o(e,r,n)||(0===u&&o(t,e,r)||!(0!==f||!o(t,n,r)))))}function o(e,n,t){return n.x<=Math.max(e.x,t.x)&&n.x>=Math.min(e.x,t.x)&&n.y<=Math.max(e.y,t.y)&&n.y>=Math.min(e.y,t.y)}function v(e){return 0<e?1:e<0?-1:0}function _(e,n){return E(e.prev,e,e.next)<0?0<=E(e,n,e.next)&&0<=E(e,e.prev,n):E(e,n,e.prev)<0||E(e,e.next,n)<0}function j(e,n){var t=new u(e.i,e.x,e.y),r=new u(n.i,n.x,n.y),x=e.next,i=n.prev;return(e.next=n).prev=e,(t.next=x).prev=t,(r.next=t).prev=r,(i.next=r).prev=i,r}function f(e,n,t,r){e=new u(e,n,t);return r?(e.next=r.next,(e.prev=r).next.prev=e,r.next=e):(e.prev=e).next=e,e}function C(e){e.next.prev=e.prev,e.prev.next=e.next,e.prevZ&&(e.prevZ.nextZ=e.nextZ),e.nextZ&&(e.nextZ.prevZ=e.prevZ)}function u(e,n,t){this.i=e,this.x=n,this.y=t,this.prev=null,this.next=null,this.z=0,this.prevZ=null,this.nextZ=null,this.steiner=!1}function d(e,n,t,r){for(var x=0,i=n,u=t-r;i<t;i+=r)x+=(e[u]-e[i])*(e[i+1]+e[u+1]),u=i;return x}n.exports=r,(n.exports.default=r).deviation=function(e,n,t,r){var x=n&&n.length,i=x?n[0]*t:e.length,u=Math.abs(d(e,0,i,t));if(x)for(var f=0,o=n.length;f<o;f++){var v=n[f]*t,p=f<o-1?n[f+1]*t:e.length;u-=Math.abs(d(e,v,p,t))}for(var y=0,f=0;f<r.length;f+=3){var a=r[f]*t,l=r[f+1]*t,h=r[f+2]*t;y+=Math.abs((e[a]-e[h])*(e[1+l]-e[1+a])-(e[a]-e[l])*(e[1+h]-e[1+a]))}return 0===u&&0===y?0:Math.abs((y-u)/u)},r.flatten=function(e){for(var n=e[0][0].length,t={vertices:[],holes:[],dimensions:n},r=0,x=0;x<e.length;x++){for(var i=0;i<e[x].length;i++)for(var u=0;u<n;u++)t.vertices.push(e[x][i][u]);0<x&&(r+=e[x-1].length,t.holes.push(r))}return t}},{}]},{},[1])(1)});

"use strict";
/* ============================================================================
   Globo: la Terra in 3D (WebGL2, senza librerie esterne).
   - la Terra è un ellissoide vero (schiacciamento WGS84 1/298,257), calcolato pixel per pixel: bordo sempre liscio
   - nazioni, mari e fiumi restano disegni vettoriali: nitidi a qualsiasi ingrandimento
   - si ridisegna solo quando cambia qualcosa, così non consuma batteria
   Uso: GL3.init(canvas, overlay) → GL3.add(...) → GL3.build() ; vista in GL3.V {lon, lat, k, cx, cy}
   k = pixel dello schermo per raggio terrestre, misurati al centro della vista.
   GL3.opt.flat = carta in 2D (proiezione di Miller): stessi dati e stessa vista, k = pixel per radiante di longitudine.
   La carta si ripete in orizzontale, così si può scorrere all'infinito.
   ============================================================================ */
const GL3 = (() => {
  const D2R = Math.PI / 180, R2D = 180 / Math.PI;
  const FL = 1 / 298.257223563, E2 = FL * (2 - FL), BA = 1 / (1 - FL);
  const V = { lon: 12, lat: 24, k: 300, cx: 0, cy: 0 };
  let gl, cv, W = 1, H = 1, dpr = 1, F = 1000, dirty = true, raf = 0, onFrame = null;
  let cam = null, tex = null, texOn = 0, pal = null, palTex = null, P = {}, B = {};
  const opt = { sat: 1, pulse: null, flat: false };
  const TAU = Math.PI * 2, mil = lat => 1.25 * Math.log(Math.tan(Math.PI / 4 + .4 * lat * D2R)), limy = y => 2.5 * (Math.atan(Math.exp(.8 * y)) - Math.PI / 4) * R2D, YM = mil(90), OV = -169 * D2R; /* in 2D la carta comincia e finisce nello stretto di Bering, così nessun paese grande resta tagliato */

  /* ---------- geometria ---------- */
  function vec(lon, lat){ /* longitudine/latitudine → punto sull'ellissoide */
    const l = lon * D2R, p = lat * D2R, s = Math.sin(p), c = Math.cos(p), N = 1 / Math.sqrt(1 - E2 * s * s);
    return [N * c * Math.sin(l), N * (1 - E2) * s, N * c * Math.cos(l)];
  }
  function camera(v = V){
    if (opt.flat) return { flat: 1, X: v.lon * D2R, Y: mil(v.lat), k: v.k, cx: v.cx, cy: v.cy, e: [-v.lon * D2R, mil(v.lat), 0], r: [1, 0, 0], u: [0, 1, 0], n: [0, 0, 1] };
    const l = v.lon * D2R, p = v.lat * D2R, sl = Math.sin(l), cl = Math.cos(l), sp = Math.sin(p), cp = Math.cos(p);
    const n = [cp * sl, sp, cp * cl], r = [cl, 0, -sl], u = [-sp * sl, cp, -sp * cl], S = vec(v.lon, v.lat), d = F / v.k;
    return { n, r, u, e: [S[0] + n[0] * d, S[1] + n[1] * d, S[2] + n[2] * d], cx: v.cx, cy: v.cy };
  }
  /* punto 3D → schermo; il terzo valore è > 0 se è sulla faccia visibile */
  const giro = l => l - TAU * Math.floor((l - OV) / TAU); /* longitudine dentro la carta */
  function piano(l, y, c){ return [c.cx + c.k * (giro(l) - c.X), c.cy - c.k * (y - c.Y), 1]; }
  function proj3(q, c = cam){
    if (c.flat) return piano(Math.atan2(q[0], q[2]), mil(Math.atan2(q[1] / (1 - E2), Math.hypot(q[0], q[2])) * R2D), c);
    const x = q[0] - c.e[0], y = q[1] - c.e[1], z = q[2] - c.e[2], w = -(x * c.n[0] + y * c.n[1] + z * c.n[2]);
    return [c.cx + F * (x * c.r[0] + y * c.r[1] + z * c.r[2]) / w, c.cy - F * (x * c.u[0] + y * c.u[1] + z * c.u[2]) / w,
      q[0] * c.e[0] + q[1] * c.e[1] * BA * BA + q[2] * c.e[2] - 1];
  }
  const project = (lon, lat, c = cam) => c.flat ? piano(lon * D2R, mil(lat), c) : proj3(vec(lon, lat), c);
  /* schermo → longitudine/latitudine (null se fuori dalla Terra) */
  function unproject(sx, sy, c = cam){
    if (c.flat){ const y = c.Y - (sy - c.cy) / c.k, x = c.X + (sx - c.cx) / c.k; return Math.abs(y) > YM || x < OV || x > OV + TAU ? null : [(((x * R2D + 180) % 360) + 360) % 360 - 180, limy(y)]; }
    const a = (sx - c.cx) / F, b = -(sy - c.cy) / F;
    const d = [0, 1, 2].map(i => c.r[i] * a + c.u[i] * b - c.n[i]), e = c.e;
    const dy = d[1] * BA, ey = e[1] * BA, A = d[0] * d[0] + dy * dy + d[2] * d[2], Bq = e[0] * d[0] + ey * dy + e[2] * d[2], Cq = e[0] * e[0] + ey * ey + e[2] * e[2] - 1;
    const q = Bq * Bq - A * Cq; if (q < 0) return null;
    const t = (-Bq - Math.sqrt(q)) / A, x = e[0] + d[0] * t, y = e[1] + d[1] * t, z = e[2] + d[2] * t;
    return [Math.atan2(x, z) * R2D, Math.atan2(y / (1 - E2), Math.hypot(x, z)) * R2D];
  }
  /* raggio del globo in pixel ↔ k */
  const kOfR = R => F / (Math.sqrt(1 + (F / R) ** 2) - 1);
  const rOfK = k => F / Math.sqrt((1 + F / k) ** 2 - 1);

  /* ---------- shader ---------- */
  const COMMON = `#version 300 es
precision highp float; precision highp int;
uniform vec3 uE,uR,uU,uN; uniform vec2 uC,uS; uniform float uF;
const float BA=${BA.toFixed(9)};
`;
  const PROJ = `
vec4 prj(vec3 p){ vec3 d=p-uE; float w=-dot(d,uN);
  return vec4((2.*uC.x/uS.x-1.)*w+2.*uF*dot(d,uR)/uS.x,(1.-2.*uC.y/uS.y)*w+2.*uF*dot(d,uU)/uS.y,0.,w); }
float face(vec3 p){ return p.x*uE.x+p.y*uE.y*BA*BA+p.z*uE.z-1.; }
`;
  const VS_Q = COMMON + `void main(){ vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.); gl_Position=vec4(p,0.,1.); }`;
  const FS_G = COMMON + `
uniform sampler2D uT; uniform float uSat,uDpr,uK,uGrat; out vec4 o;
const float PI=3.14159265359, E2=${E2.toFixed(9)};
float h3(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
/* stelle: puntini nitidi in pixel, uguali su ogni schermo; poche grandi con un filo di alone, molte piccole */
vec3 stars(vec3 d){ vec3 c=vec3(0.); for(int i=0;i<3;i++){ float s=i==0?26.:i==1?52.:96.; vec3 f=floor(d*s), g=f+200.+float(i)*37.;
    if(h3(g)>(i==0?.94:.93)){ vec3 t=normalize(f+.5+(vec3(h3(g+3.),h3(g+5.),h3(g+9.))-.5)*.7); if(any(notEqual(floor(t*s),f))) continue;
      float l=length(d-t)*uF, z=i==0?1.5:i==1?1.05:.75, m=1.-smoothstep(z*.35,z*1.25,l);
      c+=(m+(i==0?.2*exp(-l*l/12.):0.))*mix(vec3(.72,.83,1.),vec3(1.,.94,.84),h3(g+11.))*(i==0?1.:i==1?.9:.75)*(.35+.65*h3(g+13.)); } }
  return c; }
vec3 tx(vec2 uv,vec2 gx,vec2 gy){
  vec2 sz=vec2(textureSize(uT,0)); float mag=max(length(gx*sz),length(gy*sz));
  if(mag>.7) return textureGrad(uT,uv,gx,gy).rgb;
  /* ingrandito oltre la risoluzione della foto: interpolazione cubica, niente quadretti */
  vec2 p=uv*sz-.5, f=fract(p); p=floor(p);
  vec2 w0=(1.-f)*(1.-f)*(1.-f)/6., w1=(4.-6.*f*f+3.*f*f*f)/6., w3=f*f*f/6., w2=1.-w0-w1-w3;
  vec2 g0=w0+w1, g1=w2+w3, a=(p-.5+w1/g0)/sz, b=(p+1.5+w3/g1)/sz;
  vec3 c=g0.y*(g0.x*textureLod(uT,vec2(a.x,a.y),0.).rgb+g1.x*textureLod(uT,vec2(b.x,a.y),0.).rgb)+g1.y*(g0.x*textureLod(uT,vec2(a.x,b.y),0.).rgb+g1.x*textureLod(uT,vec2(b.x,b.y),0.).rgb);
  vec3 s=textureLod(uT,uv,0.).rgb; return mix(c,c+(s-c)*.35,smoothstep(.0,.7,mag)); }
void main(){
  vec2 px=vec2(gl_FragCoord.x/uDpr,uS.y-gl_FragCoord.y/uDpr);
  vec3 d=normalize(uR*(px.x-uC.x)/uF-uU*(px.y-uC.y)/uF-uN);
  vec3 S=vec3(1.,BA,1.), e=uE*S, q=d*S; float A=dot(q,q), b=dot(e,q), c=dot(e,e)-1., dis=b*b-A*c;
  /* distanza del raggio dal bordo del globo, per l'atmosfera e per il contorno liscio */
  float m2=dot(e,e)-b*b/A, m=sqrt(max(m2,0.)), out_=m-1.;
  float D=length(uE), fw=max(fwidth(m),1e-6);
  vec3 L=normalize(uN*.78-uR*.5+uU*.55);
  float side=.5+.5*dot(normalize(uR*(px.x-uC.x)-uU*(px.y-uC.y)+1e-5),normalize(-uR*.6+uU*.65));
  vec3 bg=stars(d);
  float g=exp(-max(out_,0.)*34.)*.7+exp(-max(out_,0.)*13.)*.1;
  bg+=vec3(.2,.5,1.)*g*mix(.35,1.05,side);
  float t=(-b-sqrt(max(dis,0.)))/A; vec3 P=uE+d*t; if(dis<0.) P=(e+q*(-b/A))/(m*S);
  vec3 n=normalize(P*vec3(1.,BA*BA,1.));
  float lon=atan(P.x,P.z), lat=asin(clamp(n.y,-1.,1.));
  float u1=lon/(2.*PI)+.5, u2=fract(u1+.5)-.5; vec2 uvA=vec2(u1,.5-lat/PI);
  vec2 gx=vec2(dFdx(u1),dFdx(uvA.y)), gy=vec2(dFdy(u1),dFdy(uvA.y)), hx=vec2(dFdx(u2),dFdy(u2));
  if(abs(gx.x)+abs(gy.x)>abs(hx.x)+abs(hx.y)){ gx.x=hx.x; gy.x=hx.y; }
  vec3 dark=vec3(.012,.035,.085), col=dark; float sea=1.;
  if(uSat>0.){ vec3 c0=tx(uvA,gx,gy)*1.06; sea=smoothstep(.03,.2,c0.b-max(c0.r,c0.g)*.95);
    /* mare un po' più scuro della foto, con i bassi fondali che si leggono ancora */
    c0=mix(c0,vec3(.004,.03,.09)+c0*vec3(.3,.54,.6),sea); col=mix(dark,c0,uSat); }
  /* reticolo ogni 15 gradi */
  vec2 gr=vec2(lon,lat)*12./PI, w=vec2(12./PI*length(vec2(gx.x,gy.x))*2.*PI,12./PI*length(vec2(gx.y,gy.y))*PI);
  vec2 ln=1.-smoothstep(vec2(0.),w*1.1,abs(fract(gr-.5)-.5)); col+=vec3(.55,.75,1.)*max(ln.x*step(abs(lat),1.45),ln.y)*uGrat;
  float mu=max(dot(n,-d),0.), li=dot(n,L), far=clamp((D-1.)*.9,0.,1.);
  col*=mix(1.,.5+.62*smoothstep(-.35,.95,li),far);
  /* riflesso morbido del sole sul mare */
  vec3 hv=normalize(L-d); col+=vec3(.75,.88,1.)*pow(max(dot(n,hv),0.),38.)*.08*sea*far;
  float fr=pow(1.-mu,3.2); col=mix(col,vec3(.36,.65,1.)*mix(.55,1.1,side),fr*.6*far);
  float cov=b>0.?0.:clamp(.5-out_/fw,0.,1.);
  o=vec4(mix(bg,col,cov),1.); }`;
  const VS_F = COMMON + PROJ + `
layout(location=0) in vec3 aP; layout(location=1) in float aI; uniform sampler2D uPal; out vec4 vC; out float vF;
void main(){ vC=texelFetch(uPal,ivec2(int(aI+.5),0),0); vF=face(aP); gl_Position=vC.a<.004?vec4(2.,2.,2.,1.):prj(aP); }`;
  const FS_F = `#version 300 es
precision highp float; in vec4 vC; in float vF; out vec4 o;
void main(){ if(vF<0.) discard; o=vec4(vC.rgb*vC.a,vC.a); }`;
  const VS_L = COMMON + PROJ + `
layout(location=0) in vec3 aA; layout(location=1) in vec3 aB; layout(location=2) in float aI;
uniform sampler2D uPal; uniform float uDpr,uWid; uniform vec4 uCol; out vec4 vC; out float vF,vD,vW;
void main(){ vec4 c=texelFetch(uPal,ivec2(int(aI+.5),1),0); float w=texelFetch(uPal,ivec2(int(aI+.5),2),0).r*8.;
  if(uCol.a>0.){ c=uCol; w=uWid; }
  int v=gl_VertexID; float s=(v==0||v==2||v==3)?-1.:1.; bool e=(v==2||v==3||v==5)?true:false; if(v==4) e=false; if(v==1) e=false;
  if(v==4) s=1.; if(v==5) s=1.; if(v==3) s=-1.;
  vec4 a=prj(aA), b=prj(aB); vec2 pa=a.xy/a.w*uS*.5, pb=b.xy/b.w*uS*.5, d=pb-pa; float l=length(d); d=l>1e-5?d/l:vec2(1.,0.);
  float hw=w*.5+.75/uDpr; vec4 q=e?b:a; vec2 off=vec2(-d.y,d.x)*s*hw+d*(e?1.:-1.)*w*.3;
  vF=e?face(aB):face(aA); vC=vec4(c.rgb,c.a*clamp(vF/(.13*(length(uE)-1.)),0.,1.)); /* i confini sfumano verso il bordo del globo */ vD=s*hw; vW=w*.5; q.xy+=off/uS*2.*q.w;
  gl_Position=c.a<.004?vec4(2.,2.,2.,1.):q; }`;
  const FS_L = `#version 300 es
precision highp float; in vec4 vC; in float vF,vD,vW; uniform float uDpr; out vec4 o;
void main(){ if(vF<0.) discard; float a=vC.a*clamp((vW-abs(vD))*uDpr+.5,0.,1.)*min(1.,vW*2.*uDpr); if(a<.003) discard; o=vec4(vC.rgb*a,a); }`;

  /* carta in 2D: stessi colori e stesse linee, ma i punti sono già sul piano (uE = spostamento, uF = scala) */
  const PROJ2 = `
vec4 prj(vec3 p){ return vec4(2.*(uC.x+uF*(p.x+uE.x))/uS.x-1.,1.-2.*(uC.y-uF*(p.y-uE.y))/uS.y,0.,1.); }
float face(vec3 p){ return 1.; }
`;
  const VS_F2 = VS_F.replace(PROJ, PROJ2), VS_L2 = VS_L.replace(PROJ, PROJ2).replace("clamp(vF/(.13*(length(uE)-1.)),0.,1.)", "1.");
  const FS_G2 = FS_G.slice(0, FS_G.indexOf("void main(){")).replace("length(d-t)*uF", "length(d-t)*1000.") + `void main(){
  vec2 px=vec2(gl_FragCoord.x/uDpr,uS.y-gl_FragCoord.y/uDpr); float X=(px.x-uC.x)/uF-uE.x, Y=uE.y-(px.y-uC.y)/uF, yc=clamp(Y,-${YM.toFixed(6)},${YM.toFixed(6)});
  float lat=2.5*(atan(exp(.8*yc))-PI*.25), dl=cos(.8*lat), px1=1./(uF*uDpr);
  vec2 uv=vec2(X/(2.*PI)+.5,.5-lat/PI), gx=vec2(px1/(2.*PI),0.), gy=vec2(0.,px1*dl/PI);
  vec3 dark=vec3(.012,.035,.085), col=dark;
  if(uSat>0.){ vec3 c0=tx(uv,gx,gy)*1.06; float sea=smoothstep(.03,.2,c0.b-max(c0.r,c0.g)*.95);
    c0=mix(c0,vec3(.004,.03,.09)+c0*vec3(.3,.54,.6),sea); col=mix(dark,c0,uSat); }
  vec2 gr=vec2(X,lat)*12./PI, w=vec2(12./PI)*vec2(1.,dl)*px1, ln=1.-smoothstep(vec2(0.),w*1.1,abs(fract(gr-.5)-.5)); col+=vec3(.55,.75,1.)*max(ln.x,ln.y)*uGrat;
  float out_=max(abs(Y)-${YM.toFixed(6)},max(${OV.toFixed(6)}-X,X-${(OV + TAU).toFixed(6)}))*uF, s=max(out_,0.); vec2 q=px-uS*.5;
  vec3 bg=out_>0.?stars(normalize(vec3(q.x,-q.y,-1000.)/1000.))+vec3(.2,.5,1.)*(exp(-s*.16)*.3+exp(-s*.03)*.1):vec3(0.);
  o=vec4(mix(bg,col,clamp(.5-out_*uDpr,0.,1.)),1.); }`;

  function prog(vs, fs){
    const p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]){ const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h);
      if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error("shader: " + gl.getShaderInfoLog(h)); gl.attachShader(p, h); }
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error("link: " + gl.getProgramInfoLog(p));
    const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++){ const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
    return { p, u };
  }

  /* ---------- nazioni, mari e fiumi ---------- */
  const ENT = [], IDX = {}; let built = 0;
  /* rings: anelli [[lon,lat]...] chiusi (superfici) oppure lines: tratti aperti (fiumi) */
  function add(k, kind, rings){ IDX[k] = ENT.length; ENT.push({ k, kind, rings, i: ENT.length }); }
  const area = r => { let a = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) a += (r[j][0] - r[i][0]) * (r[j][1] + r[i][1]); return a / 2; };
  function inside(r, x, y){ let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++){ const a = r[i], b = r[j]; if ((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  const edge = (a, b) => (Math.abs(a[0]) > 179.5 && Math.abs(b[0]) > 179.5) || (Math.abs(a[1]) > 89.3 && Math.abs(b[1]) > 89.3); /* taglio della carta, non un confine vero */
  function tris(e, pos, id, fp, fi){
    const R = e.rings.filter(r => r.length > 3).map(r => ({ r, a: area(r) })); if (!R.length) return;
    const sg = Math.sign(R.reduce((m, x) => Math.abs(x.a) > Math.abs(m.a) ? x : m).a), outs = R.filter(x => Math.sign(x.a) === sg), holes = R.filter(x => Math.sign(x.a) !== sg && x.a);
    for (const o of outs) o.h = [];
    for (const h of holes){ const p = h.r[0]; let best = null; for (const o of outs) if (inside(o.r, p[0], p[1]) && (!best || Math.abs(o.a) < Math.abs(best.a))) best = o; if (best) best.h.push(h.r); }
    const put = (a, b, c, dep) => { /* i triangoli grandi si dividono per seguire la curvatura */
      const L = (p, q) => { const x = Math.min(Math.abs(p[0] - q[0]), 360) * Math.cos((p[1] + q[1]) / 2 * D2R), y = p[1] - q[1]; return x * x + y * y; }, M = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
      const ab = L(a, b), bc = L(b, c), ca = L(c, a), mx = Math.max(ab, bc, ca);
      if (mx > 20 && dep < 16){ if (mx === ab){ const m = M(a, b); put(a, m, c, dep + 1); put(m, b, c, dep + 1); } else if (mx === bc){ const m = M(b, c); put(a, b, m, dep + 1); put(a, m, c, dep + 1); } else { const m = M(c, a); put(a, b, m, dep + 1); put(m, b, c, dep + 1); } return; }
      for (const p of [a, b, c]){ const v = vec(p[0], p[1]); pos.push(v[0], v[1], v[2]); id.push(e.i); } };
    for (const o of outs){ const fl = [], hs = [], all = []; for (const r of [o.r, ...o.h]){ if (r !== o.r) hs.push(all.length); for (const p of r){ all.push(p); fl.push(p[0], p[1]); } }
      const ix = earcut(fl, hs.length ? hs : null, 2); for (let i = 0; i < ix.length; i += 3){ put(all[ix[i]], all[ix[i + 1]], all[ix[i + 2]], 0); for (let j = 0; j < 3; j++){ const p = all[ix[i + j]]; fp.push(p[0] * D2R, mil(p[1])); fi.push(e.i); } } }
  }
  function vao(attrs){ const v = gl.createVertexArray(); gl.bindVertexArray(v); attrs.forEach(([data, size, div, stride, off, buf], i) => { const b = buf || gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); if (!buf) gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
      gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, gl.FLOAT, false, stride || 0, off || 0); if (div) gl.vertexAttribDivisor(i, div); }); gl.bindVertexArray(null); return v; }
  /* un gruppo = tutte le nazioni oppure tutta l'acqua */
  function build(kinds, name){
    const pos = [], id = [], seg = [], fp = [], fi = [], fs = [], n0 = performance.now();
    for (const e of ENT) if (kinds.includes(e.kind)){
      if (e.kind !== "r") tris(e, pos, id, fp, fi);
      e.s0 = seg.length / 7;
      for (const r of e.rings) for (let i = 1; i < r.length; i++){ if (edge(r[i - 1], r[i])) continue; const a = vec(...r[i - 1]), b = vec(...r[i]); seg.push(a[0], a[1], a[2], b[0], b[1], b[2], e.i); fs.push(r[i - 1][0] * D2R, mil(r[i - 1][1]), r[i][0] * D2R, mil(r[i][1]), e.i); }
      e.s1 = seg.length / 7; e.g = name; }
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(seg), gl.STATIC_DRAW);
    B[name] = { fill: pos.length ? vao([[new Float32Array(pos), 3], [new Float32Array(id), 1]]) : null, nf: pos.length / 3, buf, line: vao([[null, 3, 1, 28, 0, buf], [null, 3, 1, 28, 12, buf], [null, 1, 1, 28, 24, buf]]), nl: seg.length / 7, dati: [new Float32Array(fp), new Float32Array(fi), new Float32Array(fs)], ms: performance.now() - n0 };
    dirty = true;
  }

  /* i disegni della carta in 2D vanno alla scheda grafica solo la prima volta che servono */
  function piatto(b){ if (b.flat) return b.flat; const [p, i, s] = b.dati, buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, s, gl.STATIC_DRAW); b.dati = null;
    return b.flat = { fill: p.length ? vao([[p, 2], [i, 1]]) : null, nf: p.length / 2, buf, line: vao([[null, 2, 1, 20, 0, buf], [null, 2, 1, 20, 8, buf], [null, 1, 1, 20, 16, buf]]), nl: s.length / 5 }; }
  const grp = g => cam.flat ? piatto(B[g]) : B[g];

  /* ---------- colori (tavolozza: una riga per i riempimenti, una per i bordi, una per gli spessori), con passaggio morbido ---------- */
  let cur = null, want = null, NP = 1024, fadeT = 0;
  function style(k, fill, line, w, now){ const i = IDX[k]; if (i == null) return; const put = (a, off, c) => { a[off] = c[0]; a[off + 1] = c[1]; a[off + 2] = c[2]; a[off + 3] = c[3]; };
    put(want, i * 4, fill); put(want, (NP + i) * 4, line); put(want, (2 * NP + i) * 4, [w * 31.875, 0, 0, 255]); if (now) for (const o of [i, NP + i, 2 * NP + i]) for (let j = 0; j < 4; j++) cur[o * 4 + j] = want[o * 4 + j];
    fadeT = 1; ask(); }
  function fade(){ if (!fadeT) return; let left = 0; for (let i = 0; i < cur.length; i += 4){ if (cur[i + 3] < .5 && want[i + 3] > 0){ cur[i] = want[i]; cur[i + 1] = want[i + 1]; cur[i + 2] = want[i + 2]; } const same = want[i + 3] < .5;
      for (let j = same ? 3 : 0; j < 4; j++){ const d = want[i + j] - cur[i + j]; if (Math.abs(d) > .6){ cur[i + j] += d * .24; left = 1; } else cur[i + j] = want[i + j]; } }
    for (let i = 0; i < cur.length; i++) pal[i] = cur[i]; gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, palTex); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, NP, 3, gl.RGBA, gl.UNSIGNED_BYTE, pal); fadeT = left; }

  function init(canvas){
    cv = canvas; gl = cv.getContext("webgl2", { antialias: true, alpha: false, stencil: true, powerPreference: "high-performance" }); if (!gl) return false;
    cv.addEventListener("webglcontextlost", e => { e.preventDefault(); }); cv.addEventListener("webglcontextrestored", () => location.reload());
    P.g = prog(VS_Q, FS_G); P.f = prog(VS_F, FS_F); P.l = prog(VS_L, FS_L); P.g2 = prog(VS_Q, FS_G2); P.f2 = prog(VS_F2, FS_F); P.l2 = prog(VS_L2, FS_L); B.q = gl.createVertexArray();
    pal = new Uint8Array(NP * 12); cur = new Float32Array(NP * 12); want = new Float32Array(NP * 12);
    palTex = gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, palTex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, NP, 3, 0, gl.RGBA, gl.UNSIGNED_BYTE, pal);
    for (const [a, b] of [[gl.TEXTURE_MIN_FILTER, gl.NEAREST], [gl.TEXTURE_MAG_FILTER, gl.NEAREST], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, a, b);
    tex = gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, 1, 1, 0, gl.RGB, gl.UNSIGNED_BYTE, new Uint8Array([27, 76, 134]));
    resize(); return true;
  }
  function photo(img){ gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);
    let src = img; const mx = gl.getParameter(gl.MAX_TEXTURE_SIZE); if (img.naturalWidth > mx){ src = document.createElement("canvas"); src.width = mx; src.height = mx / 2; src.getContext("2d").drawImage(img, 0, 0, mx, mx / 2); }
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, src); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const x = gl.getExtension("EXT_texture_filter_anisotropic"); if (x) gl.texParameterf(gl.TEXTURE_2D, x.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
    texOn = 1; ask(); }
  function resize(){ W = innerWidth; H = innerHeight; dpr = Math.min(devicePixelRatio || 1, 2); F = 1.55 * Math.max(W, H, 600); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cam = camera(); ask(); }

  /* ---------- disegno ---------- */
  function ask(){ dirty = true; if (!raf) raf = requestAnimationFrame(frame); }
  function use(p){ gl.useProgram(p.p); const u = p.u; gl.uniform3fv(u.uE, cam.e); gl.uniform3fv(u.uR, cam.r); gl.uniform3fv(u.uU, cam.u); gl.uniform3fv(u.uN, cam.n); gl.uniform2f(u.uC, cam.cx, cam.cy); gl.uniform2f(u.uS, W, H); gl.uniform1f(u.uF, cam.flat ? cam.k : F);
    if (u.uT) gl.uniform1i(u.uT, 0); if (u.uPal) gl.uniform1i(u.uPal, 1); if (u.uDpr) gl.uniform1f(u.uDpr, dpr); return u; }
  let satK = 0; const show = { terra: true, acqua: false, laghi: true, fiumi: true };
  /* in 2D la carta è una sola, da bordo a bordo: i due pezzi si disegnano qui, il ritaglio è in frame */
  function copie(u, fn){ if (!cam.flat) return fn(); const a = Math.floor((cam.X - cam.cx / cam.k + Math.PI) / TAU), b = Math.floor((cam.X + (W - cam.cx) / cam.k + Math.PI) / TAU); for (let n = a; n <= b; n++){ gl.uniform3f(u.uE, n * TAU - cam.X, cam.Y, 0); fn(); } }
  function frame(now){
    raf = 0; const more = onFrame ? onFrame(now) : false; const live = opt.pulse && now - opt.pulse.t < 9000; if (!dirty && !more && !live) return; dirty = false; cam = camera();
    fade(); const goal = opt.sat && texOn ? 1 : 0; satK += (goal - satK) * .14; if (Math.abs(goal - satK) < .01) satK = goal;
    gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.BLEND); gl.disable(gl.STENCIL_TEST); gl.disable(gl.DEPTH_TEST); gl.clearStencil(0); gl.clear(gl.STENCIL_BUFFER_BIT);
    const fl = cam.flat; let u = use(fl ? P.g2 : P.g); gl.uniform1f(u.uSat, satK); gl.uniform1f(u.uK, V.k); gl.uniform1f(u.uGrat, satK > .5 ? .045 : .035); gl.bindVertexArray(B.q); gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    if (fl){ const x0 = Math.max(0, Math.round((cam.cx + cam.k * (OV - cam.X)) * dpr)), x1 = Math.min(cv.width, Math.round((cam.cx + cam.k * (OV + TAU - cam.X)) * dpr)); gl.enable(gl.SCISSOR_TEST); gl.scissor(x0, 0, Math.max(0, x1 - x0), cv.height); }
    u = use(fl ? P.f2 : P.f); for (const g of ["terra", "regioni", "acqua", "laghi"]) if (show[g] && B[g] && B[g].fill){ /* ogni punto della terraferma si colora una volta sola: i triangoli sottili possono accavallarsi */
      if (g !== "acqua" && g !== "laghi"){ gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.NOTEQUAL, g === "terra" ? 2 : 3, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.REPLACE); }
      const b = grp(g); gl.bindVertexArray(b.fill); copie(u, () => gl.drawArrays(gl.TRIANGLES, 0, b.nf)); gl.disable(gl.STENCIL_TEST); }
    u = use(fl ? P.l2 : P.l); gl.uniform4f(u.uCol, 0, 0, 0, 0);
    for (const g of ["acqua", "laghi", "terra", "regioni", "fiumi"]) if (show[g] && B[g]){ const b = grp(g); gl.bindVertexArray(b.line); copie(u, () => gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, b.nl)); }
    /* contorno luminoso di quella chiesta, scelta o giusta */
    if (opt.pulse){ const a = live ? .5 + .5 * Math.cos((now - opt.pulse.t) / 330) : .5; gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.NOTEQUAL, 1, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.REPLACE);
      for (const [w, al] of [[2.6, .95], [6, .2 + .22 * a], [11 + a * 3, .08 + .12 * a]]) for (const k of opt.pulse.keys) range(k, u, [...opt.pulse.col, al], w * (opt.pulse.thin ? .85 : 1)); gl.disable(gl.STENCIL_TEST); }
    gl.bindVertexArray(null); gl.disable(gl.SCISSOR_TEST);
    if (api.after) api.after(now);
    if (more || fadeT || satK !== goal || live) ask();
  }
  let rv = {}; /* disegna solo i bordi di un elemento */
  function range(k, u, col, w){ const e = ENT[IDX[k]]; if (!e || !B[e.g] || e.s1 === e.s0) return; gl.uniform4f(u.uCol, ...col); gl.uniform1f(u.uWid, w);
    const fl = cam.flat, id = (fl ? "2" : "3") + k;
    if (!rv[id]){ const b = grp(e.g).buf, n = fl ? 2 : 3, t = n * 8 + 4, o = e.s0 * t; rv[id] = vao([[null, n, 1, t, o, b], [null, n, 1, t, o + n * 4, b], [null, 1, 1, t, o + n * 8, b]]); }
    gl.bindVertexArray(rv[id]); copie(u, () => gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, e.s1 - e.s0)); }

  const api = { V, mil, limy, YM, OV: OV * R2D, giro: l => giro(l * D2R) * R2D, vec, project, proj3, unproject, camera, kOfR, rOfK, init, photo, resize, add, build, style, ask, inside, area, opt, show, ENT, IDX, B, get cam(){ return cam; }, get F(){ return F; }, set onFrame(f){ onFrame = f; }, after: null, sync(){ cam = camera(); } };
  return api;
})();
