// Cochrane short rig: RicksClips-style cast (big round white heads, thick ink, dot eyes, solid outfits)
// with a full face rig: eyelids (blinks, squints), pupils (darts), two-part brows, viseme mouths.
// Card space: x -100..100, y -5..195 (cm). Characters face LEFT (-x); mirroring happens on the Blender card.
import { JSDOM } from 'jsdom';
const dom = new JSDOM('<!DOCTYPE html><body></body>');
globalThis.window = dom.window; globalThis.document = dom.window.document; globalThis.self = dom.window;
export const THREE = await import('three');
const { SVGRenderer } = await import('three/addons/renderers/SVGRenderer.js');
const { Resvg } = await import('@resvg/resvg-js');

export const SIZE = +(process.env.CARD_SIZE || 1400); const PX = SIZE / 200;
const INK = 0x16120f;
export const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
export const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
const V = (x, y) => new THREE.Vector2(x, y);
export const circ = (cx, cy, r, n = 40, sy = 1) => Array.from({ length: n }, (_, i) => [cx + Math.cos(i / n * 6.2832) * r, cy + Math.sin(i / n * 6.2832) * r * sy]);
export function fill(g, pts, color, z, ow = 1.2, smooth = true) {
  let p = pts.map(q => V(q[0], q[1])); if (smooth) p = new THREE.SplineCurve([...p, p[0]]).getPoints(p.length * 8);
  const m = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(p)), new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide })); m.position.z = z; g.add(m);
  if (ow) line(g, [...p.map(q => [q.x, q.y]), [p[0].x, p[0].y]], z + 0.003, ow, INK, false);
}
export function line(g, pts, z, wcm = 3.0, color = INK, smooth = true) {
  let p = pts.map(q => V(q[0], q[1])); if (smooth && p.length > 2) p = new THREE.SplineCurve(p).getPoints(p.length * 8);
  g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(p.map(q => new THREE.Vector3(q.x, q.y, z))), new THREE.LineBasicMaterial({ color, linewidth: wcm * PX })));
}
function limb(g, pts, z, w, color) { line(g, pts, z, w + 2.4, INK, false); line(g, pts, z + 0.004, w, color, false); }
export function ik(a, b, l1, l2, s) {
  const dx = b[0] - a[0], dy = b[1] - a[1]; const d = Math.max(0.5, Math.min(Math.hypot(dx, dy), l1 + l2 - 0.05));
  const ang = Math.atan2(dy, dx), c = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const e = [a[0] + Math.cos(ang + s * c) * l1, a[1] + Math.sin(ang + s * c) * l1];
  const L = Math.hypot(b[0] - e[0], b[1] - e[1]) || 1e-6;
  return [e, [e[0] + (b[0] - e[0]) * l2 / L, e[1] + (b[1] - e[1]) * l2 / L]];
}
const lerp = (a, b, k) => a + (b - a) * k;

// ------------------------------------------------------------------ legs / locomotion
// Walk built on the classic keys: contact -> down (lowest, just after contact) -> passing -> up (highest, push off).
function legs(P) {
  const t = P.t, mode = P.loco ?? 'stand', HIPY = P.hipY ?? 76, LT = 37, LS = 37;
  let hipx = 0, hipy = HIPY, F = [[-6, 0, 0], [7, 0, 0]], bob = 0, twist = 0, p = 0;
  if (mode === 'walk') {
    const W = clamp(P.walkW ?? 1, 0, 1);                    // 0 -> standing, 1 -> full walk (eases starts and stops)
    const st = 0.6, v = Math.max(1, P.vcard ?? 70);
    const f = Math.max(P.cadence ?? 0.95, v * st / 44);     // cycles per second, raised if the stride would split the legs
    const L = v * st / f;                                   // planted foot sweeps exactly the card speed -> no sliding
    p = P.wphase ?? ((t * f) % 1);
    F = [0, 0.5].map(o => {
      const q = (p + o) % 1;
      if (q < st) { const u = q / st; return [lerp(-6 + 13 * o, -L / 2 + L * u, W), 0, W * (u < 0.12 ? 0.45 * (1 - u / 0.12) : (u > 0.72 ? -(u - 0.72) * 1.9 : 0))]; }
      const u = (q - st) / (1 - st), e = 0.5 - 0.5 * Math.cos(Math.PI * u);
      return [lerp(-6 + 13 * o, L / 2 - L * e, W), W * (12 * Math.sin(Math.PI * u) + (u < 0.3 ? u * 10 : 0)), W * (u < 0.25 ? -0.6 * (1 - u / 0.25) : (u > 0.75 ? 0.25 * (u - 0.75) / 0.25 : 0.12))];
    });
    // down pose a little after each contact (p=0 and p=0.5), up pose before the next contact
    bob = W * (-Math.cos(4 * Math.PI * (p - 0.09)) * 2.6); hipy = HIPY - 2.5 * W + bob; twist = W * Math.sin(2 * Math.PI * p);
    hipx = W * 1.2 * Math.sin(2 * Math.PI * p);
    // blend in the standing idle as the walk fades, so starting and stopping never pops
    const s0 = Math.sin(t * 1.1 + (P.seed ?? 0)) * (P.idle ?? 1);
    hipx += (1 - W) * s0 * 1.6; hipy += (1 - W) * (-1 + Math.sin(t * 2.3) * 0.45 - Math.abs(s0) * 0.5 + 2.5 * W);
  } else if (mode === 'sit') { hipy = P.seatY ?? 46; F = [[-30, 0, 0], [-24, 0, 0]]; }
  else {
    const s = Math.sin(t * 1.1 + (P.seed ?? 0)) * (P.idle ?? 1);    // slow weight shift
    hipx = s * 1.6; F = [[-6, 0, 0], [7, 0, 0]]; hipy = HIPY - 1 + Math.sin(t * 2.3) * 0.45 - Math.abs(s) * 0.5;
  }
  hipy -= (P.crouch ?? 0) * 14;
  return { hip: [hipx, hipy], F, bob, twist, p, LT, LS };
}

