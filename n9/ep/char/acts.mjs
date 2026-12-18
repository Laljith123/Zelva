// Episode acting. Keys: [t, pose, ease s]. The view (profile, three-quarter, front) comes from the 3D scene (perf.mjs), so look stays small.
// sitW 1 = seated (eased in and out, never popped).
import { CAST } from './cast.mjs';
import { PLAN, F, f, H, mix, REST, OPEN, DESK, SHRUG, POINT, POCKETS, beats } from './acting.mjs';
const P = {}; for (const s of ['T', 'H', 'B', 'R', 'P', 'Z']) P[s] = PLAN(s);
export const TRACKS = [];
const SEAT = { sitW: 1, seatY: 46 };
const LAP = H([8, -30, 1], [-12, -30, 1]);            // hands in the lap
const TABLE = H([12, -20, 1], [-18, -20, 1]);         // forearms on the table edge
const TAP = H([12, -20, 1], [-26, -22, 1]);           // front hand taps the paper on the table
const COUNT = H([2, -12, 1], [-14, -8, 1]);           // both hands up in front, counting notes
const rubs = (P, t, t0, t1) => { if (t > t0 && t < t1) { const w = Math.min(1, (t - t0) / 0.2, (t1 - t) / 0.2); P.hands.F[0] += Math.sin(t * 2 * Math.PI * 4) * 3 * w; P.hands.B[0] -= Math.sin(t * 2 * Math.PI * 4) * 3 * w; } };

// ================================================================== T: under the tower, the cafe table
TRACKS.push({ name: 'con_T', outfit: CAST.con, t0: 0, t1: 13.9, speaker: null, plan: P.T.con_T, blinkSeed: 5, seed: 2,
  keys: [
    [0, mix(f('focus', { look: 0, gy: -0.6, smile: 0.1 }), TABLE, SEAT)],                 // reading the paper
    [4.3, mix(f('calm', { look: 0, gy: 0, smile: 0.3 })), 0.35],                          // looks up
    [5.2, mix(f('delight', { look: 0.4, gx: 0.6, smile: 0.6, teeth: 0 })), 0.3],                        // to us: 'small problem...'
    [6.3, mix(f('smirk', { look: 0.4, gx: 0.6, smile: 0.6, browR: [2, -0.1] }), SHRUG), 0.35],                          // '...it isn't his'
    [7.6, mix(f('calm', { look: 0, gy: -0.5, smile: 0.2 }), TABLE), 0.4],
    [9.0, mix(f('focus', { look: 0, gy: -0.6, smirk: 0.5 }), TAP), 0.3],                  // taps the paper
    [11.6, mix(f('sly', { look: -0.2, gy: 0.8, gx: -0.2, smile: 0.4 }), TABLE), 0.5],    // looks up at the tower
  ],
  extra(t, P) { if (t > 9.2 && t < 10.6) P.hands.F[1] += Math.max(0, Math.sin((t - 9.2) * 2 * Math.PI * 2.2)) * 3; } });

// ================================================================== H: the salon, the secret meeting
const NOWORD = H([4, -38, 1], [-12, 14, 1]);          // front finger up by the lips: not a word
TRACKS.push({ name: 'con_H', outfit: CAST.con_bare, t0: 13.9, t1: 29.3, speaker: 'conman', plan: P.H.con_H, blinkSeed: 5, seed: 2,
  keys: [
    [13.9, mix(f('calm', { look: 0, smile: 0.3 }), H([10, -24, 1], [-16, -24, 1]))],          // hands resting on the table's end
    [19.8, mix(f('stern', { look: 0, smile: 0.0 }), OPEN), 0.35],                              // 'Gentlemen.'
    [22.0, mix(f('calm', { look: 0, smile: 0.15 }), OPEN), 0.4],                               // 'for scrap'
    [23.4, mix(f('sly', { look: 0, smile: 0.2, lidL: 0.25, lidR: 0.25 }), NOWORD), 0.35],     // 'Not a word to anyone.'
    [25.0, mix(f('calm', { look: 0, smile: 0.25 }), H([10, -24, 1], [-16, -24, 1])), 0.5],
    [27.8, mix(f('calm', { look: -0.1, gx: -0.3, smile: 0.35 })), 0.3],                        // hears the question
  ],
  extra(t, P) { beats(P, t, 19.9, 23.2, 3.5, 1.5); } });
