// Episode acting. Keys: [t, pose, ease s]. The view (profile, three-quarter, front) comes from the 3D scene (perf.mjs), so look stays small.
// sitW 1 = seated (eased in and out, never popped).
import { CAST } from './cast.mjs';
import { PLAN, F, f, H, mix, REST, OPEN, beats } from './acting.mjs';
const PA = PLAN('A'), PC = PLAN('C'), PJ = PLAN('J');
export const TRACKS = [];
const LAP = H([8, -30, 1], [-12, -30, 1]);            // hands in the lap
const GRIP = H([16, -26, 1], [-20, -24, 1]);          // gripping the armrests
const SEAT = { sitW: 1, seatY: 46 };
const shiver = (P, t, t0, t1, amp, hz = 7) => { if (t > t0 && t < t1) { const w = Math.min(1, (t - t0) / 0.2, (t1 - t) / 0.2); P.hands.F[1] += Math.sin(t * 2 * Math.PI * hz) * amp * w; P.hands.B[1] += Math.cos(t * 2 * Math.PI * hz * 1.1) * amp * w; } };

// ================================================================== A: falling in her seat row
TRACKS.push({ name: 'girl_A', outfit: CAST.girl, t0: 0, t1: 18.65, speaker: null, plan: PA.girl_A, blinkSeed: 5, seed: 2,
  keys: [
    [0, mix(f('shock', { look: 0, wide: 0.9, open: 0.35, smile: -0.5 }), GRIP, SEAT)],
    [3.55, mix(f('shock', { look: 0, wide: 1, open: 0.55, gy: 0.4 })), 0.1],            // lightning
    [4.3, mix(f('worry', { look: 0, wide: 0.7, open: 0.2, gy: -0.6 })), 0.5],          // looks down
    [14.3, mix(f('shock', { look: 0, wide: 1, open: 0.6, gy: -0.6 }), GRIP), 0.1],
    [17.4, mix(f('shock', { look: 0, wide: 1, open: 0.8, gy: -0.6 })), 0.3],           // the trees
  ],
  extra(t, P) { shiver(P, t, 0, 18.6, 2.2, 6); P.face.hy = (P.face.hy ?? 0) + Math.sin(t * 9) * 0.5; } });

// ================================================================== C: the cabin
TRACKS.push({ name: 'girl_C', outfit: CAST.girl, t0: 6.75, t1: 14.3, speaker: null, plan: PC.girl_C, blinkSeed: 7, seed: 2,
  keys: [
    [6.75, mix(f('worry', { look: 0.05, gx: 0.4, smile: -0.1 }), LAP, SEAT)],           // watching the storm
    [9.2, mix(f('calm', { look: -0.05, gx: -0.4, smile: 0.2 })), 0.4],                // to her mother
    [11.5, mix(f('worry', { look: -0.05, gx: -0.4 }), GRIP), 0.3],
    [13.1, mix(f('shock', { look: 0.05, gx: 0.5, wide: 1, open: 0.5 })), 0.08],         // the flash
  ] });
TRACKS.push({ name: 'mom_C', outfit: CAST.mother, t0: 6.75, t1: 14.3, speaker: 'mother', plan: PC.mom_C, blinkSeed: 9, seed: 4,
  keys: [
    [6.75, mix(f('worry', { look: 0.02, gx: 0.3 }), LAP, SEAT)],
    [10.6, mix(f('sad', { look: 0.02, gx: 0.2, lidL: 0.3, lidR: 0.3 })), 0.5],
    [11.4, mix(f('sad', { look: 0.0, gx: 0.0, lidL: 0.35, lidR: 0.35, smile: -0.3 })), 0.3],     // 'Now it's all over.'
    [13.1, mix(f('shock', { look: 0.02, gx: 0.5, wide: 1, open: 0.4 }), GRIP), 0.08],
  ] });
TRACKS.push({ name: 'man_C', outfit: CAST.man, t0: 6.75, t1: 14.3, speaker: null, plan: PC.man_C, blinkSeed: 13, seed: 6,
  keys: [
    [6.75, mix(f('worry', { look: 0, gy: -0.3 }), LAP, SEAT)],
    [13.1, mix(f('shock', { look: 0, wide: 1, open: 0.5 }), GRIP), 0.08],
  ] });
