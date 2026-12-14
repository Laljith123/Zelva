// v3 cast rig: RicksClips-style. Big round heads, thick ink, dot eyes, outlined limbs, solid outfits.
// Card space: x -100..100, y -5..195 (cm). Character faces LEFT (-x) unless mirror.
import { JSDOM } from 'jsdom';
const dom = new JSDOM('<!DOCTYPE html><body></body>');
globalThis.window = dom.window; globalThis.document = dom.window.document; globalThis.self = dom.window;
export const THREE = await import('three');
const { SVGRenderer } = await import('three/addons/renderers/SVGRenderer.js');
const { Resvg } = await import('@resvg/resvg-js');

export const SIZE = +(process.env.CARD_SIZE || 1400); const PX = SIZE / 200;
const INK = 0x141210;
export const ease = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
const V = (x, y) => new THREE.Vector2(x, y);
const circ = (cx, cy, r, n = 40, sy = 1) => Array.from({ length: n }, (_, i) => [cx + Math.cos(i / n * 6.2832) * r, cy + Math.sin(i / n * 6.2832) * r * sy]);
function fill(g, pts, color, z, ow = 1.2, smooth = true) {
  let p = pts.map(q => V(q[0], q[1])); if (smooth) p = new THREE.SplineCurve([...p, p[0]]).getPoints(p.length * 8);
  const m = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(p)), new THREE.MeshBasicMaterial({ color })); m.position.z = z; g.add(m);
  if (ow) line(g, [...p.map(q => [q.x, q.y]), [p[0].x, p[0].y]], z + 0.003, ow, INK, false);
}
function line(g, pts, z, wcm = 3.0, color = INK, smooth = true) {
  let p = pts.map(q => V(q[0], q[1])); if (smooth && p.length > 2) p = new THREE.SplineCurve(p).getPoints(p.length * 8);
  g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(p.map(q => new THREE.Vector3(q.x, q.y, z))), new THREE.LineBasicMaterial({ color, linewidth: wcm * PX })));
}
// limb with ink outline: ink stroke underneath, colour stroke on top
function limb(g, pts, z, w, color) { line(g, pts, z, w + 2.4, INK, false); line(g, pts, z + 0.004, w, color, false); }
function ik(a, b, l1, l2, s) {
  const dx = b[0] - a[0], dy = b[1] - a[1]; const d = Math.max(0.5, Math.min(Math.hypot(dx, dy), l1 + l2 - 0.05));
  const ang = Math.atan2(dy, dx), c = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))));
  const e = [a[0] + Math.cos(ang + s * c) * l1, a[1] + Math.sin(ang + s * c) * l1];
  const h = [e[0] + (b[0] - e[0]) * l2 / Math.max(1e-6, Math.hypot(b[0] - e[0], b[1] - e[1])), e[1] + (b[1] - e[1]) * l2 / Math.max(1e-6, Math.hypot(b[0] - e[0], b[1] - e[1]))];
  return [e, Math.hypot(dx, dy) > l1 + l2 ? h : b];
}

// ------------------------------------------------------------------ legs
// returns {hip:[x,y], feet:[[x,y,ang],[x,y,ang]], knees sign} for the chosen locomotion
function legs(P) {
  const t = P.t, mode = P.loco ?? 'stand';
  const LT = 37, LS = 37, HIPY = 76;
  let hipx = 0, hipy = HIPY, F = [[-5, 0, 0], [6, 0, 0]], knee = -1, bob = 0, twist = 0;
  if (mode === 'walk' || mode === 'run') {
    const run = mode === 'run';
    const st = run ? 0.38 : 0.58;                          // stance share
    const v = P.vcard ?? (run ? 150 : 70);                // card speed (cm/s): a planted foot must slide back at exactly this speed
    const maxL = run ? 62 : 46;                            // longest stance sweep the legs can reach without splitting
    const f = Math.max(P.cadence ?? (run ? 1.45 : 0.95), v * st / maxL);   // cycles per second (raised if the stride would split the legs)
    const L = v * st / f;                                  // stance sweep (cm) -> no sliding
    const p = ((t + (P.phase ?? 0)) * f) % 1;
    F = [0, 0.5].map(o => {
      const q = (p + o) % 1;
      if (q < st) { const u = q / st; return [-L / 2 + L * u, 0, !run && u < 0.14 ? 0.4 * (1 - u / 0.14) : (u > 0.72 ? -(u - 0.72) * 1.8 : 0)]; }
      const u = (q - st) / (1 - st); const e = 0.5 - 0.5 * Math.cos(Math.PI * u);
      const lift = run ? 26 * Math.sin(Math.PI * Math.min(1, u * 1.15)) + (u < 0.4 ? 14 * Math.sin(Math.PI * u / 0.4) : 0) : 11 * Math.sin(Math.PI * u) + (u < 0.3 ? u * 12 : 0);
      return [L / 2 - L * e, lift, u < 0.25 ? -0.6 * (1 - u / 0.25) : (!run && u > 0.75 ? 0.2 + 0.25 * (u - 0.75) / 0.25 : 0.15)];
    });
    bob = run ? -Math.abs(Math.cos(2 * Math.PI * p)) * 6 + 3 : -Math.cos(4 * Math.PI * p) * 2.4;
    hipy = HIPY - (run ? 8 : 3) + bob - (P.crouch ?? 0) * 12; twist = Math.sin(2 * Math.PI * p);
  } else if (mode === 'front') {                          // walking toward the camera: a real side-view gait, seen from the front
    const f = P.cadence ?? 1.0, p = ((t + (P.phase ?? 0)) * f) % 1;
    const W = Math.max(0, Math.min(1, P.walkW ?? 1)), S = (P.stride ?? 52) * W, st = 0.6, DEP = 0.42;     // stride per cycle (cm), stance share, depth -> screen-y factor
    bob = -Math.cos(4 * Math.PI * p) * 2.4 * W; hipy = HIPY - 1 - 2 * W + bob;
    hipx = -2.4 * W * Math.cos(2 * Math.PI * (p - 0.3));      // pelvis shifts over the planted foot
    F = []; const K = [];
    [0, 0.5].forEach((o, i) => {
      const q = (p + o) % 1; let fx, fy, ang;              // fx: sagittal, + = behind the body (away from camera)
      const Ls = S * st;
      if (q < st) { const u = q / st; fx = -Ls / 2 + Ls * u; fy = 0; ang = u < 0.15 ? 0.5 * (1 - u / 0.15) : (u > 0.8 ? -(u - 0.8) * 2.5 : 0); }
      else { const u = (q - st) / (1 - st), e = 0.5 - 0.5 * Math.cos(Math.PI * u); fx = Ls / 2 - Ls * e; fy = (Math.sin(Math.PI * u) * 19 + (u < 0.35 ? u * 14 : 0)) * W; ang = u < 0.3 ? -0.5 : (u > 0.7 ? 0.5 * (u - 0.7) / 0.3 : 0.1); }
      ang *= W; const side = i ? 1 : -1, tilt = W * (q >= st ? -1.6 : 0.6) * Math.sin(Math.PI * Math.min(1, q < st ? q / st : (q - st) / (1 - st)));
      const hipL = [0, hipy + tilt];
      const [kn] = ik([0, hipL[1]], [fx, fy], LT, LS, -1);  // knee forward (toward camera = -x in the sagittal plane)
      const proj = (x, y) => y + x * DEP;                  // nearer to camera -> lower on screen (camera above)
      const sz = 1 - fx * 0.004;
      F.push([side * 6.5, proj(fx, fy), ang, sz, tilt]);
      const bend = Math.max(0, LT + LS - Math.hypot(fx, fy - hipL[1]));   // how far the knee is folded
      K.push([side * (6.2 + bend * 0.45), proj(kn[0], kn[1]) - bend * 0.15]);
    });
    twist = W * Math.cos(2 * Math.PI * p); knee = 0; return { hip: [hipx, hipy - (P.crouch ?? 0) * 14], F, K, knee, bob, twist, LT, LS, front: true };
  } else if (mode === 'kneel') {
    const k = ease(P.kneelT ?? 1); hipy = HIPY - 36 * k; hipx = 4 * k;
    F = [[-5 - 4 * k, 0, 0], [8 + 30 * k, 0, 0]];
  } else if (mode === 'sit') {
    hipy = P.seatY ?? 46; F = [[-30, 0, 0], [-24, 0, 0]];
  } else { // stand, weight shift
    const s = Math.sin(t * 1.3) * (P.idle ?? 1);
    hipx = s * 1.2; F = [[-6, 0, 0], [7, 0, 0]]; hipy = HIPY - 1 + Math.sin(t * 2.4) * 0.5;
  }
  hipy -= (P.crouch ?? 0) * 14;
  return { hip: [hipx, hipy], F, knee, bob, twist, LT, LS };
}

