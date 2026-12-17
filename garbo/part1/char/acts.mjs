// Part 1 acting. Keys: [t, pose, ease s]. Characters face LEFT unless dir: 1. look -1 profile .. 0 front .. +1 back to us.
import { CAST } from './cast.mjs';
import { PLAN, F, f, H, mix, REST, DESK, WRITE, POINT, OPEN, SHRUG, ear, beats } from './acting.mjs';
const PM = PLAN('M'), PC = PLAN('C'), PL = PLAN('L'), PB = PLAN('B'), PK = PLAN('K');
export const TRACKS = [];
const hatTip = (P, t, t0) => { if (t > t0 && t < t0 + 0.8) { const u = (t - t0) / 0.8, k = Math.sin(u * Math.PI); P.hands.F = [P.hands.F[0] * (1 - k) + (-8) * k, P.hands.F[1] * (1 - k) + 30 * k, 1]; P.face.hy = (P.face.hy ?? 0) - k * 1.4; } };

// ================================================================== M: the embassy. Juan offers; the clerk says no, three times
TRACKS.push({ name: 'juan_M', outfit: CAST.juan, t0: 0, t1: 13.9, speaker: null, plan: PM.juan_M, blinkSeed: 11, seed: 1,
  keys: [
    [0, mix(f('calm', { look: -0.3, smile: 0.45 }), REST, { dir: -1 })],
    [4.6, mix(f('delight', { look: -0.55, teeth: 0, smile: 0.55 }), REST, { dir: 1 }), 0.3],
    [5.5, mix(f('delight', { look: -0.6, teeth: 1 }), OPEN), 0.35],                                    // I can spy for you
    [7.3, mix(f('worry', { look: -0.6, smile: 0.1 }), REST), 0.4],
    [8.8, mix(f('sad', { look: -0.55, smile: -0.2 })), 0.5],
    [10.5, mix(f('sad', { look: -0.3 }), { dir: -1 }), 0.3],                                           // turns to go
    [12.9, mix(f('resolve', { look: -0.2, smile: 0.0, gy: -0.3 })), 0.6],                              // ...not finished yet
  ],
  extra(t, P) {
    hatTip(P, t, 4.75);
    for (const ts of [10.95, 11.55, 12.15]) if (t > ts && t < ts + 0.25) P.face.hy = (P.face.hy ?? 0) - Math.sin((t - ts) / 0.25 * Math.PI) * 1.2;   // flinches at each stamp
  } });
TRACKS.push({ name: 'clerk_M', outfit: CAST.clerk, t0: 0, t1: 13.9, speaker: 'clerk', plan: PM.clerk_M, blinkSeed: 23, seed: 3,
  keys: [
    [0, mix(f('bored', { look: -0.15, gy: -0.6 }), H([10, -22, 1], [-18, -20, 1]), { dir: -1 })],
    [4.9, mix(f('bored', { look: -0.55, gy: 0, gx: -0.2 })), 0.4],                                     // looks up at him
    [7.35, mix(f('stern', { look: -0.6 }), H([10, -22, 1], [-14, -16, 1])), 0.25],
    [8.6, mix(f('stern', { look: -0.5, lidL: 0.3, lidR: 0.3 }), H([10, -22, 1], [-30, 2, 1])), 0.3],  // Good day: points at the door
    [10.0, mix(f('bored', { look: -0.2, gy: -0.6 }), H([10, -22, 1], [-18, -14, 1])), 0.4],           // back to the stamp
  ],
  extra(t, P) {
    if (t < 4.9) P.hands.F[1] += Math.max(0, Math.sin(t * 2 * Math.PI * 0.7)) * 6;                   // stamping papers
    for (const ts of [10.75, 11.35, 11.95]) if (t > ts && t < ts + 0.4) P.hands.F[1] += Math.sin((t - ts) / 0.4 * Math.PI) * 12;
  } });