// ------------------------------------------------------------------ character
export function character(P) {
  const root = new THREE.Group(), g = new THREE.Group(); root.add(g);
  root.scale.x = P.flip ?? 1;          // 1 = faces left (as drawn), -1 = faces right; values between squash the turn
  const t = P.t, O = P.outfit, skin = 0xfbf9f4;
  const L = legs(P);
  const lean = (P.lean ?? 0) + (P.loco === 'walk' ? 3 * (P.walkW ?? 1) : 0), la = lean * Math.PI / 180;
  const hip = [L.hip[0], L.hip[1]], sp = O.spine ?? 44;
  const breath = Math.sin(t * 2.2 + (P.seed ?? 0)) * 0.6;
  const neck = [hip[0] - Math.sin(la) * sp, hip[1] + Math.cos(la) * sp + breath * 0.5];
  const skirt = O.type === 'dress' || O.type === 'maid';
  // ---- legs (back leg first)
  for (const [i, z, back] of [[1, -1.2, true], [0, -0.9, false]]) {
    const f = L.F[i], hx = hip[0] + (i ? 3 : -3);
    const foot = [hip[0] + f[0], f[1]];
    const shoe = back ? 0x100c0a : (O.shoes ?? 0x1e1712);
    if (!skirt) {
      const kneeP = P.loco === 'sit' ? [hx - 28, hip[1] + 2] : ik([hx, hip[1]], foot, L.LT, L.LS, -1)[0];
      limb(g, [[hx, hip[1] + 4], kneeP, foot], z, 6.4, back ? (O.trousersSh ?? 0x1c1c22) : (O.trousers ?? 0x2a2a30));
    }
    const a = f[2] || 0, ca = Math.cos(a), sa = Math.sin(a);
    const sh = [[3, 3.3], [-8.5, 3.0], [-10.5, -0.5], [3.5, -1.1]].map(([x, y]) => [foot[0] + x * ca - y * sa, foot[1] + 1.4 + x * sa + y * ca]);
    if (!skirt || f[1] < 9) fill(g, sh, shoe, skirt ? -1.5 + (back ? 0 : 0.1) : z + 0.01, 1.4);
  }
  // ---- arms: hand targets relative to the shoulders, blended upstream (no pose pops)
  const shY = neck[1] - 6.5, shB = [neck[0] + 7 + (P.loco === 'walk' ? -L.twist * 1.5 : 0), shY], shF = [neck[0] - 6 + (P.loco === 'walk' ? L.twist * 1.5 : 0), shY];
  const AL1 = 21, AL2 = 20, H = P.hands ?? { B: [4, -38, 1], F: [-3, -38, 1] };
  const arm = (s, h) => { const [e, hh] = ik(s, [s[0] + h[0], s[1] + h[1]], AL1, AL2, h[2] ?? 1); return [s, e, hh]; };
  const aB = arm(shB, H.B), aF = arm(shF, H.F);
  const sleeve = O.sleeve ?? O.top, sleeveSh = O.sleeveSh ?? O.topSh;
  const drawArm = (a, z, col, front) => {
    if (O.puff) fill(g, circ(a[0][0] + (front ? -1 : 1), a[0][1] - 2, 6.5, 18, 1.15), col, z - 0.002, 1.4);   // puffed sleeve head
    limb(g, a, z, O.armW ?? 5.6, col);
    if (O.cuff) line(g, [[lerp(a[1][0], a[2][0], 0.78), lerp(a[1][1], a[2][1], 0.78)], [lerp(a[1][0], a[2][0], 0.88), lerp(a[1][1], a[2][1], 0.88)]], z + 0.006, 6.2, O.cuff, false);
    if (O.bare) { const k = 0.35; limb(g, [[lerp(a[1][0], a[2][0], k), lerp(a[1][1], a[2][1], k)], a[2]], z + 0.007, 4.6, skin); }
    fill(g, circ(a[2][0], a[2][1], 3.5, 16), skin, z + 0.01, 1.2);
  };
  drawArm(aB, -0.6, sleeveSh, false);
  // ---- body
  body(g, P, O, hip, neck, L);
  // ---- props held in the front hand
  props(g, P, aB, aF);
  drawArm(aF, 0.6, sleeve, true);
  if (P.propFront) props(g, { ...P, prop: P.propFront }, aB, aF, 0.7);
  head(g, P, neck);
  return root;
}

