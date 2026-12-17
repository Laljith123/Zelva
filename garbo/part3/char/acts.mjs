// Part 3 acting. Keys: [t, pose, ease s]. Characters face LEFT unless dir: 1. look -1 profile .. 0 front .. +1 back to us.
import { CAST } from './cast.mjs';
import { PLAN, f, H, mix, REST, HIPS, POCKETS, DESK, WRITE, POINT, OPEN, SHRUG, ear, beats } from './acting.mjs';
const PK = PLAN('K'), PS = PLAN('S'), PQ = PLAN('Q'), PN = PLAN('N'), PZ = PLAN('Z');
export const TRACKS = [];
const END = 63.44;
const pulse = (t, t0, d) => (t > t0 && t < t0 + d) ? Math.sin((t - t0) / d * Math.PI) : 0;

// ================================================================== K: the Iron Cross ('For me? How kind.') and a British medal
TRACKS.push({ name: 'juan_K', outfit: CAST.juan_bare, t0: 0, t1: 12.8, speaker: 'juan', plan: PK.juan_K, blinkSeed: 11, seed: 1,
  keys: [
    [0, mix(f('amazed', { look: -0.15, gy: -0.5, smile: 0.4 }), H([10, -16, 1], [-14, -2, 1]), { dir: 1, prop: 'ironcross', medalOn: 0 })],   // turning it in his fingers
    [4.4, mix(f('sly', { look: -0.1, gy: -0.3 }), H([10, -16, 1], [-14, 4, 1])), 0.4],
    [5.8, mix(f('delight', { look: -0.05, gy: 0, teeth: 0, smirk: 0.6 }), H([10, -16, 1], [-12, 10, 1])), 0.3],   // For me? How kind.
    [7.6, mix(f('calm', { look: -0.55, smile: 0.4 }), REST, { prop: null }), 0.4],                  // the British officer steps up
    [9.4, mix(f('proud', { look: -0.6, gy: -0.3, smile: 0.5 }), REST, { lean: -4 }), 0.35],          // chest out for the pin
    [10.05, mix(f('proud', { look: -0.55, gy: 0, smile: 0.7 }), REST, { medalOn: 1, lean: 0 }), 0.1],
    [11.0, mix(f('joy', { look: -0.15, open: 0.15 }), REST, { lean: 14 }), 0.35],                   // a little bow
    [11.8, mix(f('sly', { look: -0.15, gx: 0.2 }), REST, { lean: 0 }), 0.45],
  ] });
TRACKS.push({ name: 'briton_K', outfit: CAST.briton, t0: 0, t1: 12.8, speaker: null, plan: PK.briton_K, blinkSeed: 23, seed: 3,
  keys: [
    [0, mix(f('stern', { look: -0.5 }), REST, { dir: -1 })],
    [6.6, mix(f('stern', { look: -0.55, smile: -0.1 }), REST), 0.4],
    [8.8, mix(f('proud', { look: -0.6, gy: -0.3 }), H([4, -20, 1], [-26, -4, 1]), { lean: 6 }), 0.4],   // pins the medal
    [10.1, mix(f('proud', { look: -0.55, gy: 0, smile: 0.4 }), REST, { lean: 0 }), 0.4],
    [11.0, mix(f('proud', { look: -0.55, smile: 0.3 }), H([4, -38, 1], [-6, 18, 1])), 0.35],         // a salute
  ] });
TRACKS.push({ name: 'harris_K', outfit: CAST.harris, t0: 0, t1: 12.8, speaker: null, plan: PK.harris_K, blinkSeed: 29, seed: 5,
  keys: [
    [0, mix(f('joy', { look: -0.5, open: 0.1 }), POCKETS, { dir: -1 })],
    [10.2, mix(f('delight', { look: -0.5 }), H([12, -14, 1], [-12, -14, 1])), 0.3],                   // applauds
  ],
  extra(t, P) { if (t > 10.3 && t < 12.6) { const c = Math.abs(Math.sin((t - 10.3) * 2 * Math.PI * 2.2)) * 5; P.hands.B[0] += c; P.hands.F[0] -= c; } } });

// ================================================================== S: London fog. A coat under a far lamp; Juan looks back
TRACKS.push({ name: 'juan_S', outfit: CAST.juan, t0: 12.8, t1: 18.0, speaker: null, plan: PS.juan_S, blinkSeed: 13, seed: 1,
  keys: [
    [12.8, mix(f('worry', { look: -0.6, gy: -0.2 }), POCKETS, { dir: 1 })],
    [15.0, mix(f('worry', { look: 0.35, gx: 0.4, wide: 0.4 }), POCKETS), 0.35],                       // over his shoulder
    [16.4, mix(f('worry', { look: -0.6, smile: -0.2 }), POCKETS), 0.4],
  ] });