// ------------------------------------------------------------------ character
export function character(P) {
  const root = new THREE.Group(), g = new THREE.Group(); root.add(g); if (P.offx) g.position.x = P.offx;
  const t = P.t, skin = P.skin ?? 0xfbf9f4, oc = P.outfit ?? 0x6a6f7a, os = P.outfitSh ?? 0x4a4f58;
  const trou = P.trousers ?? 0x2a2a30, shoe = P.shoes ?? 0x1e1712;
  const L = legs(P), shk = P.shake ? Math.sin(t * 53) * P.shake : 0;
  const lean = (P.lean ?? 0) + (P.loco === 'run' ? 10 : P.loco === 'walk' ? 4 : 0);
  const hip = [L.hip[0] + shk, L.hip[1]];
  const sp = P.spine ?? 44;                               // hip -> neck base
  const la = lean * Math.PI / 180;
  const neck = [hip[0] - Math.sin(la) * sp - (L.front ? hip[0] * 0.8 : 0), hip[1] + Math.cos(la) * sp + (L.front ? Math.cos(4 * Math.PI * (((t + (P.phase ?? 0)) * (P.cadence ?? 1)) % 1)) * 0.6 : 0)];
  // ---- legs (back leg first)
  const legOrder = P.loco === 'front' ? [[0, -1.2 + (L.F[0][1] > L.F[1][1] ? 0 : 0.2), false], [1, -1.2 + (L.F[1][1] > L.F[0][1] ? 0 : 0.2), false]].sort((a, b) => a[1] - b[1]) : [[1, -1.2, true], [0, -0.9, false]];
  for (const [i, z, back] of legOrder) {
    if (P.hideLegs) break;
    const f = L.F[i]; const hx = hip[0] + (i ? 3 : -3) * (P.loco === 'front' ? 1.8 : 1);
    let foot = [hip[0] + f[0], f[1]], kneeP;
    if (P.loco === 'sit') { kneeP = [hx - 28, hip[1] + 2]; foot = [kneeP[0] - 2, 2]; }
    else if (P.loco === 'kneel' && i === 0) { const k = ease(P.kneelT ?? 1); kneeP = [hx - 18 * k, Math.max(4, hip[1] - 36 + 30 * (1 - k))]; foot = [kneeP[0] + 0, 2 + 0 * k]; if (k > 0.3) foot = [hx - 18 * k - 2, kneeP[1] - 26 * (1 - k) - 2]; }
    else if (P.loco === 'kneel') { const k = ease(P.kneelT ?? 1); kneeP = [hx - 4 - 2 * k, 4 + 34 * (1 - k)]; foot = [hx + 26 * k, 3]; }
    else if (P.loco === 'front') { foot = [hip[0] + f[0], f[1]]; kneeP = [hip[0] + L.K[i][0], L.K[i][1]]; }
    else { kneeP = ik([hx, hip[1]], foot, L.LT, L.LS, -1)[0]; }
    const col = back ? (P.trousersSh ?? 0x1c1c22) : trou;
    const hipTop = P.loco === 'front' ? [hip[0] + (i ? 5.4 : -5.4), hip[1] + 4 + (f[4] ?? 0)] : [hx, hip[1] + 4];
    limb(g, [hipTop, kneeP, foot], z, 6.2, col);
    // shoe (toe forward = -x), rotated by f[2]
    const a = f[2] || 0, ca = Math.cos(a), sa = Math.sin(a);
    const sh = [[3, 3.5], [-9, 3.2], [-11, -0.6], [3.5, -1.2]].map(([x, y]) => [foot[0] + x * ca - y * sa, foot[1] + 1.4 + x * sa + y * ca]);
    if (P.loco === 'front') { const sz = f[3] ?? 1; fill(g, circ(foot[0], foot[1] + 2.4 * sz, 4.8 * sz, 18, 0.55 + Math.abs(a) * 0.55), shoe, z + 0.01, 1.4); }
    else fill(g, sh, back ? 0x120d0a : shoe, z + 0.01, 1.4);
  }
  // ---- arms
  const shY = neck[1] - 6, shB = [neck[0] + 7, shY], shF = [neck[0] - 6, shY];
  const AL1 = 21, AL2 = 20;
  const sw = (P.loco === 'walk' || P.loco === 'run' || P.loco === 'front') ? L.twist * (P.loco === 'run' ? 1.4 : 1) : 0;
  const pose = P.arms ?? 'swing';
  const T = (s, dx, dy, bend = 1) => { const h = [s[0] + dx, s[1] + dy]; const [e, hh] = ik(s, h, AL1, AL2, bend); return [s, e, hh]; };
  let aB, aF; const A = P.armT ?? 1, br = Math.sin(t * 2.2) * 0.8;
  const breath = br;
  switch (pose) {
    case 'swing': if (L.front) { const a = L.twist; // + : right arm (shB) forward, opposite the left leg
        const fw = (k) => k > 0 ? [-k * 1.5, -37 + k * 7] : [-k * 2.5, -37 - k * 1.5];
        const b = fw(a), c = fw(-a); aB = T(shB, 5 + b[0], b[1], 1); aF = T(shF, -5 - c[0], c[1], -1); break; }
      aB = T(shB, -sw * 14 + 3, -37 + Math.abs(sw) * 3, 1); aF = T(shF, sw * 14 - 2, -37 + Math.abs(sw) * 3, 1); if (P.loco === 'run') { aB = T(shB, -sw * 20 + 6, -20, 1); aF = T(shF, sw * 20 - 6, -20, 1); } break;
    case 'rest': aB = T(shB, 4, -38 + breath, 1); aF = T(shF, -3, -38 + breath, 1); break;
    case 'hips': aB = T(shB, 14, -24, -1); aF = T(shF, -14, -24, 1); break;
    case 'point': aB = T(shB, 3, -37, 1); aF = T(shF, -40 * A + (1 - A) * -3, -4 * A - 37 * (1 - A), 1); break;
    case 'shout': aB = T(shB, 3, -37, 1); aF = T(shF, -16, 8 + Math.sin(t * 9) * 2, 1); break;              // hand cupped / megaphone at mouth
    case 'hold_up': aB = T(shB, 6, -36, 1); aF = T(shF, -30 - 4 * A, -30 + A * 56, 1); break;
    case 'limp': aB = T(shB, 6, -38, 1); aF = T(shF, 2, -38, 1); break;                     // lift something above the head
    case 'present': aB = T(shB, 30, -10 + Math.sin(t * 3) * 3, -1); aF = T(shF, -32, -6 + Math.sin(t * 3 + 1) * 3, 1); break;
    case 'arms_up': aB = T(shB, 16, 34 + Math.sin(t * 8) * 3, -1); aF = T(shF, -16, 34 + Math.sin(t * 8 + 2) * 3, 1); break;
    case 'cheer': aB = T(shB, 12, 36, -1); aF = T(shF, -18, 30 + Math.abs(Math.sin(t * 7)) * 6, 1); break;
    case 'pickaxe': { const ph = (t * (P.swingRate ?? 1.3)) % 1; const s = ph < 0.6 ? ease(ph / 0.6) : 1 - ease((ph - 0.6) / 0.4) * 1.0;
      const hand = [-14 - 18 * (1 - s), -6 + 44 * s]; aF = T(shF, hand[0], hand[1], 1); aB = T(shB, hand[0] - 2, hand[1] - 6, 1); break; }
    case 'cover': aB = T(shB, -4, 12, 1); aF = T(shF, -10, 14, 1); break;                                   // hands over mouth / coughing
    case 'reach': aB = T(shB, -10, -4, 1); aF = T(shF, -42, 2 + Math.sin(t * 6) * 4, 1); break;
    case 'drag': aB = T(shB, 41, -16, -1); aF = T(shF, 39, -18, -1); break;                               // both hands back, gripping a collar
    case 'carry_front': aB = T(shB, -26, -22, 1); aF = T(shF, -30, -18, 1); break;
    case 'tip_hat': aB = T(shB, 4, -38, 1); aF = T(shF, -6 + 2 * A, -36 + 74 * A, 1); break;
    case 'shrug': aB = T(shB, 20, -16 + 12 * A, -1); aF = T(shF, -20, -16 + 12 * A, 1); break;
    case 'facepalm': aB = T(shB, 4, -38, 1); aF = T(shF, -8, 20, 1); break;
    case 'lantern': aB = T(shB, -sw * 14 + 3, -37, 1); aF = T(shF, -20, -24 + Math.sin(t * 9) * 2, 1); break;
    case 'phone': aB = T(shB, -10, -20, 1); aF = T(shF, -6, 16, 1); break;
    case 'gesture': { const g1 = Math.sin(t * 3.1), g2 = Math.sin(t * 4.3 + 1), k = P.gestureAmt ?? 1;
      aB = T(shB, 7 + g2 * 3 * k, -33 + g1 * 3 * k, 1); aF = T(shF, -22 - g1 * 6 * k, -22 + g2 * 9 * k + (P.talk ?? 0) * 6 * k, 1); break; }
    case 'pull_on': aB = T(shB, -4 - 2 * A, -38 + 74 * A, -1); aF = T(shF, -6 + 4 * A, -38 + 74 * A, 1); break;   // both hands up over the head
    case 'tube_show': aB = T(shB, 6, -36 + breath, 1); aF = T(shF, -28 * A - 3 * (1 - A), -10 * A - 38 * (1 - A), 1); break;
    case 'squeeze': { const q = Math.abs(Math.sin(t * 7)) * 3; aB = T(shB, -20 + q, -14, 1); aF = T(shF, -24 - q, -16, 1); break; }
    case 'thumbs': aB = T(shB, 4, -38 + breath, 1); aF = T(shF, -22 * A - 3 * (1 - A), 14 * A - 38 * (1 - A), 1); break;
    default: aB = T(shB, 4, -38, 1); aF = T(shF, -3, -38, 1);
  }
  const sleeve = P.sleeve ?? oc, sleeveSh = P.sleeveSh ?? os;
  const drawArm = (a, z, col) => { limb(g, a, z, 5.6, col); fill(g, circ(a[2][0], a[2][1], 3.6, 16), P.hands ?? skin, z + 0.01, 1.2); };
  drawArm(aB, -0.6, sleeveSh);
  // ---- coat / body
  const by = 0, hx = hip[0], nx = neck[0], ny = neck[1];
  const hem = P.hem ?? 64, sway = Math.sin(t * 5.2 + 0.4) * (P.loco === 'walk' || P.loco === 'run' ? 2.4 : 0.5) + (P.loco === 'run' ? 6 : 0);
  const wide = P.bodyW ?? 1;
  const bx = (yy) => { const k = (yy - hip[1]) / (ny - hip[1]); return hx + (nx - hx) * k; };
  const hemY = hip[1] - (76 - hem);
  const body = [[nx - 11 * wide, ny + 1], [bx(ny - 10) - 17 * wide, ny - 10], [bx(hip[1] + 12) - 18 * wide, hip[1] + 12], [hx - 20 * wide + sway, hemY + 1],
    [hx - 4 + sway * 0.8, hemY - 1.5], [hx + 12 * wide + sway * 0.6, hemY], [hx + 18 * wide + sway * 0.6, hemY + 2], [bx(hip[1] + 12) + 17 * wide, hip[1] + 12], [bx(ny - 10) + 16 * wide, ny - 10], [nx + 11 * wide, ny + 1], [nx, ny + 3]];
  fill(g, body, oc, 0, 1.8);
  fill(g, [[nx + 4, ny], [bx(ny - 10) + 15 * wide, ny - 10], [bx(hip[1] + 12) + 16 * wide, hip[1] + 12], [hx + 17 * wide + sway * 0.6, hemY + 3], [hx + 8 + sway * 0.6, hemY + 1.5], [bx(hip[1] + 20) + 6, hip[1] + 20]], os, 0.02, 0);
  // fold ticks + seam
  line(g, [[nx - 1, ny - 2], [bx(hip[1] + 20) - 1, hip[1] + 20], [hx + sway * 0.8 - 1, hemY]], 0.03, 0.8);
  { let sd = P.seed ?? 29; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 26; i++) { const yy = hemY + 4 + rnd() * (ny - hemY - 8); const x = bx(yy) - 14 * wide + rnd() * 28 * wide; line(g, [[x, yy], [x + 0.6, yy - 1.8]], 0.04, 0.45, 0x000000, false); } }
  if (P.belt) fill(g, [[bx(hip[1] + 8) - 18, hip[1] + 6], [bx(hip[1] + 8) + 17, hip[1] + 6], [bx(hip[1] + 10) + 17, hip[1] + 10], [bx(hip[1] + 10) - 18, hip[1] + 10]], P.belt, 0.05, 0.6, false);
  // collar, tie, buttons, badge, medal
  fill(g, [[nx - 9, ny + 1], [nx, ny - 7], [nx + 9, ny + 1], [nx, ny + 3]], P.collar ?? 0xe9e3d3, 0.06, 1.0);
  if (P.tie) fill(g, [[nx - 1.6, ny - 2], [nx + 1.6, ny - 2], [bx(ny - 16) + 2.4, ny - 16], [bx(ny - 19), ny - 19], [bx(ny - 16) - 2.4, ny - 16]], P.tie, 0.07, 0.8);
  for (let k = 0; k < 3; k++) { const yy = ny - 12 - k * 10; fill(g, circ(bx(yy) + 1.5, yy, 1.4, 10), P.buttons ?? 0x3a2c20, 0.08, 0.4); }
  if (P.badge) fill(g, [[bx(ny - 12) - 11, ny - 10], [bx(ny - 12) - 7, ny - 8], [bx(ny - 12) - 4, ny - 10], [bx(ny - 12) - 5, ny - 15], [bx(ny - 12) - 10, ny - 15]], 0xe0bb4e, 0.09, 0.6, false);
  if (P.medal) { const mx0 = bx(ny - 14) - 9; line(g, [[mx0 - 2, ny - 4], [mx0, ny - 14], [mx0 + 2, ny - 4]], 0.09, 1.0, 0x2c4ea0, false); fill(g, circ(mx0, ny - 17, 3.2, 16), 0xf0c84c, 0.1, 0.7); fill(g, circ(mx0 - 0.8, ny - 16.2, 0.9, 8), 0xfff3c0, 0.11, 0); }
  // ---- props
  const hF = () => aF[2];
  if (P.prop === 'lantern') { const h = hF(); line(g, [[h[0], h[1]], [h[0] + Math.sin(t * 6) * 1.5, h[1] - 6]], 0.62, 0.8); const lx = h[0] + Math.sin(t * 6) * 2.5;
    fill(g, [[lx - 4.5, h[1] - 6], [lx + 4.5, h[1] - 6], [lx + 5.5, h[1] - 18], [lx - 5.5, h[1] - 18]], 0xffd770, 0.63, 1.2, false); fill(g, circ(lx, h[1] - 12, 2.2, 10), 0xfff6d0, 0.64, 0); line(g, [[lx - 6, h[1] - 18.5], [lx + 6, h[1] - 18.5]], 0.645, 1.6); }
  if (P.prop === 'pickaxe') { const h = hF(); const ph = (t * (P.swingRate ?? 1.3)) % 1; const s = ph < 0.6 ? ease(ph / 0.6) : 1 - ease((ph - 0.6) / 0.4);
    const a = -0.9 + s * 2.6; const tip = [h[0] - Math.cos(a) * 30, h[1] + Math.sin(a) * 30];
    limb(g, [[h[0] + Math.cos(a) * 5, h[1] - Math.sin(a) * 5], tip], 0.62, 1.8, 0x8a5c36);
    const n = [Math.sin(a), Math.cos(a)]; fill(g, [[tip[0] - n[0] * 11, tip[1] - n[1] * 11 - 1], [tip[0] + 1.5, tip[1] + 1.5], [tip[0] + n[0] * 11, tip[1] + n[1] * 11 - 1], [tip[0], tip[1] - 2]], 0x6c7078, 0.63, 1.0, false); }
  if (P.prop === 'hood_in_hand') { const h = hF(); const c = [h[0] - 2, h[1] + 14];
    fill(g, circ(c[0], c[1], 15, 40), 0xb99a64, 0.64, 2.2); for (const sx of [-6, 6]) { fill(g, circ(c[0] + sx, c[1] + 2, 4.2, 20), 0x24323a, 0.65, 1.4); fill(g, circ(c[0] + sx + 1.2, c[1] + 3.2, 1.2, 8), 0xbfe3f0, 0.66, 0); }
    for (let k = -2; k <= 2; k++) line(g, [[c[0] + k * 5, c[1] + 13.5], [c[0] + k * 5 + 0.5, c[1] + 10]], 0.66, 0.6);
    limb(g, [[c[0] + 2, c[1] - 14], [c[0] + 8, c[1] - 30], [c[0] + 2, c[1] - 48], [c[0] + 10, c[1] - 62]], 0.6, 2.2, 0x6b563a); }
  if (P.arms === 'thumbs' && (P.armT ?? 1) > 0.6) { const h = aF[2]; fill(g, [[h[0] - 1.6, h[1] + 2], [h[0] + 1.6, h[1] + 2], [h[0] + 1.4, h[1] + 8], [h[0] - 1.4, h[1] + 8]], P.hands ?? skin, 0.62, 1.1, false); }
  if (P.prop === 'megaphone') { const h = hF(); fill(g, [[h[0] + 2, h[1] - 2.5], [h[0] + 2, h[1] + 2.5], [h[0] - 18, h[1] + 9], [h[0] - 18, h[1] - 9]], 0xd8d0c0, 0.64, 1.4, false); fill(g, [[h[0] - 18, h[1] + 9], [h[0] - 20, h[1] + 9.5], [h[0] - 20, h[1] - 9.5], [h[0] - 18, h[1] - 9]], 0x9a9080, 0.645, 1.0, false); }
  if (P.prop === 'cane') { const h = aB[2]; limb(g, [[h[0], h[1] + 4], [h[0] + 6, 2]], -0.55, 1.2, 0x2a1a12); fill(g, circ(h[0], h[1] + 4, 2, 10), 0xe0c060, -0.54, 0.6); }
  if (P.prop === 'phone') { const h = aB[2]; fill(g, [[h[0] - 3, h[1] - 1], [h[0] + 3, h[1] - 1], [h[0] + 2, h[1] + 16], [h[0] - 2, h[1] + 16]], 0x1a1a1a, -0.5, 0.8, false); fill(g, circ(h[0], h[1] + 17, 4, 12, 0.6), 0x1a1a1a, -0.49, 0.8);
    const e = aF[2]; fill(g, circ(e[0], e[1] + 1, 3.2, 12, 1.4), 0x1a1a1a, 0.66, 0.8); }
  if (P.prop === 'paper') { const h = hF(); fill(g, [[h[0] - 14, h[1] - 6], [h[0] + 2, h[1] - 6], [h[0] + 3, h[1] + 16], [h[0] - 13, h[1] + 17]], 0xf2ead2, 0.64, 1.1, false); for (let k = 0; k < 5; k++) line(g, [[h[0] - 11, h[1] + 12 - k * 3.5], [h[0] - 1 - (k % 2) * 3, h[1] + 12 - k * 3.5]], 0.65, 0.5, 0x555555, false); }
  // ---- survivor being dragged (drawn as a limp figure behind the rescuer)
  if (P.dragging) {
    const h = [(aB[2][0] + aF[2][0]) / 2, (aB[2][1] + aF[2][1]) / 2];
    const sc = 0.8, Lb = 122 * sc, th = Math.acos(Math.max(-1, Math.min(1, (h[1] - 4) / Lb))) + Math.sin(t * 6.5) * 0.02;
    const sub = character({ t: t + 0.37, loco: 'stand', idle: 0, arms: 'limp', outfit: P.dragging.outfit ?? 0x7d8089, outfitSh: P.dragging.outfitSh ?? 0x5a5d66, hat: null,
      eyesClosed: true, mouth: 'o', brows: 'sad', seed: 91, look: 0.3, skin: P.dragging.skin, skinSh: P.dragging.skinSh, moustache: P.dragging.moustache });
    sub.rotation.z = th; sub.scale.set(sc, sc, 1); sub.position.set(h[0] + 6 + Lb * Math.sin(th), h[1] - Lb * Math.cos(th), -1.6); g.add(sub);
  }
  drawArm(aF, 0.6, sleeve);
  // ---- head
  if (!P.nohead) head(g, P, neck, aF);
  if (P.prop === 'hood_over') { const c = [(aB[2][0] + aF[2][0]) / 2 - 1, (aB[2][1] + aF[2][1]) / 2 - 6 - (P.armT ?? 1) * 14];
    fill(g, circ(c[0], c[1], 25, 48, 0.85), 0xbb9c66, 1.9, 2.6); fill(g, circ(c[0] - 8, c[1] - 4, 5.8, 24), 0x22303a, 1.91, 1.6); fill(g, circ(c[0] + 8, c[1] - 4, 5.8, 24), 0x22303a, 1.91, 1.6);
    fill(g, circ(c[0], c[1] - 16, 3.4, 14), 0x5e4a30, 1.92, 1.2); for (let k = -3; k <= 3; k++) line(g, [[c[0] + k * 6, c[1] - 22], [c[0] + k * 6 + 0.6, c[1] - 19]], 1.92, 0.6); }
  if (P.hood && !P.noTube) {   // breathing tube: from the valve under the chin down to the floor, ending in the wet sponge
    const R = P.headR ?? 23, turn = Math.max(-1, Math.min(1, P.look ?? -0.6)), v = [neck[0] - 1 + turn * 8.5 * 0.5, neck[1] + 4 + R - 1 - 11 - 3];
    const w = Math.sin(t * 2.6) * 3, held = P.tubeHeld ? aF[2] : null, ex = held ? held[0] + 4 : (P.tubeX ?? (hip[0] - 16));
    const pts = held ? [v, [v[0] - 2 + w * 0.3, v[1] - 16], [(v[0] + held[0]) / 2 + 6, Math.min(v[1], held[1]) - 22], [held[0] + 2, held[1] - 6], [held[0] - 1, held[1] - 1]]
      : [v, [v[0] - 3 + w * 0.3, v[1] - 22], [ex + 10 - w, 44], [ex + 2 + w * 0.5, 14], [ex - 4, 4]];
    limb(g, pts, 0.8, 3.2, 0x6e5a3c); line(g, pts, 0.81, 1.0, 0x9a8158, true);
    const sy = held ? held[1] - 9 : 1, sx = held ? held[0] + 5 : ex, sq = P.arms === 'squeeze' ? Math.abs(Math.sin(t * 7)) * 2.5 : 0;
    fill(g, [[sx - 10 + sq, sy], [sx + 2 - sq, sy], [sx + 3 - sq, sy + 7 + sq * 0.5], [sx - 11 + sq, sy + 7 + sq * 0.5]], 0xd8b84a, 0.82, 1.2, false);   // sponge
    for (let k = 0; k < 4; k++) fill(g, circ(sx - 8 + k * 3, sy + 3 + (k % 2) * 2, 0.8, 8), 0xa88a2a, 0.83, 0);
    if (P.arms === 'squeeze') for (let k = 0; k < 3; k++) { const d = ((t * 2.2 + k * 0.33) % 1); fill(g, circ(sx - 6 + k * 3, sy - 2 - d * 30, 1.1, 8), 0x9ed3ee, 0.84, 0.5); }
  }
  // ---- whole-body actions
  if (P.mirror) root.scale.x = -1;
  return root;
}

