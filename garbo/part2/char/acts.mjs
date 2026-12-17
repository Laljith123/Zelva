// Part 2 acting. Keys: [t, pose, ease s]. Characters face LEFT unless dir: 1. look -1 profile .. 0 front .. +1 back to us.
import { CAST } from './cast.mjs';
import { PLAN, f, H, mix, REST, HIPS, POCKETS, DESK, WRITE, POINT, OPEN, SHRUG, ear, beats } from './acting.mjs';
const PK = PLAN('K'), PH = PLAN('H'), PB = PLAN('B'), PR = PLAN('R'), PA = PLAN('A');
export const TRACKS = [];
const END = 75.66;
const pulse = (t, t0, d) => (t > t0 && t < t0 + d) ? Math.sin((t - t0) / d * Math.PI) : 0;

// ================================================================== K: MI5, 1942. 'Then let's make it bigger.' Codename Garbo; Juan bows
TRACKS.push({ name: 'juan_K', outfit: CAST.juan_bare, t0: 0, t1: 13.2, speaker: null, plan: PK.juan_K, blinkSeed: 11, seed: 1,
  keys: [
    [0, mix(f('worry', { look: -0.55, smile: 0.1 }), POCKETS, { dir: 1 })],
    [4.9, mix(f('amazed', { look: -0.6, smile: 0.3 }), REST), 0.35],                               // they want him
    [7.6, mix(f('delight', { look: -0.55, teeth: 1 }), OPEN), 0.35],
    [10.4, mix(f('proud', { look: -0.15, smile: 0.7 }), H([6, -30, 1], [-20, -12, 1]), { lean: 0 }), 0.4],   // to us: the actor
    [10.9, mix(f('proud', { look: -0.1, lidL: 0.4, lidR: 0.4 }), H([6, -30, 1], [-22, -18, 1]), { lean: 22 }), 0.35],   // a deep bow
    [11.9, mix(f('sly', { look: -0.15, gx: 0.2 }), REST, { lean: 0 }), 0.45],
  ] });
TRACKS.push({ name: 'harris_K', outfit: CAST.harris, t0: 0, t1: 13.2, speaker: 'harris', plan: PK.harris_K, blinkSeed: 23, seed: 3,
  keys: [
    [0, mix(f('focus', { look: -0.55, gy: -0.3, smile: 0.2 }), H([10, -16, 1], [-16, 4, 1]), { dir: -1, prop: 'letter' })],   // reading the file
    [4.6, mix(f('amazed', { look: -0.6, smile: 0.5 }), H([10, -16, 1], [-16, 2, 1])), 0.35],
    [6.6, mix(f('delight', { look: -0.6, teeth: 1 }), OPEN, { prop: null }), 0.35],               // let's make it bigger
    [9.2, mix(f('proud', { look: -0.5, smile: 0.6 }), REST), 0.4],
    [10.9, mix(f('joy', { look: -0.55, open: 0.2 }), REST), 0.3],                                   // laughs at the bow
  ],
  extra(t, P) { beats(P, t, 6.8, 8.8, 5, 1.6); } });
TRACKS.push({ name: 'mi5a_K', outfit: CAST.mi5a, t0: 0, t1: 13.2, speaker: null, plan: PK.mi5a_K, blinkSeed: 47, seed: 6,
  keys: [
    [0, mix(f('calm', { look: -0.2, smile: 0.2 }), POCKETS, { dir: 1 })],
    [5.4, mix(f('amazed', { look: -0.3 }), POCKETS), 0.4],
    [11.0, mix(f('joy', { look: -0.3, open: 0.15 }), POCKETS), 0.4],
  ] });