function body(g, P, O, hip, neck, L) {
  const t = P.t, hx = hip[0], nx = neck[0], ny = neck[1], wide = O.bodyW ?? 1;
  const bx = yy => hx + (nx - hx) * (yy - hip[1]) / (ny - hip[1]);
  const swing = P.sway ?? 0;                                 // secondary motion (lags the body, computed upstream)
  if (O.type === 'dress' || O.type === 'maid') {
    const waistY = hip[1] + 14, wy = waistY, ww = 11 * wide;
    // skirt: bell to the floor, bustle at the back (+x), hem swings with a lag
    const hemL = -34 * wide + swing * 6 + (L.F[0][0] < -5 && L.F[0][1] > 0 ? -2 : 0), hemR = 30 * wide + swing * 5;
    const bust = O.bustle ?? 1;
    const sk = [[bx(wy) - ww, wy], [bx(wy) - ww - 6, wy - 22], [hx + hemL + 3, 10], [hx + hemL, 1.5], [hx - 10 + swing * 5, -0.5 + Math.abs(swing) * 0.8], [hx + 10 + swing * 4, -0.5],
      [hx + hemR, 1.5], [hx + hemR + 2 + bust * 4, 16], [bx(wy) + ww + 13 * bust, wy - 14], [bx(wy) + ww + 4 * bust, wy - 2], [bx(wy) + ww, wy]];
    fill(g, sk, O.skirt, -0.2, 1.8);
    fill(g, [[bx(wy) + 4, wy - 2], [bx(wy) + ww + 4 * bust, wy - 2], [bx(wy) + ww + 13 * bust, wy - 14], [hx + hemR + 2 + bust * 4, 16], [hx + hemR, 1.5], [hx + 6 + swing * 4, 0.5], [hx + 2 + swing * 3, 20]], O.skirtSh, -0.19, 0);
    // pleat lines that move with the hem
    for (let k = -2; k <= 2; k++) line(g, [[bx(wy) + k * 3.4, wy - 3], [hx + k * 9 + swing * 4 * (1 + k * 0.1), 6]], -0.18, 0.8, INK, false);
    if (O.trim) line(g, [[hx + hemL + 1.5, 5], [hx - 10 + swing * 5, 3.5 + Math.abs(swing) * 0.8], [hx + 10 + swing * 4, 3.5], [hx + hemR - 0.5, 5]], -0.17, 2.2, O.trim);
    if (O.apron) { fill(g, [[bx(wy) - ww + 1, wy - 1], [bx(wy) - ww - 7, 18], [hx - 18 + swing * 5, 9], [hx + 2 + swing * 4, 9], [bx(wy) + 5, 18], [bx(wy) + 2, wy - 1]], O.apron, -0.15, 1.4);
      line(g, [[bx(wy) - ww - 3, 24], [hx - 14 + swing * 5, 13]], -0.14, 0.6, 0x9a958c); }
    // bodice
    const bod = [[nx - 8 * wide, ny + 1], [bx(ny - 9) - 12.5 * wide, ny - 9], [bx(wy + 6) - ww - 1, wy + 6], [bx(wy) - ww + 1, wy - 3], [bx(wy) + 3, wy - 6], [bx(wy) + ww, wy - 2], [bx(wy + 6) + ww + 1, wy + 6], [bx(ny - 9) + 12 * wide, ny - 9], [nx + 8 * wide, ny + 1], [nx, ny + 3]];
    fill(g, bod, O.top, 0, 1.8);
    fill(g, [[nx + 3, ny], [bx(ny - 9) + 11 * wide, ny - 9], [bx(wy + 6) + ww, wy + 6], [bx(wy) + ww - 1, wy - 1], [bx(wy) + 5, wy - 3], [bx(wy + 10) + 4, wy + 10]], O.topSh, 0.01, 0);
    if (O.bib) fill(g, [[nx - 7, ny - 6], [nx + 5, ny - 6], [bx(wy) + 4, wy - 3], [bx(wy) - 8, wy - 2]], O.bib, 0.02, 1.0);
    for (let k = 0; k < 4; k++) { const yy = ny - 8 - k * 7; fill(g, circ(bx(yy) - 2, yy, 1.1, 8), O.buttons ?? 0xd8c690, 0.03, 0.4); }
    // high collar + brooch
    fill(g, [[nx - 6, ny - 1], [nx - 6.5, ny + 6], [nx + 6.5, ny + 6], [nx + 6, ny - 1]], O.collar ?? 0xefe6d2, 0.9, 1.1, false);
    if (O.brooch) { fill(g, circ(nx - 1, ny - 2.5, 2.2, 12), O.brooch, 0.91, 0.8); fill(g, circ(nx - 1.6, ny - 1.9, 0.7, 8), 0xfff2c8, 0.92, 0); }
    for (let k = 0; k < 5; k++) line(g, [[nx - 5 + k * 2.5, ny + 5.8], [nx - 4.6 + k * 2.5, ny + 4.2]], 0.93, 0.5, 0xb8ad94, false);
  } else {
    // coat / jacket / shirt + waistcoat
    const hem = O.hem ?? 64, sway = Math.sin(t * 5.2 + 0.4) * (P.loco === 'walk' ? 2.2 : 0.4) + swing * 3;
    const hemY = hip[1] - (76 - hem);
    const bd = [[nx - 11 * wide, ny + 1], [bx(ny - 10) - 16 * wide, ny - 10], [bx(hip[1] + 12) - 17 * wide, hip[1] + 12], [hx - 19 * wide + sway, hemY + 1],
      [hx - 4 + sway * 0.8, hemY - 1.5], [hx + 12 * wide + sway * 0.6, hemY], [hx + 18 * wide + sway * 0.6, hemY + 2], [bx(hip[1] + 12) + 16 * wide, hip[1] + 12], [bx(ny - 10) + 15 * wide, ny - 10], [nx + 11 * wide, ny + 1], [nx, ny + 3]];
    fill(g, bd, O.top, 0, 1.8);
    fill(g, [[nx + 4, ny], [bx(ny - 10) + 14 * wide, ny - 10], [bx(hip[1] + 12) + 15 * wide, hip[1] + 12], [hx + 17 * wide + sway * 0.6, hemY + 3], [hx + 8 + sway * 0.6, hemY + 1.5], [bx(hip[1] + 20) + 6, hip[1] + 20]], O.topSh, 0.02, 0);
    if (O.vest) fill(g, [[nx - 6, ny - 3], [bx(ny - 10) - 12 * wide, ny - 10], [bx(hip[1] + 8) - 13 * wide, hip[1] + 6], [bx(hip[1] + 8) + 2, hip[1] + 3], [bx(hip[1] + 8) + 12 * wide, hip[1] + 6], [bx(ny - 10) + 11 * wide, ny - 10], [nx + 6, ny - 3]], O.vest, 0.03, 1.4);
    if (O.suspenders) for (const s of [-6, 5]) line(g, [[nx + s, ny - 1], [bx(hip[1] + 10) + s * 1.2, hip[1] + 8]], 0.04, 1.8, O.suspenders, false);
    if (O.double) for (let k = 0; k < 3; k++) for (const s of [-5, 3]) { const yy = ny - 12 - k * 9; fill(g, circ(bx(yy) + s, yy, 1.3, 10), O.buttons ?? 0xdedad0, 0.05, 0.5); }
    else for (let k = 0; k < 3; k++) { const yy = ny - 12 - k * 10; fill(g, circ(bx(yy) + 1.5, yy, 1.3, 10), O.buttons ?? 0x3a2c20, 0.05, 0.4); }
    let sd = P.seed ?? 29; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 22; i++) { const yy = hemY + 4 + rnd() * (ny - hemY - 8); const x = bx(yy) - 13 * wide + rnd() * 26 * wide; line(g, [[x, yy], [x + 0.6, yy - 1.8]], 0.06, 0.45, 0x000000, false); }
    fill(g, [[nx - 8, ny + 1], [nx, ny - 6], [nx + 8, ny + 1], [nx, ny + 3]], O.collar ?? 0xe9e3d3, 0.07, 1.0);
    if (O.tie) fill(g, [[nx - 1.6, ny - 2], [nx + 1.6, ny - 2], [bx(ny - 15) + 2.2, ny - 15], [bx(ny - 18), ny - 18], [bx(ny - 15) - 2.2, ny - 15]], O.tie, 0.08, 0.8);
    if (O.scarf) fill(g, [[nx - 7, ny + 1], [nx + 7, ny + 1], [nx + 5, ny - 4], [nx - 6, ny - 4]], O.scarf, 0.09, 0.9, false);
  }
}