TRACKS.push({ name: 'dealer_H', outfit: CAST.dealer, t0: 13.9, t1: 29.3, speaker: 'dealer', plan: P.H.dealer_H, blinkSeed: 9, seed: 4,
  keys: [
    [13.9, mix(f('calm', { look: 0.1, gy: -0.5, smile: 0.2 }), TABLE, SEAT)],                // reading the letter
    [17.2, mix(f('focus', { look: 0.2, gy: 0.4, gx: 0.3, smile: 0.1 })), 0.4],               // looks up the table at the man
    [21.8, mix(f('amazed', { look: 0.2, gy: 0.4, gx: 0.3, wide: 0.5 })), 0.3],               // 'selling the tower'
    [24.9, mix(f('delight', { look: 0.3, gy: 0.2, gx: 0.4 }), H([2, -16, 1], [-10, -14, 1])), 0.3],   // wants it badly: rubs his hands
    [26.4, mix(f('worry', { look: 0.2, gy: 0.2, gx: 0.3, smile: -0.2 }), TABLE), 0.4],      // but he has doubts
    [27.6, mix(f('worry', { look: 0.25, gy: 0.4, gx: 0.4, browL: [2.4, 0.6], browR: [-0.4, -0.2] }), OPEN), 0.25],   // 'Why all the secrecy?'
  ],
  extra(t, P) { rubs(P, t, 25.0, 26.3); } });
for (const [n, o, sd, lk] of [['d2_H', CAST.d2, 11, -0.1], ['d3_H', CAST.d3, 13, 0.15], ['d4_H', CAST.d4, 15, -0.15], ['d5_H', CAST.d5, 17, 0.1]])
  TRACKS.push({ name: n, outfit: o, t0: 13.9, t1: 29.3, speaker: null, plan: P.H[n], blinkSeed: sd, seed: sd,
    keys: [
      [13.9, mix(f('focus', { look: lk, gy: 0.2, gx: 0.4 }), TABLE, SEAT)],
      [21.8, mix(f('amazed', { look: lk, gy: 0.3, gx: 0.4, wide: 0.6 })), 0.3 + (sd % 3) * 0.08],
      [24.0, mix(f('calm', { look: lk, gy: 0.3, gx: 0.4, smile: 0.2 })), 0.5],
    ] });

// ================================================================== B: the quiet corner, the bribe
TRACKS.push({ name: 'con_B', outfit: CAST.con_bare, t0: 29.3, t1: 41.0, speaker: 'conman', plan: P.B.con_B, blinkSeed: 5, seed: 2,
  keys: [
    [29.3, mix(f('calm', { look: 0, smile: 0.2 }), TABLE, SEAT)],
    [31.0, mix(f('sly', { look: 0, smile: 0.3, lidL: 0.3, lidR: 0.3 }), H([12, -20, 1], [-20, -10, 1]), { lean: -6 }), 0.4],   // leans in, rubs finger and thumb
    [33.0, mix(f('sad', { look: 0, smile: -0.2, lidL: 0.35, lidR: 0.35 }), SHRUG, { lean: -4 }), 0.35],                     // 'earns so little'
    [36.0, mix(f('calm', { look: 0, smile: 0.2 }), TABLE, { lean: 0 }), 0.5],
    [39.3, mix(f('delight', { look: 0, gy: -0.5, smile: 0.8 }), H([12, -20, 1], [-24, -22, 1])), 0.25],   // the cash: a big grin, hand on it
  ],
  extra(t, P) { if (t > 31.2 && t < 32.8) P.hands.F[0] += Math.sin(t * 2 * Math.PI * 5) * 1.4; } });