function head(g, P, neck, aF) {
  const t = P.t, R = P.headR ?? 23, skin = P.skin ?? 0xfbf9f4;
  const turn = Math.max(-1, Math.min(1, P.look ?? -0.6)), tilt = (P.tilt ?? 0);
  const sq = P.squash ?? 0;                                   // + = stretch tall (surprise), - = squash
  limb(g, [[neck[0], neck[1] - 2], [neck[0] - 0.5, neck[1] + 7]], -0.1, 3.2, skin);
  const H = new THREE.Group(); const cough = P.cough ?? 0;
  H.position.set(neck[0] - 1 + cough * Math.sin(t * 31) * 1.0, neck[1] + 4 - cough * Math.abs(Math.sin(t * 15)) * 2, 1.0); H.rotation.z = -tilt; const inh = (P.inhale ?? 0) * 0.08; H.scale.set(1 - sq * 0.12 + inh, 1 + sq * 0.15 + inh, 1); g.add(H);
  if (P.hood && P.talk != null) H.position.y += P.talk * 1.4;
  const hy = R - 1, fx = turn * 8.5;
  const hood = P.hood;
  const base = hood ? 0xbb9c66 : skin;
  fill(H, circ(0, hy, hood ? R + 2 : R, 72), base, 0, 3.4, false);
  // form shade (light from top-left): crescent on the right/bottom
  fill(H, [[R * 0.25, hy - R * 0.96], [R * 0.86, hy - R * 0.5], [R * 0.98, hy + R * 0.05], [R * 0.8, hy + R * 0.55], [R * 0.72, hy + R * 0.05], [R * 0.5, hy - R * 0.6]], hood ? 0x957a4c : (P.skinSh ?? 0xe2e0ea), 0.01, 0, true);
  if (!hood && P.skin && P.skin !== 0xfbf9f4) fill(H, circ(-R * 0.45, hy + R * 0.45, R * 0.22, 20), P.skinHi ?? 0xffffff, 0.012, 0);
  // ear on the far side when turned
  if (!hood && turn < -0.25) fill(H, circ(R - 2 + fx * 0.2, hy - 1, 3.6, 16, 1.2), skin, -0.05, 1.2);
  const hc = P.hatColor ?? 0x3a2a1e;
  // eyes
  const wide = P.wide ?? 0, dart = P.dart ?? 0;
  const eyeY = hy + 2 + wide * 0.6;
  const eyes = [-7.5, 7.5].map(sx => sx * (1 - Math.abs(turn) * 0.28) + fx);
  if (hood) {
    for (const ex of eyes) { fill(H, circ(ex, eyeY, 6.2, 28), 0x22303a, 0.1, 1.8); fill(H, circ(ex, eyeY, 4.6, 24), 0x3d5260, 0.11, 0);
      if (!P.blink) { fill(H, circ(ex + dart, eyeY, 2.0 + wide * 0.7, 14), 0xf6f2ea, 0.12, 0); fill(H, circ(ex + dart, eyeY, 1.1, 8), INK, 0.125, 0); }
      fill(H, circ(ex + 2.2, eyeY + 2.4, 1.3, 8), 0xd8f2ff, 0.13, 0); }
    for (let k = -3; k <= 3; k++) line(H, [[k * 6, hy - R - 1.5], [k * 6 + 0.6, hy - R + 2.5]], 0.15, 0.6);
    line(H, [[-R + 2, hy + 9], [R - 2, hy + 9]], 0.15, 0.7, 0x6b5434);
    const ht = P.talk ?? 0; fill(H, circ(fx * 0.5, hy - 11, 3.4 + ht * 2.2, 14), 0x5e4a30, 0.16, 1.2);   // breathing valve (pulses with speech)
    if (ht > 0.15) for (let k = 0; k < 2; k++) { const r0 = 6 + k * 3.5 + ht * 3; line(H, [[fx * 0.5 - r0, hy - 11 - r0 * 0.4], [fx * 0.5 - r0 * 0.6, hy - 11 - r0 * 0.9], [fx * 0.5, hy - 11 - r0 * 1.05], [fx * 0.5 + r0 * 0.6, hy - 11 - r0 * 0.9], [fx * 0.5 + r0, hy - 11 - r0 * 0.4]], 0.17, 0.7, 0x6b5434, false); }
  } else {
    for (const ex of eyes) {
      if (P.blink || P.eyesClosed) { const sm = P.eyesClosed === 'happy'; line(H, [[ex - 3, eyeY - (sm ? 1 : 0)], [ex, eyeY + (sm ? 1.6 : -0.6)], [ex + 3, eyeY - (sm ? 1 : 0)]], 0.3, 1.2, INK, false); continue; }
      if (wide > 0.55) { fill(H, circ(ex, eyeY, 4.6 + wide * 1.2, 20), 0xffffff, 0.29, 1.2); fill(H, circ(ex + dart * 1.2, eyeY - 0.4, 1.9, 12), INK, 0.3, 0); continue; }
      const r = 2.7 + wide * 0.9; fill(H, circ(ex + dart, eyeY, r, 16, 1.08), INK, 0.3, 0); fill(H, circ(ex + dart + 0.9, eyeY + 1.0, 0.85, 8), 0xffffff, 0.31, 0);
    }
  }
  // brows (wedges)
  const bset = P.brows ?? 'flat', bl = eyeY + 6.5 + wide * 2.2 + (P.browUp ?? 0);
  const BW = { worried: [-1.0, 2.2], up: [0.8, 2.0], angry: [2.6, -1.4], sad: [-1.6, 2.6], flat: [0.3, 0.3], happy: [1.4, 1.8], determined: [2.0, -0.6] }[bset] ?? [0, 0];
  if (!hood) {
    const [l, r] = eyes;
    fill(H, [[l - 4.5, bl + BW[0]], [l + 3.5, bl + BW[1]], [l + 3.5, bl + BW[1] + 1.8], [l - 4.5, bl + BW[0] + 1.1]], INK, 0.35, 0, false);
    fill(H, [[r - 3.5, bl + BW[1]], [r + 4.5, bl + BW[0]], [r + 4.5, bl + BW[0] + 1.1], [r - 3.5, bl + BW[1] + 1.8]], INK, 0.35, 0, false);
  }
  // facial hair + mouth
  const mx = fx * 0.9, my = hy - 10;
  if (!hood) {
    if (P.beard) fill(H, [[mx - 13, hy - 3], [mx - 10, hy - 15], [mx, hy - 20], [mx + 10, hy - 15], [mx + 13, hy - 3], [mx + 6, hy - 8], [mx - 6, hy - 8]], P.beard, 0.38, 0.8);
    let m = P.mouth ?? 'flat'; let open = 0;
    if (P.talk != null) { open = P.talk; m = open > 0.12 ? 'talk' : (P.mouthIdle ?? 'flat'); }
    if (m === 'flat') line(H, [[mx - 2.6, my], [mx + 2.6, my - 0.2]], 0.42, 1.1);
    if (m === 'o') fill(H, circ(mx, my - 0.5, 1.8 + (P.gulp ?? 0) * 1.6, 14, 1.2), 0x3a1a16, 0.42, 1.0);
    if (m === 'smile') line(H, [[mx - 5, my + 1.6], [mx - 2, my - 1.2], [mx + 2, my - 1.2], [mx + 5, my + 1.6]], 0.42, 1.2);
    if (m === 'grin') { fill(H, [[mx - 6.5, my + 1.8], [mx + 6.5, my + 1.8], [mx + 3, my - 4], [mx - 3, my - 4]], 0x3a1a16, 0.42, 1.1); fill(H, [[mx - 5.6, my + 1.4], [mx + 5.6, my + 1.4], [mx + 5, my - 0.2], [mx - 5, my - 0.2]], 0xffffff, 0.43, 0); }
    if (m === 'frown') line(H, [[mx - 4.5, my - 1.8], [mx, my + 1], [mx + 4.5, my - 1.8]], 0.42, 1.2);
    if (m === 'wobble') line(H, [[mx - 4, my], [mx - 1.5, my + 0.8 + Math.sin(t * 19) * 0.7], [mx + 1.5, my - 0.6], [mx + 4, my + 0.5]], 0.42, 1.1);
    if (m === 'shout' || m === 'scream') { const s = m === 'scream' ? 1.4 : 1; fill(H, [[mx - 5 * s, my + 2], [mx + 5 * s, my + 2], [mx + 4 * s, my - 5 * s], [mx, my - 7.5 * s], [mx - 4 * s, my - 5 * s]], 0x3a1a16, 0.42, 1.2); fill(H, circ(mx, my - 4.5 * s, 2.2 * s, 10, 0.6), 0xc0504a, 0.43, 0); }
    if (m === 'talk') { const o = 1 + open * 6; fill(H, [[mx - 4, my + 1.2], [mx + 4, my + 1.2], [mx + 3, my - o], [mx, my - o - 0.8], [mx - 3, my - o]], 0x3a1a16, 0.42, 1.0); if (o > 3) fill(H, circ(mx, my - o + 1.4, 1.8, 10, 0.6), 0xc0504a, 0.43, 0); }
    if (m === 'smirk') line(H, [[mx - 4, my - 0.4], [mx + 1, my - 0.8], [mx + 4.5, my + 1.6]], 0.42, 1.2);
    if ((P.cough ?? 0) > 0) fill(H, circ(mx, my - 1.5, 2 + Math.abs(Math.sin(t * 30)) * 2.4, 14), 0x3a1a16, 0.425, 1.0);
    if (P.moustache) { const tw = P.twitch ? Math.sin(t * 11) * 0.6 : 0; fill(H, [[mx, my + 4.5], [mx - 5, my + 4.3 + tw], [mx - 10, my + 0.6 + tw], [mx - 3, my + 2.2], [mx, my + 2.8], [mx + 3, my + 2.2], [mx + 10, my + 0.6 - tw], [mx + 5, my + 4.3 - tw]], P.moustache, 0.44, 0.5); }
  }
  // hats
  if (P.hat === 'cap') { fill(H, [[-R - 1, hy + 7], [-R + 2, hy + 16], [-6, hy + 23.5], [9, hy + 22.5], [R + 1, hy + 13], [R - 1, hy + 7], [0, hy + 9]], hc, 0.5, 1.6); fill(H, [[-R - 4 + fx, hy + 8.5], [-R - 3 + fx, hy + 6.2], [fx * 0.5 + 6, hy + 6.5], [fx * 0.5 + 7, hy + 9.5]], 0x241810, 0.52, 1.2, false); }
  if (P.hat === 'bowler') { fill(H, [[-R - 6, hy + 10], [R + 6, hy + 10], [R + 5, hy + 14], [-R - 5, hy + 14]], hc, 0.52, 1.4, false); fill(H, [[-16, hy + 12], [-15, hy + 25], [-6, hy + 31], [6, hy + 31], [15, hy + 25], [16, hy + 12]], hc, 0.5, 1.6); line(H, [[-15, hy + 15], [15, hy + 15]], 0.53, 1.6, 0x4a3e32); fill(H, circ(-7, hy + 25, 2.5, 10, 0.6), 0x6a5a4a, 0.54, 0); }
  if (P.hat === 'top') { fill(H, [[-R - 6, hy + 11], [R + 6, hy + 11], [R + 5, hy + 14], [-R - 5, hy + 14]], hc, 0.52, 1.4, false); fill(H, [[-13, hy + 13], [-12, hy + 44], [12, hy + 44], [13, hy + 13]], hc, 0.5, 1.6, false); fill(H, [[-12.6, hy + 15], [12.6, hy + 15], [12.5, hy + 20], [-12.5, hy + 20]], 0x8a1c1c, 0.51, 0, false); }
  if (P.hat === 'police') { fill(H, [[-R, hy + 10], [-R + 1, hy + 18], [-10, hy + 27], [10, hy + 27], [R - 1, hy + 18], [R, hy + 10]], 0x1d2a4a, 0.5, 1.6); fill(H, [[-R - 5 + fx * 0.4, hy + 11], [R - 6 + fx * 0.4, hy + 11], [R - 8, hy + 7], [-R - 3, hy + 7]], 0x111111, 0.52, 1.0, false); fill(H, circ(fx * 0.3, hy + 18, 3, 12), 0xe0bb4e, 0.53, 0.6); }
  if (P.hat === 'helmet') { fill(H, [[-R - 4, hy + 8], [-R, hy + 19], [-10, hy + 28], [10, hy + 28], [R, hy + 19], [R + 4, hy + 8]], 0x7b6a52, 0.5, 1.6); fill(H, [[fx - 5, hy + 26], [fx + 5, hy + 26], [fx + 4, hy + 33], [fx - 4, hy + 33]], 0xffe28a, 0.52, 1.0, false); }
  if (P.hat === 'wide') { fill(H, [[-R - 10, hy + 9], [R + 10, hy + 9], [R + 8, hy + 13], [-R - 8, hy + 13]], hc, 0.52, 1.4, false); fill(H, [[-15, hy + 12], [-15, hy + 26], [15, hy + 26], [15, hy + 12]], hc, 0.5, 1.6, false); line(H, [[-15, hy + 15], [15, hy + 15]], 0.53, 2.0, 0x8a6a3a); }
  // emanata
  if (P.sweat) { const d = (t * 3) % 1; fill(H, [[R - 2, hy + 10 - d * 10], [R + 1, hy + 4 - d * 10], [R - 5, hy + 4 - d * 10]], 0x9ed3ee, 0.6, 0.8, false); }
  if (P.shock) for (let k = 0; k < 5; k++) { const a = 0.5 + k * 0.5, r0 = R + 5 + Math.sin(t * 20 + k) * 1.2; line(H, [[Math.cos(a) * r0, hy + Math.sin(a) * r0], [Math.cos(a) * (r0 + 6), hy + Math.sin(a) * (r0 + 6)]], 0.6, 1.2); }
  if (P.bang) { fill(H, [[-R - 10, hy + R + 2], [-R - 7, hy + R + 2], [-R - 7.5, hy + R + 16], [-R - 10.5, hy + R + 16]], 0xe23b2e, 0.6, 1.0, false); fill(H, circ(-R - 8.8, hy + R - 2, 1.8, 10), 0xe23b2e, 0.6, 1.0); }
  if (P.tear) { const d = (t * 1.4) % 1; fill(H, [[eyes[0] - 1, eyeY - 4 - d * 14], [eyes[0] + 0.6, eyeY - 7 - d * 14], [eyes[0] - 2.6, eyeY - 7 - d * 14]], 0x9ed3ee, 0.6, 0.6, false); }
}

// ------------------------------------------------------------------ render
const cam = new THREE.OrthographicCamera(-100, 100, 195, -5, -100, 100); cam.position.z = 50;
const r = new SVGRenderer(); r.setSize(SIZE, SIZE); r.setClearColor(0, 0); r.setQuality('high');
export function renderPNG(obj) {
  const sc = new THREE.Scene(); sc.add(obj); r.render(sc, cam);
  let svg = new dom.window.XMLSerializer().serializeToString(r.domElement);
  if (!svg.includes('xmlns=')) svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"');
  svg = svg.replace(/<path /g, '<path stroke-linecap="round" stroke-linejoin="round" ');
  return new Resvg(svg, { fitTo: { mode: 'width', value: SIZE } }).render().asPng();
}