function props(g, P, aB, aF, z = 0.62) {
  const pr = P.prop; if (!pr) return;
  const h = aF[2], hb = aB[2], c = [(h[0] + hb[0]) / 2, (h[1] + hb[1]) / 2];
  const plate = (x, y, r, chip, shine) => {
    fill(g, circ(x, y, r, 40, 0.42), 0xf6f3ec, z, 1.4); fill(g, circ(x, y + 0.2, r * 0.72, 32, 0.42), 0xffffff, z + 0.005, 0);
    line(g, circ(x, y, r * 0.86, 40, 0.42).concat([[x + r * 0.86, y]]), z + 0.006, 1.1, 0x2c5aa8, false);
    for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283; fill(g, circ(x + Math.cos(a) * r * 0.86, y + Math.sin(a) * r * 0.86 * 0.42, 0.9, 6), 0x2c5aa8, z + 0.007, 0); }
    if (chip) fill(g, [[x - r * 0.5, y + r * 0.38], [x - r * 0.3, y + r * 0.28], [x - r * 0.2, y + r * 0.42]], 0x9a8f80, z + 0.008, 0.8, false);
    if (shine) for (let k = 0; k < 3; k++) { const a = shine * 6 + k * 2.1; line(g, [[x + Math.cos(a) * r * 1.2, y + Math.sin(a) * r * 0.6], [x + Math.cos(a) * r * 1.6, y + Math.sin(a) * r * 0.8]], z + 0.01, 1.2, 0xfff6c0, false); }
  };
  if (pr === 'plate') plate(c[0] - 4, c[1] + 2, 10, false);
  if (pr === 'plate_chip') plate(c[0] - 4, c[1] + 2, 10, true);
  if (pr === 'plate_up') plate(h[0] - 2, h[1] + 8, 11, false, (P.t * 2) % 1);
  if (pr === 'cloth') fill(g, [[h[0] - 5, h[1] + 3], [h[0] + 4, h[1] + 4], [h[0] + 5, h[1] - 8], [h[0] - 2, h[1] - 11], [h[0] - 6, h[1] - 6]], 0xe8e2d0, z, 1.1);
  if (pr === 'tape') {   // measuring tape stretched between the hands
    line(g, [hb, h], z, 2.0, 0xe8c84a, false); for (let k = 1; k < 12; k++) { const q = [lerp(hb[0], h[0], k / 12), lerp(hb[1], h[1], k / 12)]; line(g, [[q[0], q[1] + 1], [q[0], q[1] - 0.4]], z + 0.01, 0.5, INK, false); }
    fill(g, circ(hb[0] + 1, hb[1], 3.6, 16), 0x8a5c2a, z + 0.02, 1.1); }
  if (pr === 'wire') {   // a bent wire rack: a few loops between the hands
    const pts = []; for (let k = 0; k <= 24; k++) { const u = k / 24; pts.push([lerp(hb[0], h[0], u), lerp(hb[1], h[1], u) + Math.sin(u * Math.PI * 4 + P.t * 2) * 4 * Math.sin(u * Math.PI)]); }
    line(g, pts, z, 1.0, 0x8a8f96, false); line(g, pts.map(q => [q[0], q[1] + 7]), z, 1.0, 0x8a8f96, false);
    for (let k = 0; k <= 6; k++) line(g, [pts[k * 4], [pts[k * 4][0], pts[k * 4][1] + 7]], z, 0.9, 0x8a8f96, false); }
  if (pr === 'letter') {   // a bill or letter held up in the front hand
    fill(g, [[h[0] - 9, h[1] - 2], [h[0] + 3, h[1] - 3], [h[0] + 4, h[1] + 13], [h[0] - 8, h[1] + 14]], 0xf2ead6, z, 1.1);
    for (let k = 0; k < 4; k++) line(g, [[h[0] - 6.5, h[1] + 10 - k * 3], [h[0] + 1.5 - (k % 2) * 2, h[1] + 9.6 - k * 3]], z + 0.01, 0.5, 0x6a6470, false);
    fill(g, circ(h[0] - 2, h[1] + 1.5, 1.6, 10), 0xa0201c, z + 0.02, 0.4); }
  if (pr === 'pencil') { limb(g, [[h[0] - 1, h[1] - 1], [h[0] - 9, h[1] + 5]], z, 1.0, 0xd8a43a); }
}

