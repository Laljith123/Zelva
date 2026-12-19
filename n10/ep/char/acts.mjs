// Episode acting. Keys: [t, pose, ease s]. The view (profile, three-quarter, front) comes from the 3D scene (perf.mjs), so look stays small.
// sitW 1 = seated (eased in and out, never popped). Hands follow their keys through a spring (overshoot and settle), so keys stay simple.
import { CAST } from './cast.mjs';
import { PLAN, F, f, H, mix, REST, OPEN, SHRUG, POINT, beats } from './acting.mjs';
const P = {}; for (const s of ['K', 'F', 'L', 'Y', 'N', 'C']) P[s] = PLAN(s);
export const TRACKS = [];
const SEAT = { sitW: 1, seatY: 46 };
const LAP = H([8, -30, 1], [-12, -30, 1]);
const SALUTE = H([4, -38, 1], [-9, 37, 1]);                         // front hand to the brow
const READY = H([-2, -24, 1], [-22, -2, 1], { prop: 'rifle' });    // rifle held across the body, ready
const SLUNG = H([4, -38, 1], [-3, -38, 1], { prop: 'rifle_slung' });
const HOLDOUT = H([-8, -24, 1], [-11, 4, 1], { prop: 'rifle' });     // rifle held upright in front in both hands, handed over
const READ = H([0, -14, 1], [-16, -6, 1], { prop: 'letter' });      // a paper held up in front to read
const ATT = H([5, -40, 1], [-2, -40, 1]);                            // at attention: arms straight down

// ================================================================== K: the hook, 1974
TRACKS.push({ name: 'sold_K', outfit: CAST.soldier_old, t0: 0, t1: 6.7, speaker: null, plan: P.K.sold_K, blinkSeed: 5, seed: 2,
  keys: [
    [0, mix(f('focus', { look: -0.3, gx: -0.5, smile: -0.2 }), READY)],
    [3.3, mix(f('stern', { look: 0.0, gx: 0, wide: 0.15 }), READY), 0.4],     // turns to us
    [5.2, mix(f('stern', { look: 0.0, sq: 0.25, lidL: 0.3, lidR: 0.3 })), 0.5],               // twenty-nine more years
  ] });

// ================================================================== F: his orders, 1945
TRACKS.push({ name: 'off_F', outfit: CAST.officer, t0: 6.7, t1: 14.0, speaker: 'officer', plan: P.F.off_F, blinkSeed: 9, seed: 4,
  keys: [
    [6.7, mix(f('stern', { look: 0 }), H([8, -28, 1], [-8, -30, 1]))],                       // hands behind... resting
    [10.6, mix(f('resolve', { look: 0 }), OPEN), 0.35],                                       // 'It may take years.'
    [12.2, mix(f('calm', { look: 0, smile: 0.2 }), POINT), 0.35],                             // 'we will come back for you'
    [13.5, mix(f('calm', { look: 0, smile: 0.25 }), REST), 0.5],
  ],
  extra(t, P) { beats(P, t, 10.7, 12.1, 3, 1.4); } });
TRACKS.push({ name: 'sold_F', outfit: CAST.soldier, t0: 6.7, t1: 14.0, speaker: null, plan: P.F.sold_F, blinkSeed: 7, seed: 6,
  keys: [
    [6.7, mix(f('resolve', { look: 0 }), ATT)],
    [8.7, mix(f('resolve', { look: 0, smile: 0 }), SALUTE), 0.25],                           // never surrender: a sharp salute
    [10.4, mix(f('resolve', { look: 0 }), ATT), 0.3],
    [12.4, mix(f('proud', { look: 0, smile: 0.2 })), 0.4],                                    // we will come back for you
  ] });

// ================================================================== L: the leaflets, late 1945
TRACKS.push({ name: 'sold_L', outfit: CAST.soldier, t0: 14.0, t1: 19.45, speaker: 'soldier', plan: P.L.sold_L, blinkSeed: 7, seed: 6,
  keys: [
    [14.0, mix(f('amazed', { look: 0, gy: 0.9, wide: 0.5 }), SLUNG)],                         // a plane overhead
    [16.1, mix(f('focus', { look: 0, gy: 0.4 }), H([4, -38, 1], [-12, 22, 1], { prop: 'rifle_slung' })), 0.3],   // reaches up
    [16.6, mix(f('focus', { look: 0, gy: -0.4 }), READ), 0.25],   // reads it
    [18.25, mix(f('angry', { look: 0, gy: 0 }), H([4, -38, 1], [-14, -18, 1]), { prop: '' }), 0.2],   // crumples it: a trick
  ] });