for (const [n, o, sd] of [['pass1_C', CAST.pass1, 15], ['pass2_C', CAST.pass2, 17], ['pass3_C', CAST.pass3, 19]])
  TRACKS.push({ name: n, outfit: o, t0: 6.75, t1: 14.3, speaker: null, plan: PC[n], blinkSeed: sd, seed: sd,
    keys: [[6.75, mix(f('worry', { look: 0, gy: -0.2 }), LAP, SEAT)], [13.1, mix(f('shock', { look: 0, wide: 1, open: 0.4 }), GRIP), 0.1]] });

// ================================================================== J: the jungle
TRACKS.push({ name: 'girl_J', outfit: CAST.girl_j, t0: 18.65, t1: 49.35, speaker: null, plan: PJ.girl_J, blinkSeed: 3, seed: 2,
  keys: [
    [18.65, mix(f('sad', { look: 0, lidL: 1, lidR: 1, smile: -0.1, gy: -0.4 }), LAP, SEAT, { noblink: 1 })],   // eyes shut
    [19.7, mix(f('worry', { look: 0, lidL: 0.3, lidR: 0.3, gy: 0 }), LAP, SEAT, { noblink: 0 }), 0.6],          // she wakes
    [20.9, mix(f('worry', { look: 0, wide: 0.4, gx: 0.6 }), H([8, -30, 1], [10, -8, 1])), 0.4],               // touches her collarbone
    [22.3, mix(f('focus', { look: 0, sq: 0.5, lidL: 0.4, lidR: 0.4, smile: -0.2, gx: -0.3 }), LAP), 0.4],      // squints: no glasses
    [23.9, mix(f('worry', { look: 0, gx: 0.3 }), REST, { sitW: 0 }), 0.7],                                     // gets up
    [26.2, mix(f('sad', { look: 0, gx: 0.4 }), REST), 0.5],                                                    // nobody else
    [27.4, mix(f('focus', { look: 0, gy: 0.3, gx: 0.2, smile: 0.0 }), H([4, -38, 1], [-6, 6, 1])), 0.4],      // remembers her dad
    [29.0, mix(f('resolve', { look: 0, gy: 0 }), REST), 0.4],
    [31.5, mix(f('focus', { look: 0, gx: 0.2, smile: 0.15 }), REST), 0.4],                                     // the water
    [33.5, mix(f('resolve', { look: 0 })), 0.4],
    [36.5, mix(f('worry', { look: 0, gy: -0.6, smile: -0.4 }), H([4, -38, 1], [-14, -14, 1]), { carry: 1 }), 0.3],   // her arm
    [37.8, mix(f('resolve', { look: 0, gy: 0 }), REST, { carry: 0 }), 0.4],
    [38.7, mix(f('amazed', { look: 0, gx: 0.3 })), 0.3],                                                       // a hut
    [39.5, mix(f('worry', { look: 0, lidL: 0.3, lidR: 0.3 }), LAP, { sitW: 1, seatY: 40 }), 0.7],             // sits, exhausted
    [41.5, mix(f('amazed', { look: 0, gx: 0.6, wide: 0.5 })), 0.3],                                             // footsteps
    [42.3, mix(f('joy', { look: 0, gx: 0.5, open: 0.2 })), 0.4],                                                // saved
    [44.5, mix(f('proud', { look: 0, gx: 0 })), 0.6],
  ] });
TRACKS.push({ name: 'w1_J', outfit: CAST.worker1, t0: 39.8, t1: 49.35, speaker: null, plan: PJ.w1_J, blinkSeed: 21, seed: 8,
  keys: [
    [39.8, mix(f('calm', { look: 0, smile: 0.1 }), REST)],
    [42.4, mix(f('amazed', { look: 0, wide: 0.7 }), REST), 0.3],
    [43.2, mix(f('worry', { look: 0, smile: 0.2 }), OPEN), 0.4],                                                // 'are you alright?'
  ],
  extra(t, P) { beats(P, t, 43.2, 45.5, 3, 1.4); } });
TRACKS.push({ name: 'w2_J', outfit: CAST.worker2, t0: 39.8, t1: 49.35, speaker: null, plan: PJ.w2_J, blinkSeed: 23, seed: 9,
  keys: [
    [39.8, mix(f('calm', { look: 0, smile: 0.15 }), REST)],
    [42.5, mix(f('amazed', { look: 0, wide: 0.6 }), REST), 0.3],
    [43.6, mix(f('calm', { look: 0, smile: 0.5 }), REST), 0.4],
  ] });