TRACKS.push({ name: 'dealer_B', outfit: CAST.dealer, t0: 29.3, t1: 41.0, speaker: null, plan: P.B.dealer_B, blinkSeed: 9, seed: 4,
  keys: [
    [29.3, mix(f('worry', { look: 0, smile: -0.1 }), H([12, -20, 1], [-24, -22, 1]), SEAT)],   // his hand on the envelope
    [31.6, mix(f('shock', { look: 0, wide: 0.6, open: 0.25, smile: -0.2 })), 0.25],              // a bribe?!
    [35.9, mix(f('focus', { look: 0, smile: 0.1, sq: 0.2 })), 0.4],                               // thinks...
    [37.4, mix(f('delight', { look: 0, smile: 0.7, wide: 0.3 })), 0.35],                          // so he must be real!
    [38.9, mix(f('joy', { look: 0, smile: 0.8 }), H([12, -20, 1], [-34, -22, 1])), 0.3],         // slides the envelope across
    [40.0, mix(f('proud', { look: 0, smile: 0.6 }), TABLE), 0.4],
  ] });

// ================================================================== R: the night train
TRACKS.push({ name: 'con_R', outfit: CAST.con, t0: 41.0, t1: 44.6, speaker: null, plan: P.R.con_R, blinkSeed: 5, seed: 2,
  keys: [
    [41.0, mix(f('joy', { look: 0.2, gx: 0.3, smile: 0.9, teeth: 1 }), H([2, -12, 1], [-14, -8, 1]), SEAT)],   // counting the notes, grinning
    [42.3, mix(f('delight', { look: 0.4, gx: 0.6, smile: 0.8 }), H([2, -12, 1], [-6, 38, 1])), 0.35],        // tips his hat to us
    [43.4, mix(f('smirk', { look: 0.5, gx: 0.7 }), H([2, -12, 1], [-14, -8, 1])), 0.4],
  ] });

// ================================================================== P: the dealer under the tower, a policeman passes
TRACKS.push({ name: 'dealer_P', outfit: CAST.dealer_hat, t0: 44.6, t1: 47.6, speaker: null, plan: P.P.dealer_P, blinkSeed: 9, seed: 4,
  keys: [
    [44.6, mix(f('sad', { look: 0, gy: 0.5, smile: -0.4 }), POCKETS)],                       // staring up at the tower he paid for
    [45.9, mix(f('worry', { look: 0, gx: 0.6, wide: 0.4, smile: -0.3 })), 0.25],             // the policeman
    [46.5, mix(f('sad', { look: 0, gy: -0.7, lidL: 0.5, lidR: 0.5, blush: 1 }), POCKETS, { lean: 6 }), 0.35],   // looks away, hat down
  ] });
TRACKS.push({ name: 'cop_P', outfit: CAST.cop, t0: 44.6, t1: 47.6, speaker: null, plan: P.P.cop_P, blinkSeed: 19, seed: 7,
  keys: [[44.6, mix(f('calm', { look: 0, smile: 0.15 }), H([6, -30, 1], [-4, -36, 1]))], [45.9, mix(f('calm', { look: 0.3, gx: 0.4, smile: 0.25 })), 0.4]] });

// ================================================================== Z: a month later, he comes back
TRACKS.push({ name: 'con_Z', outfit: CAST.con, t0: 47.6, t1: 56, speaker: null, plan: P.Z.con_Z, blinkSeed: 5, seed: 2,
  keys: [
    [47.6, mix(f('calm', { look: 0.1, smile: 0.4 }), REST)],
    [50.9, mix(f('sly', { look: 0.3, gx: 0.4, smile: 0.5 }), H([4, -38, 1], [-10, 26, 1], { prop: 'letter' })), 0.4],   // holds up a fresh letter
    [51.8, mix(f('smirk', { look: 0.3, gx: 0.4, lidR: 1 })), 0.15],                                                     // the wink
    [52.3, mix(f('smirk', { look: 0.3, gx: 0.4, lidR: 0.28 })), 0.2],
  ] });