// ================================================================== Y: the years at his camp
TRACKS.push({ name: 'sold_Y', outfit: CAST.soldier_old, t0: 19.45, t1: 27.85, speaker: null, plan: P.Y.sold_Y, blinkSeed: 5, seed: 2,
  keys: [
    [19.45, mix(f('focus', { look: 0, gy: -0.4 }), READ, SEAT)],                             // a letter from his family
    [20.3, mix(f('worry', { look: -0.6, gx: -0.7, gy: 0 }), READ), 0.25],                    // search parties: he listens
    [21.3, mix(f('stern', { look: 0, gy: -0.4 }), READ), 0.3],
    [22.6, mix(f('angry', { look: 0, gy: -0.6 }), H([0, -14, 1], [-30, -24, 1], { prop: 'letter' })), 0.2],   // into the fire
    [22.9, mix(f('stern', { look: 0, gy: -0.6 }), LAP, { prop: '' }), 0.35],
    [23.7, mix(f('sad', { look: 0, gy: -0.5 }), LAP), 0.6],                                   // years pass, alone
    [25.8, mix(f('resolve', { look: 0, gy: 0 }), SLUNG, { sitW: 0 }), 0.8],                  // gets up
    [26.8, mix(f('resolve', { look: -0.2, gx: -0.4 }), READY), 0.4],                         // still he fights on
  ] });

// ================================================================== N: the backpacker's campfire, 1974
TRACKS.push({ name: 'pack_N', outfit: CAST.backpacker, t0: 27.85, t1: 40.95, speaker: null, plan: P.N.pack_N, blinkSeed: 11, seed: 8,
  keys: [
    [27.85, mix(f('calm', { look: 0, gy: -0.4, smile: 0.4 }), READ, SEAT)],                // his list
    [30.8, mix(f('delight', { look: 0, gy: 0, smile: 0.6 }), H([0, -14, 1], [-14, 24, 1], { prop: 'letter' })), 0.3],   // the lost soldier
    [32.4, mix(f('calm', { look: 0, smile: 0.5, browL: [2.4, 0.1], browR: [2.4, -0.1] }), SHRUG, { prop: '' }), 0.3],  // a panda
    [34.0, mix(f('joy', { look: 0, smile: 0.9 }), OPEN), 0.3],                               // and the Abominable Snowman
    [35.6, mix(f('shock', { look: 0.3, gx: 0.6, wide: 1, open: 0.5 }), H([14, 8, 1], [-14, 10, 1])), 0.15],   // a rifle: hands up
    [37.6, mix(f('amazed', { look: 0.3, gx: 0.6, gy: 0.4, wide: 0.6 }), H([10, -6, 1], [-12, -4, 1])), 0.5],
    [39.6, mix(f('delight', { look: 0.3, gx: 0.6, gy: 0.4, smile: 0.5 })), 0.4],
  ] });
TRACKS.push({ name: 'sold_N', outfit: CAST.soldier_old, t0: 27.85, t1: 40.95, speaker: 'soldier', plan: P.N.sold_N, blinkSeed: 5, seed: 2,
  keys: [
    [27.85, mix(f('stern', { look: 0 }), READY, { carry: 1 })],
    [37.5, mix(f('stern', { look: 0, gy: -0.3 }), READY, { carry: 1 }), 0.3],                // 'I surrender only if my commander orders it.'
  ] });

// ================================================================== C: his commander comes, March 1974
TRACKS.push({ name: 'off_C', outfit: CAST.officer_old, t0: 40.95, t1: 56, speaker: 'officer', plan: P.C.off_C, blinkSeed: 9, seed: 4,
  keys: [
    [40.95, mix(f('calm', { look: 0, gy: -0.4 }), READ)],                                    // reads the order
    [43.9, mix(f('calm', { look: 0, gy: 0, smile: 0.25 }), READ), 0.3],                     // 'Lieutenant. You are relieved of duty.'
    [46.7, mix(f('proud', { look: 0, smile: 0.4, lidBL: 0.3, lidBR: 0.3 }), REST, { prop: '' }), 0.5],
  ] });
TRACKS.push({ name: 'sold_C', outfit: CAST.soldier_old, t0: 40.95, t1: 56, speaker: null, plan: P.C.sold_C, blinkSeed: 5, seed: 2,
  keys: [
    [40.95, mix(f('resolve', { look: 0 }), ATT, { prop: 'rifle_slung' })],
    [44.3, mix(f('resolve', { look: 0, sq: 0.2 }), SALUTE, { prop: 'rifle_slung' }), 0.25], // a last salute
    [46.0, mix(f('sad', { look: 0, lidL: 0.3, lidR: 0.3 }), ATT, { prop: 'rifle_slung' }), 0.35],
    [47.0, mix(f('sad', { look: 0, gy: -0.3 }), HOLDOUT), 0.5],                              // hands over his rifle
    [49.4, mix(f('proud', { look: 0, smile: 0.1, lidBL: 0.3, lidBR: 0.3 }), HOLDOUT), 0.6],
  ] });