// ================================================================== C: the cafe. The idea, the spymaster, the passport
TRACKS.push({ name: 'juan_C', outfit: CAST.juan, t0: 13.9, t1: 32.65, speaker: null, plan: PC.juan_C, blinkSeed: 13, seed: 1,
  keys: [
    [13.9, mix(f('worry', { look: -0.2, gy: -0.4, smile: -0.1 }), H([12, -24, 1], [-14, -10, 1]), { dir: 1, prop: 'glass' })],
    [15.9, mix(f('focus', { look: -0.1, gy: 0, gx: 0.2, smile: 0.25 })), 0.5],                          // an idea
    [17.6, mix(f('sly', { look: -0.05, gx: 0 })), 0.4],                                                // the Nazis will hire him instead
    [20.6, mix(f('calm', { look: -0.6, smile: 0.35 }), H([12, -24, 1], [-14, -22, 1]), { prop: null }), 0.4],
    [21.9, mix(f('smirk', { look: -0.6 }), H([12, -24, 1], [-24, -4, 1]), { prop: 'letter' }), 0.35], // the fake diplomatic passport
    [24.6, mix(f('calm', { look: -0.65, smile: 0.2 }), H([12, -24, 1], [-14, -24, 1]), { prop: null }), 0.4],
    [27.6, mix(f('amazed', { look: -0.4, gy: -0.6, smile: 0.4 })), 0.4],                             // eyes on the table
    [30.6, mix(f('delight', { look: -0.35, gy: -0.6, teeth: 0 })), 0.4],
    [31.6, mix(f('sly', { look: -0.15, gy: 0, gx: 0.15 })), 0.4],                                     // to us
  ],
  extra(t, P) { if (t < 17.4 && t > 16.2) P.hands.F[1] += Math.sin((t - 16.2) / 1.2 * Math.PI) * 10; } });   // a sip
TRACKS.push({ name: 'federico_C', outfit: CAST.federico, t0: 13.9, t1: 32.65, speaker: 'federico', plan: PC.federico_C, blinkSeed: 31, seed: 5,
  keys: [
    [13.9, mix(f('stern', { look: -0.4 }), REST, { dir: -1 })],
    [23.3, mix(f('stern', { look: -0.6, gy: -0.2 }), REST, { dir: -1 }), 0.4],
    [24.9, mix(f('stern', { look: -0.6, gy: 0 }), POINT), 0.3],                                       // You will go to London
    [26.3, mix(f('resolve', { look: -0.55 }), H([4, -38, 1], [-12, 12, 1])), 0.3],                     // our eyes
    [28.0, mix(f('stern', { look: -0.45, gy: -0.5 }), H([4, -38, 1], [-24, -16, 1]), { lean: 8 }), 0.35],   // lays the things down
    [31.0, mix(f('stern', { look: -0.6, gy: 0 }), REST, { lean: 0 }), 0.4],
  ],
  extra(t, P) { if (t > 28.2 && t < 31) P.hands.F[0] += Math.sin((t - 28.2) * 2 * Math.PI * 0.85) * 4; } });
TRACKS.push({ name: 'waiter_C', outfit: CAST.waiter, t0: 13.9, t1: 20.0, speaker: null, plan: PC.waiter_C, blinkSeed: 37, seed: 7,
  keys: [[13.9, mix(f('calm', { look: -0.6 }), H([4, -38, 1], [-14, 6, 1]), { dir: 1, carry: 1, prop: 'glass' })]] });

// ================================================================== L: Lisbon. 'Why travel... when I can just make it up?'
TRACKS.push({ name: 'juan_L', outfit: CAST.juan_bare, t0: 32.65, t1: 50.25, speaker: 'juan', plan: PL.juan_L, blinkSeed: 17, seed: 1,
  keys: [
    [32.65, mix(f('calm', { look: 0.85, smile: 0.2 }), H([10, -24, -1], [-10, -24, -1]), { dir: -1 })],   // back to us, hands on hips, the view
    [36.3, mix(f('sly', { look: -0.1, gx: 0.05 }), REST), 0.48],                                        // turns to us
    [37.6, mix(f('smirk', { look: -0.05 }), SHRUG), 0.35],
    [38.7, mix(f('calm', { look: -0.4, smile: 0.4 }), REST), 0.3],
    [40.7, mix(f('focus', { look: 0.2, gy: -0.6, smile: 0.2 }), WRITE, { dir: 1, lean: 9, prop: 'pencil' }), 0.4],   // writing
    [43.4, mix(f('focus', { look: 0.25, gy: -0.6, smirk: 0.5 })), 0.5],
    [45.4, mix(f('delight', { look: -0.15, gy: -0.2, teeth: 1 }), H([10, -20, 1], [-14, 8, 1]), { lean: 2, prop: 'letter' }), 0.35],   // reads it back
    [47.6, mix(f('joy', { look: -0.2, blush: 0.3, open: 0.3 })), 0.3],                                 // laughs
    [49.0, mix(f('sly', { look: -0.15, gx: 0.2 })), 0.4],
  ],
  extra(t, P) {
    if (t > 40.9 && t < 45.2) { P.hands.F[0] += Math.sin(t * 2 * Math.PI * 2.4) * 2.5; P.hands.F[1] += Math.sin(t * 2 * Math.PI * 1.1) * 1.2; }   // the pencil moves
    if (t > 47.6 && t < 48.8) P.face.hy = (P.face.hy ?? 0) + Math.abs(Math.sin((t - 47.6) * 2 * Math.PI * 2.2)) * 1.1;
  } });