// ================================================================== H: the board of 27 ghosts. One dies; 'Poor man. His widow will need money.'
TRACKS.push({ name: 'juan_H', outfit: CAST.juan_bare, t0: 13.2, t1: 31.3, speaker: 'juan', plan: PH.juan_H, blinkSeed: 13, seed: 1,
  keys: [
    [13.2, mix(f('focus', { look: 0.85, smile: 0.3 }), H([10, -24, -1], [-26, 14, 1]), { dir: 1 })],   // back to us, pinning cards
    [16.4, mix(f('focus', { look: 0.8 }), H([10, -24, -1], [-22, 22, 1])), 0.5],
    [19.6, mix(f('sly', { look: -0.1, gx: 0.2 }), HIPS), 0.48],                                         // turns to us
    [21.0, mix(f('focus', { look: 0.7, gy: 0.4 }), H([10, -24, -1], [-12, 32, 1])), 0.45],            // up to one card...
    [21.6, mix(f('smirk', { look: 0.6 }), H([10, -24, -1], [-12, 20, 1]), { prop: 'photo' }), 0.25],  // ...and takes it down
    [23.6, mix(f('sad', { look: -0.15, gy: -0.3, smirk: 0.4 }), H([10, -10, 1], [-14, 6, 1]), { prop: 'newspaper' }), 0.45],   // the obituary
    [26.5, mix(f('sad', { look: -0.05, gy: 0, smirk: 0.3, browL: [2.2, 0.9], browR: [2.2, -0.9] }), H([10, -10, 1], [-14, 4, 1])), 0.3],
    [29.1, mix(f('sly', { look: -0.15, gx: 0.3, smile: 0.5 }), REST, { prop: null }), 0.4],
  ],
  extra(t, P) { P.face.hy = (P.face.hy ?? 0) - pulse(t, 27.6, 0.7) * 0.8; } });
TRACKS.push({ name: 'harris_H', outfit: CAST.harris, t0: 13.2, t1: 31.3, speaker: null, plan: PH.harris_H, blinkSeed: 29, seed: 3,
  keys: [
    [13.2, mix(f('calm', { look: 0.7, smile: 0.3 }), POCKETS, { dir: -1 })],
    [19.8, mix(f('calm', { look: -0.5, smile: 0.35 }), POCKETS), 0.45],
    [24.0, mix(f('amazed', { look: -0.55 }), POCKETS), 0.4],
    [29.2, mix(f('joy', { look: -0.5, open: 0.25 }), H([10, -24, -1], [-10, -24, -1])), 0.3],           // can't help laughing
  ],
  extra(t, P) { if (t > 29.3 && t < 31) P.face.hy = (P.face.hy ?? 0) + Math.abs(Math.sin((t - 29.3) * 2 * Math.PI * 2.2)) * 1.0; } });

// ================================================================== B: Berlin, 1944. 'Garbo. Where will they land?'
TRACKS.push({ name: 'officer_B', outfit: CAST.officer, t0: 31.3, t1: 38.5, speaker: null, plan: PB.officer_B, blinkSeed: 41, seed: 2,
  keys: [
    [31.3, mix(f('worry', { look: -0.1, gy: -0.6 }), DESK, { dir: 1, lean: 12 })],                     // over the map table
    [33.8, mix(f('stern', { look: -0.05, gy: 0 }), DESK, { lean: 4 }), 0.4],                           // but where?
    [35.6, mix(f('worry', { look: -0.55 }), REST, { lean: 0 }), 0.4],
  ] });
TRACKS.push({ name: 'federico_B', outfit: CAST.federico, t0: 31.3, t1: 38.5, speaker: 'federico', plan: PB.federico_B, blinkSeed: 31, seed: 5,
  keys: [
    [31.3, mix(f('stern', { look: -0.4 }), REST, { dir: -1 })],
    [35.0, mix(f('stern', { look: -0.2, gy: 0 }), ear, { prop: 'phone' }), 0.4],                        // picks up the telephone
    [36.1, mix(f('worry', { look: -0.15, gx: 0.2 }), ear), 0.3],
  ],
  extra(t, P) { beats(P, t, 36.3, 38.1, 0, 1); P.hands.B[1] += pulse(t, 36.5, 1.4) * 8; } });