// ------------------------------------------------------------------ head + face
const MOUTH = { REST: [0, 0, 0], MBP: [0, 0, 0], A: [1, 0.2, 1], E: [0.62, 0.85, 1], O: [0.75, -0.75, 0], U: [0.35, -1, 0], T: [0.38, 0.45, 1], K: [0.48, 0.15, 0],
  SH: [0.38, -0.35, 1], R: [0.36, -0.5, 0], FV: [0.18, 0.3, 1] };
export { MOUTH };
function head(g, P, neck) {
  const t = P.t, O = P.outfit, R = O.headR ?? 23, skin = 0xfbf9f4, skinSh = 0xe1dfe9, F = P.face;
  const turn = clamp(F.look, -1, 1), sq = F.sq ?? 0;
  limb(g, [[neck[0], neck[1] - 2], [neck[0] - 0.5, neck[1] + 7]], -0.1, 3.4, skin);
  const H = new THREE.Group(); H.position.set(neck[0] - 1 + (F.hx ?? 0), neck[1] + 4 + (F.hy ?? 0), 1.0); H.rotation.z = -(F.tilt ?? 0); H.scale.set(1 - sq * 0.1, 1 + sq * 0.12, 1); g.add(H);
  const hy = R - 1, fx = turn * 8.5 + (F.nodX ?? 0), fy = (F.nod ?? 0);   // nod: features slide down a little (head pitch)
  // hair behind the head (bun, long back hair)
  const hair = O.hair;
  if (hair === 'bun') { const bl = F.bunLag ?? 0; fill(H, circ(R * 0.62 - turn * 6 + bl * 2.5, hy + R * 0.78 + bl * 0.6, 8.5, 28), O.hairCol, -0.05, 2.2); line(H, circ(R * 0.62 - turn * 6 + bl * 2.5, hy + R * 0.78 + bl * 0.6, 5, 20).concat([[R * 0.62 - turn * 6 + bl * 2.5 + 5, hy + R * 0.78 + bl * 0.6]]), -0.04, 0.6, 0x000000, false); }
  fill(H, circ(0, hy, R, 72), skin, 0, 3.4, false);
  fill(H, [[R * 0.25, hy - R * 0.96], [R * 0.86, hy - R * 0.5], [R * 0.98, hy + R * 0.05], [R * 0.8, hy + R * 0.55], [R * 0.72, hy + R * 0.05], [R * 0.5, hy - R * 0.6]], skinSh, 0.01, 0, true);
  if (turn < -0.25) fill(H, circ(R - 2 + fx * 0.2, hy - 1, 3.6, 16, 1.2), skin, -0.05, 1.2);
  // hair on top of the head
  if (hair === 'bun' || hair === 'maid') {
    const p = turn * 5;
    fill(H, [[-R * 0.98, hy + 2], [-R * 0.9, hy + R * 0.55], [-R * 0.4, hy + R * 0.97], [R * 0.2, hy + R * 1.03], [R * 0.75, hy + R * 0.72], [R * 0.99, hy + 2], [R * 0.85, hy + 4], [R * 0.55, hy + R * 0.42], [p + 4, hy + R * 0.62], [p - 2, hy + R * 0.5], [-R * 0.5, hy + R * 0.42], [-R * 0.85, hy + 5]], O.hairCol, 0.05, 2.0);
    for (let k = 0; k < 5; k++) line(H, [[p - 2 - k * 4, hy + R * 0.86 - k * 1.2], [-R * 0.6 - k * 0.8, hy + R * 0.3 - k * 2.4]], 0.06, 0.6, 0x000000);
    for (let k = 0; k < 4; k++) line(H, [[p + 3 + k * 4, hy + R * 0.86 - k * 1.5], [R * 0.6 + k * 1.2, hy + R * 0.32 - k * 2.6]], 0.06, 0.6, 0x000000);
  }
  if (hair === 'short') fill(H, [[-R * 0.96, hy + 5], [-R * 0.75, hy + R * 0.72], [0, hy + R * 1.04], [R * 0.75, hy + R * 0.72], [R * 0.97, hy + 6], [R * 0.6, hy + R * 0.5], [turn * 5, hy + R * 0.66], [-R * 0.6, hy + R * 0.45]], O.hairCol, 0.05, 1.8);
  // ---------- eyes: socket fixed, dot (pupil) moves with the gaze, lids cover from above/below
  const wide = F.wide ?? 0, eyeY = hy + 2 + wide * 0.5 - fy;
  const socket = [-7.5, 7.5].map(sx => sx * (1 - Math.abs(turn) * 0.28) + fx);
  const lidT = [F.lidL ?? 0.1, F.lidR ?? 0.1], lidB = [F.lidBL ?? 0, F.lidBR ?? 0];
  for (let i = 0; i < 2; i++) {
    const ex = socket[i], ry = 3.9 + wide * 1.1, rx = 3.0 + wide * 0.8, gx = (F.gx ?? 0) * 1.5, gy = (F.gy ?? 0) * 1.3;
    const top = eyeY + ry, bot = eyeY - ry, lt = clamp(lidT[i], 0, 1), lb = clamp(lidB[i], 0, 1);
    const lidCol = ex > R * 0.42 ? skinSh : skin;
    if (lt > 0.93) {   // closed: a lash curve (happy closed eyes curve up)
      const hp = (F.smile ?? 0) > 0.4; line(H, [[ex - 3.6, eyeY + (hp ? -0.6 : 0.4)], [ex, eyeY + (hp ? 1.6 : -1.0)], [ex + 3.6, eyeY + (hp ? -0.6 : 0.4)]], 0.3, 1.3, INK, false); continue;
    }
    fill(H, circ(ex + gx, eyeY + gy, rx, 22, ry / rx), INK, 0.3, 0);
    fill(H, circ(ex + gx + 1.0, eyeY + gy + 1.5, 0.95, 8), 0xffffff, 0.31, 0);
    if (lt > 0.04) {   // upper lid: skin shape whose lower edge comes down; follows the pupil a little
      const edge = top + 0.6 - lt * (2 * ry + 0.8) + gy * 0.3, w = rx + 1.6;
      fill(H, [[ex - w, top + 2.2], [ex + w, top + 2.2], [ex + w, edge + 0.4], [ex, edge - 0.6], [ex - w, edge + 0.4]], lidCol, 0.32, 0, false);
      line(H, [[ex - w + 0.4, edge + 0.4], [ex, edge - 0.6], [ex + w - 0.4, edge + 0.4]], 0.33, 1.0, INK, false);
    }
    if (lb > 0.04) {   // lower lid: rises in a smile or squint, curved up
      const edge = bot - 0.6 + lb * (ry * 1.25), w = rx + 1.6;
      fill(H, [[ex - w, bot - 2.2], [ex + w, bot - 2.2], [ex + w, edge - 0.6], [ex, edge + 0.6], [ex - w, edge - 0.6]], lidCol, 0.32, 0, false);
      if (lb > 0.25) line(H, [[ex - w + 0.8, edge - 0.6], [ex, edge + 0.6], [ex + w - 0.8, edge - 0.6]], 0.33, 0.7, INK, false);
    }
  }
  // ---------- brows: each side has height and inner/outer tilt (+ang = inner end up: worry/sad, -ang: angry)
  const bb = [F.browL ?? [0, 0], F.browR ?? [0, 0]];
  for (let i = 0; i < 2; i++) {
    const ex = socket[i], [by, ang] = bb[i], inner = i === 0 ? 1 : -1;   // left eye's inner end is +x
    const base = eyeY + 6.8 + wide * 1.8 + by;
    const xi = ex + inner * 3.4, xo = ex - inner * 4.6, yi = base + ang * 1.2, yo = base - ang * 0.35, ym = (yi + yo) / 2 + 0.9 - Math.abs(ang) * 0.15;
    fill(H, [[xo, yo], [ex, ym], [xi, yi], [xi, yi + 1.9], [ex, ym + 2.3], [xo, yo + 1.0]], INK, 0.35, 0, true);
  }
  // ---------- mouth (viseme + emotion)
  const mx = fx * 0.9, my = hy - 10.2 - fy * 0.6;
  if (O.moustache) { /* drawn after mouth */ }
  const op = clamp(F.open ?? 0, 0, 1.2), wd = F.mwide ?? 0, sm = F.smile ?? 0, teeth = F.teeth ?? 0, press = F.press ?? 0;
  const W = 4.4 * (1 + 0.38 * wd) + Math.max(0, sm) * 1.2, Hm = op * 8.2, cu = sm * 2.4;
  if (Hm < 0.9) {
    // closed: a line bent by the emotion; pressed lips are thicker with a small chin crease
    const pts = []; for (let k = 0; k <= 10; k++) { const u = k / 10 * 2 - 1; pts.push([mx + u * W * (press ? 0.85 : 1), my + cu * u * u - cu * 0.3 + (F.smirk ?? 0) * u * 1.5]); }
    line(H, pts, 0.42, press ? 1.6 : 1.2, INK, false);
    if (press) line(H, [[mx - 1.6, my - 2.6], [mx + 1.6, my - 2.6]], 0.42, 0.6, 0x8a8790, false);
    if (sm > 0.55) for (const s of [-1, 1]) line(H, [[mx + s * (W + 0.4), my + cu * 0.9], [mx + s * (W + 1.4), my + cu * 0.6 - 0.6]], 0.42, 0.7, INK, false);
  } else {
    const top = [], botm = [];
    for (let k = 0; k <= 16; k++) { const u = k / 16 * 2 - 1, s = Math.pow(1 - u * u, 0.75);
      top.push([mx + u * W, my + cu * u * u - cu * 0.3 + Hm * 0.22 * s]); botm.push([mx + u * W, my + cu * u * u - cu * 0.3 - Hm * 0.78 * s]); }
    const poly = [...top, ...botm.slice(1, -1).reverse()];
    fill(H, poly, 0x3b1517, 0.42, 1.15, false);
    if (Hm > 3.2) fill(H, circ(mx, my - Hm * 0.62 - cu * 0.2, W * 0.55, 14, Math.min(0.6, Hm * 0.05)), 0xc4545a, 0.43, 0);
    if (teeth > 0.3) fill(H, [[mx - W * 0.7, my + Hm * 0.18 - cu * 0.3 + cu * 0.45], [mx + W * 0.7, my + Hm * 0.18 - cu * 0.3 + cu * 0.45], [mx + W * 0.6, my + Hm * 0.18 - cu * 0.3 + cu * 0.45 - Math.min(1.8, Hm * 0.25)], [mx - W * 0.6, my + Hm * 0.18 - cu * 0.3 + cu * 0.45 - Math.min(1.8, Hm * 0.25)]], 0xffffff, 0.44, 0, false);
  }
  if (O.moustache) fill(H, [[mx, my + 4.5], [mx - 5, my + 4.3], [mx - 9.5, my + 0.8], [mx - 3, my + 2.4], [mx, my + 3], [mx + 3, my + 2.4], [mx + 9.5, my + 0.8], [mx + 5, my + 4.3]], O.moustache, 0.45, 0.5);
  if ((F.blush ?? 0) > 0.05) for (const s of socket) fill(H, circ(s - 1 + (s > fx ? 2 : -2), eyeY - 6, 3.2, 14, 0.55), 0xf2b8b0, 0.29, 0);
  // hats
  const hc = O.hatColor ?? 0x3a2a1e;
  if (O.hat === 'maid') { fill(H, [[-R * 0.75, hy + R * 0.62], [-R * 0.45, hy + R * 1.02], [R * 0.15, hy + R * 1.1], [R * 0.6, hy + R * 0.92], [R * 0.82, hy + R * 0.6], [0, hy + R * 0.7]], 0xffffff, 0.5, 1.4);
    for (let k = 0; k < 7; k++) fill(H, circ(-R * 0.7 + k * R * 0.25, hy + R * 0.66 + Math.sin(k) * 0.6, 2.0, 8), 0xffffff, 0.51, 0.7); }
  if (O.hat === 'cap') { fill(H, [[-R - 1, hy + 7], [-R + 2, hy + 16], [-6, hy + 23.5], [9, hy + 22.5], [R + 1, hy + 13], [R - 1, hy + 7], [0, hy + 9]], hc, 0.5, 1.6); fill(H, [[-R - 4 + fx, hy + 8.5], [-R - 3 + fx, hy + 6.2], [fx * 0.5 + 6, hy + 6.5], [fx * 0.5 + 7, hy + 9.5]], 0x241810, 0.52, 1.2, false); }
  if (O.hat === 'toque') { fill(H, [[-R * 0.8, hy + R * 0.7], [-R * 1.0, hy + R * 1.6], [-R * 0.5, hy + R * 2.0], [0, hy + R * 1.8], [R * 0.5, hy + R * 2.05], [R * 1.0, hy + R * 1.6], [R * 0.8, hy + R * 0.7]], 0xffffff, 0.5, 1.8); line(H, [[-R * 0.8, hy + R * 0.85], [R * 0.8, hy + R * 0.85]], 0.51, 1.0, 0xb0aaa0); }
  if (O.hat === 'bowler') { fill(H, [[-R - 6, hy + 10], [R + 6, hy + 10], [R + 5, hy + 14], [-R - 5, hy + 14]], hc, 0.52, 1.4, false); fill(H, [[-16, hy + 12], [-15, hy + 25], [-6, hy + 31], [6, hy + 31], [15, hy + 25], [16, hy + 12]], hc, 0.5, 1.6); }
  if (O.hat === 'top') { fill(H, [[-R - 6, hy + 11], [R + 6, hy + 11], [R + 5, hy + 14], [-R - 5, hy + 14]], hc, 0.52, 1.4, false); fill(H, [[-13, hy + 13], [-12, hy + 44], [12, hy + 44], [13, hy + 13]], hc, 0.5, 1.6, false); fill(H, [[-12.6, hy + 15], [12.6, hy + 15], [12.5, hy + 20], [-12.5, hy + 20]], 0x8a1c1c, 0.51, 0, false); }
  if (O.hat === 'lady') { fill(H, [[-R - 8, hy + 12], [R + 8, hy + 12], [R + 6, hy + 16], [-R - 6, hy + 16]], hc, 0.52, 1.4, false); fill(H, [[-14, hy + 15], [-12, hy + 26], [12, hy + 26], [14, hy + 15]], hc, 0.5, 1.4, false); fill(H, circ(8, hy + 27, 5, 16), O.hatFlower ?? 0xd84a6a, 0.53, 1.0); }
}

export function renderPNG(obj) {
  const scene = new THREE.Scene(); scene.add(obj);
  const cam = new THREE.OrthographicCamera(-100, 100, 195, -5, -50, 50); cam.position.z = 10;
  const r = new SVGRenderer(); r.setSize(SIZE, SIZE); r.setClearColor(0x000000, 0); r.render(scene, cam);
  const svg = r.domElement.outerHTML.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
  return new Resvg(svg, { fitTo: { mode: 'width', value: SIZE }, background: 'rgba(0,0,0,0)' }).render().asPng();
}