// ================================================================== B: Berlin. 'Excellent!'
TRACKS.push({ name: 'officer_B', outfit: CAST.officer, t0: 50.25, t1: 56.25, speaker: 'officer', plan: PB.officer_B, blinkSeed: 41, seed: 2,
  keys: [
    [50.25, mix(f('focus', { look: -0.15, gy: -0.5, smile: 0 }), H([10, -16, 1], [-16, 4, 1]), { dir: 1, prop: 'letter' })],
    [52.6, mix(f('delight', { look: -0.1, gy: 0, teeth: 1 }), H([10, -16, 1], [-16, 10, 1])), 0.25],   // Excellent!
    [53.8, mix(f('proud', { look: 0.0, smile: 0.7 }), H([10, -16, 1], [-12, 14, 1])), 0.4],
  ],
  extra(t, P) { beats(P, t, 52.7, 55.7, 3, 1.4); } });
TRACKS.push({ name: 'officer2_B', outfit: CAST.officer2, t0: 50.25, t1: 56.25, speaker: null, plan: PB.officer2_B, blinkSeed: 43, seed: 4,
  keys: [
    [50.25, mix(f('calm', { look: -0.55, smile: 0.2 }), H([10, -30, 1], [-10, -30, 1]), { dir: -1 })],
    [53.3, mix(f('proud', { look: -0.6, smile: 0.55 })), 0.4],
  ],
  extra(t, P) { if (t > 53.4 && t < 54.6) P.face.nod = (P.face.nod ?? 0) + Math.sin((t - 53.4) * 2 * Math.PI * 1.6) * 1.2; } });

// ================================================================== K: MI5 hunts a spy who isn't there. Knock, knock: Juan
TRACKS.push({ name: 'mi5a_K', outfit: CAST.mi5a, t0: 56.25, t1: 73.4, speaker: null, plan: PK.mi5a_K, blinkSeed: 47, seed: 6,
  keys: [
    [56.25, mix(f('worry', { look: 0.4 }), H([10, -24, -1], [-26, 12, 1]), { dir: -1 })],               // at the map
    [59.6, mix(f('stern', { look: -0.3 }), H([4, -38, 1], [-24, 6, 1])), 0.4],
    [62.4, mix(f('worry', { look: 0.5 }), H([10, -24, -1], [-26, 16, 1])), 0.5],
    [67.4, mix(f('shock', { look: -0.6, open: 0.2, wide: 0.5 }), REST, { dir: 1 }), 0.3],              // the knock
  ] });
TRACKS.push({ name: 'mi5b_K', outfit: CAST.mi5b, t0: 56.25, t1: 73.4, speaker: null, plan: PK.mi5b_K, blinkSeed: 53, seed: 8,
  keys: [
    [56.25, mix(f('worry', { look: -0.2, gy: -0.3 }), H([10, -22, 1], [-6, 14, 1]), { dir: 1, prop: 'phone' })],
    [60.6, mix(f('stern', { look: -0.15 })), 0.4],
    [63.2, mix(f('worry', { look: 0.1 }), H([10, -22, 1], [-16, -20, 1]), { prop: null }), 0.4],
    [67.3, mix(f('shock', { look: -0.6, wide: 0.6, open: 0.2 })), 0.25],
  ],
  extra(t, P) { if (t < 60) P.face.nod = (P.face.nod ?? 0) + Math.sin(t * 2 * Math.PI * 0.9) * 0.8; } });
TRACKS.push({ name: 'juan_K', outfit: CAST.juan, t0: 56.25, t1: 73.4, speaker: null, plan: PK.juan_K, blinkSeed: 19, seed: 1,
  keys: [
    [56.25, mix(f('calm', { look: -0.3, smile: 0.4 }), REST, { dir: -1 })],
    [69.5, mix(f('smirk', { look: -0.35 }), REST, { dir: -1 }), 0.3],
    [70.9, mix(f('sly', { look: -0.2, gx: 0.2 })), 0.4],
  ],
  extra(t, P) { hatTip(P, t, 69.7); } });