// ================================================================== R: the radio room. 500 messages; 3 a.m.; 'I warned you!'; Calais; a message about Juan
TRACKS.push({ name: 'juan_R', outfit: CAST.juan_radio, t0: 38.5, t1: END, speaker: 'juan', plan: PR.juan_R, blinkSeed: 17, seed: 1,
  keys: [
    [38.5, mix(f('focus', { look: -0.45, gy: -0.5 }), H([12, -22, 1], [-16, -22, 1]), { dir: 1, lean: 6 })],   // tapping the key
    [44.0, mix(f('sly', { look: -0.2, gy: -0.3 }), H([12, -22, 1], [-16, -22, 1]), { lean: 6 }), 0.5],
    [46.4, mix(f('focus', { look: -0.5, gy: -0.4 }), ear, { lean: 4 }), 0.4],                           // 3 a.m.: sends the warning, listens
    [49.0, mix(f('worry', { look: -0.35 }), ear, { lean: 0 }), 0.6],                                   // no answer... no answer
    [51.6, mix(f('angry', { look: -0.05, open: 0.4 }), SHRUG, { dir: -1, lean: 0 }), 0.3],               // I warned you!
    [53.0, mix(f('angry', { look: -0.1, browL: [2.4, 0.6], browR: [2.4, -0.6], smile: -0.3 }), OPEN), 0.3],   // why does no one listen?
    [54.6, mix(f('sly', { look: -0.4, gy: -0.4, smile: 0.3 }), WRITE, { dir: 1, lean: 8, prop: 'pencil' }), 0.5],   // the masterpiece
    [58.0, mix(f('smirk', { look: -0.3, gy: -0.3 }), H([12, -22, 1], [-16, -22, 1]), { prop: null }), 0.4],
    [61.0, mix(f('sly', { look: -0.15, gx: 0.2 }), REST, { lean: 0 }), 0.4],
    [68.6, mix(f('calm', { look: -0.45, smile: 0.3 }), ear, { lean: 4 }), 0.1],                         // a message from Berlin
    [70.2, mix(f('focus', { look: -0.4, gy: -0.2 }), ear), 0.4],
    [71.6, mix(f('shock', { look: -0.1 }), ear, { lean: 0 }), 0.25],                                    // about him
  ],
  extra(t, P) {
    for (const [a, b] of [[38.6, 45.8], [55.8, 57.9]]) if (t > a && t < b) P.hands.F[1] += (Math.sin(t * 2 * Math.PI * 7) > 0.2 ? 2.5 : 0);   // morse
    if (t > 54.8 && t < 57.8) P.hands.F[0] += Math.sin(t * 2 * Math.PI * 2.4) * 2;
  } });
TRACKS.push({ name: 'harris_R', outfit: CAST.harris, t0: 38.5, t1: END, speaker: null, plan: PR.harris_R, blinkSeed: 29, seed: 3,
  keys: [
    [38.5, mix(f('calm', { look: -0.6, smile: 0.3 }), POCKETS, { dir: 1 })],
    [46.0, mix(f('worry', { look: -0.55 }), H([10, -24, -1], [-10, -24, -1])), 0.5],
    [51.8, mix(f('worry', { look: -0.6, smile: -0.1 }), SHRUG), 0.35],
    [55.0, mix(f('amazed', { look: -0.55, smile: 0.5 }), POCKETS), 0.4],
    [69.2, mix(f('worry', { look: -0.6 }), POCKETS), 0.4],
    [71.6, mix(f('shock', { look: -0.6, wide: 0.5 }), REST), 0.3],
  ] });

// ================================================================== A: Calais. Soldiers watch an empty sea
for (const [i, cfg] of [[0, { pose: H([6, 18, 1], [-4, 20, 1]), look: 0.9 }], [1, { pose: HIPS, look: 0.85 }], [2, { pose: POCKETS, look: 0.75 }]])
  TRACKS.push({ name: `soldier${i}_A`, outfit: CAST.soldier, t0: 61.6, t1: 68.6, speaker: null, plan: PA[`soldier${i}_A`], blinkSeed: 61 + i * 3, seed: 9 + i,
    keys: [
      [61.6, mix(f('stern', { look: cfg.look }), cfg.pose, { dir: i % 2 ? 1 : -1 })],
      [65.0 + i * 0.5, mix(f('bored', { look: cfg.look - 0.15 }), cfg.pose), 0.6],
    ] });