TRACKS.push({ name: 'federico_S', outfit: CAST.federico, t0: 12.8, t1: 18.0, speaker: null, plan: PS.federico_S, blinkSeed: 31, seed: 5,
  keys: [[12.8, mix(f('stern', { look: -0.1, lidL: 0.3, lidR: 0.3 }), POCKETS, { dir: -1 })]] });

// ================================================================== Q: Venezuela. He reads his own obituary; 35 years later, still there
TRACKS.push({ name: 'juan_Q', outfit: CAST.juan_bare, t0: 18.0, t1: 27.9, speaker: null, plan: PQ.juan_Q, blinkSeed: 17, seed: 1,
  keys: [
    [18.0, mix(f('calm', { look: -0.1, gy: -0.5, smile: 0.2 }), H([10, -10, 1], [-14, 6, 1]), { dir: -1, prop: 'newspaper' })],
    [21.4, mix(f('focus', { look: -0.05, gy: -0.4 })), 0.5],
    [23.6, mix(f('amazed', { look: -0.05, gy: -0.3, smile: 0.3 })), 0.4],                           // there he is: dead
    [25.2, mix(f('sly', { look: -0.05, gy: 0, gx: 0.25, smile: 0.55 })), 0.4],                       // and very pleased about it
  ] });
TRACKS.push({ name: 'juanold_Q', outfit: CAST.juan_old_bare, t0: 27.9, t1: 32.2, speaker: null, plan: PQ.juanold_Q, blinkSeed: 19, seed: 2,
  keys: [
    [27.9, mix(f('calm', { look: -0.2, gy: -0.5, smile: 0.4 }), DESK, { dir: -1, lean: 6 })],
    [30.2, mix(f('proud', { look: -0.1, gy: 0, smile: 0.55 }), DESK, { lean: 2 }), 0.5],
  ] });

// ================================================================== N: New Orleans 1984. 'You're supposed to be dead.' 'I was.'
TRACKS.push({ name: 'west_N', outfit: CAST.west, t0: 32.2, t1: 47.1, speaker: 'west', plan: PN.west_N, blinkSeed: 37, seed: 7,
  keys: [
    [32.2, mix(f('focus', { look: -0.6 }), H([10, -16, 1], [-14, 2, 1]), { dir: 1, prop: 'photo' })],
    [38.1, mix(f('worry', { look: -0.6, gx: -0.2 }), H([10, -16, 1], [-16, 4, 1])), 0.4],             // is it him?
    [41.1, mix(f('amazed', { look: -0.55 }), H([10, -16, 1], [-22, 10, 1])), 0.3],                     // holds the photo up
    [44.6, mix(f('shock', { look: -0.6, open: 0.4 }), H([10, -16, 1], [-16, 4, 1])), 0.3],
    [46.0, mix(f('joy', { look: -0.6, open: 0.2 }), H([10, -16, 1], [-16, 4, 1])), 0.4],
  ],
  extra(t, P) { beats(P, t, 41.3, 44.2, 3, 1.5); } });
TRACKS.push({ name: 'juanold_N', outfit: CAST.juan_old, t0: 32.2, t1: 47.1, speaker: 'juan', plan: PN.juanold_N, blinkSeed: 19, seed: 2,
  keys: [
    [32.2, mix(f('calm', { look: 0.6, smile: 0.3 }), POCKETS, { dir: -1 })],                         // watching the street
    [38.0, mix(f('calm', { look: -0.55, smile: 0.25 }), POCKETS), 0.45],
    [41.3, mix(f('worry', { look: -0.6, smile: 0.0 }), POCKETS), 0.35],
    [44.4, mix(f('sly', { look: -0.55, smile: 0.6 }), OPEN), 0.35],                                   // I was.
    [45.6, mix(f('proud', { look: -0.15, smile: 0.7 }), REST, { lean: 10 }), 0.35],                   // my best performance: a bow to us
    [46.5, mix(f('sly', { look: -0.15, gx: 0.2 }), REST, { lean: 0 }), 0.4],
  ] });

// ================================================================== Z: Normandy 1984. He walks to the memorial
TRACKS.push({ name: 'juanold_Z', outfit: CAST.juan_old, t0: 47.1, t1: END, speaker: null, plan: PZ.juanold_Z, blinkSeed: 19, seed: 2,
  keys: [
    [47.1, mix(f('calm', { look: -0.5, smile: 0.2 }), POCKETS, { dir: 1 })],
    [54.0, mix(f('sad', { look: 0.6, smile: 0.2, lidL: 0.3, lidR: 0.3 }), POCKETS), 0.6],            // at the memorial
    [57.2, mix(f('proud', { look: 0.7, smile: 0.35 }), H([4, -38, 1], [-6, 16, 1])), 0.6],            // hat off to them
    [59.5, mix(f('calm', { look: -0.15, smile: 0.4 }), REST), 0.6],                                  // to us
  ] });
