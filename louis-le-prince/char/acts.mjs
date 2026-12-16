// The acting for the Louis Le Prince sample (Dijon station, 0..5 s). Narrator only, so no lip sync.
// Keys: [t, pose, ease seconds]. Hands are targets from the shoulders in card cm: [dx, dy, elbow bend]. Characters face LEFT (-x).
// look: -1 profile left .. 0 front .. +1 turned away; gx/gy pupils; browL/R [height, tilt(+ inner up = worry, - = angry)].
import fs from 'fs';
import { CAST } from './cast.mjs';
const PLAN = n => { try { return JSON.parse(fs.readFileSync(`/home/user/cj/char/plan_${n}.json`)); } catch { return {}; } };
const PS = PLAN('S'), PG = PLAN('G'), PT = PLAN('T'), PP = PLAN('P'), PE = PLAN('E'), PC = PLAN('C');

const F = {   // faces
  calm:   { look: -0.3, smile: 0.35, browL: [0.9, 0.08], browR: [0.9, -0.08], lidL: 0, lidR: 0, wide: 0, open: 0, sq: 0, press: 0, smirk: 0, teeth: 0, lidBL: 0, lidBR: 0, gy: 0, gx: 0, tilt: 0, blush: 0 },
  shock:  { smile: -0.4, browL: [4, 0.2], browR: [4, -0.2], wide: 1, open: 0.8, lidL: 0, lidR: 0, sq: 0, press: 0 },
  angry:  { smile: -0.6, browL: [-2.2, -0.7], browR: [-2.2, 0.7], wide: 0.15, sq: 0.35, lidL: 0.22, lidR: 0.22, open: 0 },
  stern:  { smile: -0.4, browL: [-1, -0.35], browR: [-1, 0.35], wide: 0, sq: 0.1, lidL: 0.2, lidR: 0.2, open: 0 },
  worry:  { smile: -0.35, browL: [1.6, 0.8], browR: [1.6, -0.8], wide: 0.25, sq: 0, lidL: 0.05, lidR: 0.05 },
  sad:    { smile: -0.5, browL: [1.2, 0.7], browR: [1.2, -0.7], wide: 0, lidL: 0.42, lidR: 0.42, sq: 0, open: 0 },
  resolve:{ smile: 0.1, browL: [-1, -0.35], browR: [-1, 0.35], wide: 0, lidL: 0.22, lidR: 0.22, press: 1, sq: 0.05 },
  focus:  { smile: 0.05, browL: [-0.6, -0.2], browR: [-0.4, 0.15], lidL: 0.3, lidR: 0.3, gy: -0.6, smirk: 0.25, press: 0 },
  delight:{ smile: 0.75, browL: [2.2, 0.1], browR: [2.2, -0.1], wide: 0.35, lidL: 0, lidR: 0, teeth: 1, press: 0, smirk: 0, sq: 0 },
  amazed: { smile: 0.45, browL: [3.2, 0.25], browR: [3.2, -0.25], wide: 0.75, lidL: 0, lidR: 0, open: 0.2, press: 0 },
  joy:    { smile: 1.0, browL: [2.5, 0.2], browR: [2.5, -0.2], wide: 0.2, lidBL: 0.5, lidBR: 0.5, teeth: 1, blush: 0.8, open: 0.25 },
  proud:  { smile: 0.6, browL: [0.8, 0], browR: [0.8, 0], lidL: 0.15, lidR: 0.15, wide: 0, blush: 0, open: 0, teeth: 0, lidBL: 0.2, lidBR: 0.2 },
  smirk:  { smile: 0.35, smirk: 0.8, browL: [3, 0.2], browR: [-0.6, 0.2], lidL: 0, lidR: 0.28, wide: 0, open: 0, teeth: 0 },
};
const f = (base, more = {}) => ({ face: { ...F[base], ...more } });
const H = (B, Fh, extra = {}) => ({ hands: { B, F: Fh }, ...extra });
const mix = (...ps) => { const o = {}; for (const p of ps) for (const [k, v] of Object.entries(p)) o[k] = (v && typeof v === 'object' && !Array.isArray(v) && o[k]) ? { ...o[k], ...v } : v; return o; };
const clapC = t => 0.5 + 0.5 * Math.sin(2 * Math.PI * 3.1 * t);

export const TRACKS = [];
const REST = H([4, -38, 1], [-3, -38, 1]);

// ------------------------------------------------------------------ Louis: strides along the train with his case, tips his hat to his brother, steps in, looks out
TRACKS.push({ name: 'louis_S', outfit: CAST.louis, t0: 0, t1: 4.98, speaker: null, plan: PS.louis_S, blinkSeed: 13, seed: 2,
  keys: [
    [0, mix(f('calm', { look: -0.35, smile: 0.25 }), H([4, -38, 1], [-4, -36, 1]), { dir: -1, prop: 'case' })],
    [1.6, mix(f('calm', { look: -0.15, gy: -0.1, smile: 0.3 })), 0.4],                                         // glances toward us as the camera finds him
    [2.4, mix(f('calm', { look: -0.45, smile: 0.25 })), 0.4],
    [3.0, mix(f('delight', { look: -0.35, teeth: 0, smile: 0.55, open: 0 }), H([4, -38, 1], [-9, -26, 1]), { dir: 1 }), 0.3],   // turns to Albert with a nod, lifts the case: off I go
    [3.4, mix(f('calm', { look: -0.3, smile: 0.45 }), H([4, -38, 1], [-4, -36, 1])), 0.25],
    [3.6, mix(f('calm', { look: -0.1, smile: 0.2 }), { dir: -1 }), 0.25],                                             // turns to the door
    [4.5, mix(f('worry', { look: -0.05, gx: 0, gy: 0.05, smile: -0.05, browL: [1.2, 0.9], browR: [1.2, -0.9] }), { carry: 0 }), 0.35],   // looks out of the window, straight at us
  ],
  blinks: [2.05, 4.55],
  extra(t, P) {
    if (t > 3.0 && t < 3.4) { const u = (t - 3.0) / 0.4; P.face.hy = -Math.sin(u * Math.PI) * 1.6; }               // a small bow with the tip
  } });

// ------------------------------------------------------------------ Albert: walks him to the train, waves him off
TRACKS.push({ name: 'albert_S', outfit: CAST.albert, t0: 0, t1: 4.98, speaker: null, plan: PS.albert_S, blinkSeed: 29, seed: 4,
  keys: [
    [0, mix(f('calm', { look: -0.4, smile: 0.35 }), REST, { dir: -1 })],
    [1.9, mix(f('calm', { look: -0.25, smile: 0.5, gy: 0.1 })), 0.4],
    [3.15, mix(f('delight', { look: -0.3, teeth: 0, smile: 0.6 }), H([4, -38, 1], [-24, 26, 1])), 0.3],             // waves
    [4.4, mix(f('worry', { look: -0.35, smile: 0.15, browL: [0.9, 0.4], browR: [0.9, -0.4] }), H([4, -38, 1], [-8, 8, 1])), 0.4],
  ],
  extra(t, P) { if (t > 3.3 && t < 4.5) P.hands.F[0] += Math.sin((t - 3.3) * 2 * Math.PI * 2.2) * 7; } });

// ------------------------------------------------------------------ a porter down the platform, a lady walking away
TRACKS.push({ name: 'porter_S', outfit: CAST.porter, t0: 0, t1: 4.98, speaker: null, plan: PS.porter_S, blinkSeed: 37, seed: 6,
  keys: [[0, mix(f('calm', { look: -0.6, gy: -0.4 }), H([-4, -14, 1], [-22, -12, 1]), { dir: 1, lean: 8, carry: 1 })]],
  extra(t, P) { P.hands.F[1] += Math.sin(t * 3.1) * 3; P.hands.B[1] += Math.sin(t * 3.1 + 0.6) * 3; } });
TRACKS.push({ name: 'lady_S', outfit: CAST.lady, t0: 0, t1: 4.98, speaker: null, plan: PS.lady_S, blinkSeed: 41, seed: 8,
  keys: [[0, mix(f('calm', { look: 0.2 }), REST, { dir: 1 })]] });


// ================================================================== G: the garden at Roundhay, October 1888 (5.0 .. 21.6)
const crank = (t, on) => on ? [-22 + Math.cos(t * 2 * Math.PI * 2) * 4.5, -6 + Math.sin(t * 2 * Math.PI * 2) * 4.5, 1] : null;
TRACKS.push({ name: 'louis_G', outfit: CAST.louis, t0: 5.0, t1: 21.6, speaker: 'louis', plan: PG.louis_G, blinkSeed: 17, seed: 3,
  keys: [
    [5.0, mix(f('focus', { look: -0.45, smile: 0.3, gy: 0, smirk: 0.2 }), H([-20, 2, 1], [-22, -6, 1]), { dir: 1, carry: 1 })],
    [6.6, mix(f('focus', { look: -0.85, smile: 0.35, gy: -0.1 })), 0.5],                                  // side on, eye on his family
    [8.2, mix(f('calm', { look: 0.75, smile: 0.4 })), 0.5],                                                // we see his back as we pass behind him
    [10.1, mix(f('delight', { look: -0.35, teeth: 0, smile: 0.6, open: 0 }), H([4, -38, 1], [-12, 12, 1]), { carry: 0 }), 0.3],   // steps out and calls to them
    [11.3, mix(f('joy', { look: -0.3, open: 0, blush: 0 }), H([4, -38, 1], [-14, 14, 1])), 0.25],
    [12.4, mix(f('focus', { look: 0.75, smile: 0.35, smirk: 0 }), H([-20, 2, 1], [-22, -6, 1]), { carry: 1 }), 0.35],   // back to the crank
    [17.2, mix(f('proud', { look: -0.5, smile: 0.55 })), 0.4],                                            // the last turns: done
    [17.75, mix(f('calm', { look: -0.4, smile: 0.45 }), REST, { carry: 0 }), 0.3],
    [18.55, mix(f('proud', { look: -0.05, gy: -0.45, gx: 0, smile: 0.5 }), H([10, -30, 1], [-10, -30, 1]), { crouch: 0.6, lean: 10, carry: 1 }), 0.4],   // bends over the case
    [19.7, mix(f('amazed', { look: -0.05, gy: -0.45, smile: 0.55, open: 0, wide: 0.3, browL: [2, 0.2], browR: [2, -0.2] })), 0.5],   // his camera, packed for America
    [20.55, mix(f('resolve', { look: -0.05, gy: -0.5, smile: 0.35, press: 0.6 }), H([12, -16, 1], [-12, -16, 1]), { crouch: 0.75, lean: 14 }), 0.3],   // takes the lid
    [21.1, mix(H([10, -40, 1], [-10, -40, 1])), 0.15],                                                     // and shuts it
  ],
  blinks: [7.0, 9.4, 13.6, 16.2, 19.0],
  extra(t, P) {
    const c = crank(t, (t < 10.15) || (t > 12.9 && t < 17.7)); if (c) P.hands.F = c;
    if (t > 18.6 && t < 20.5) P.face.hy = Math.sin((t - 18.6) * 2.2) * 0.8;
  } });
// the family: they only walk round and round; Harriet glances at the lens when he calls, and laughs
const walker = (name, outfit, seed, keys, extra) => TRACKS.push({ name, outfit, t0: 5.0, t1: 21.6, speaker: null, plan: PG[name], blinkSeed: seed, seed, keys, extra });
walker('adolphe_G', CAST.adolphe, 51, [[5.0, mix(f('delight', { look: -0.35, teeth: 0, smile: 0.6 }), REST, { dir: -1 })], [11.9, mix(f('joy', { look: -0.25, open: 0 })), 0.3], [13.0, mix(f('delight', { look: -0.35, teeth: 0, smile: 0.55 })), 0.4]]);
walker('sarah_G', CAST.sarah, 53, [[5.0, mix(f('calm', { look: -0.35, smile: 0.45 }), H([6, -30, 1], [-2, -28, 1]), { dir: -1 })], [11.95, mix(f('delight', { look: -0.3, teeth: 0, smile: 0.6 })), 0.3], [13.4, mix(f('calm', { look: -0.35, smile: 0.5 })), 0.4]]);
walker('joseph_G', CAST.joseph, 57, [[5.0, mix(f('calm', { look: -0.35, smile: 0.4 }), REST, { dir: -1 })], [12.0, mix(f('joy', { look: -0.3, open: 0, blush: 0.3 })), 0.3], [13.3, mix(f('calm', { look: -0.35, smile: 0.45 })), 0.4]]);
walker('harriet_G', CAST.harriet, 59, [
  [5.0, mix(f('calm', { look: -0.35, smile: 0.45 }), REST, { dir: -1 })],
  [11.8, mix(f('delight', { look: -0.02, gx: 0, gy: 0, teeth: 0, smile: 0.6 })), 0.2],                     // looks right at the lens
  [12.2, mix(f('joy', { look: -0.55, open: 0.1 }), H([4, -38, 1], [-6, 10, 1])), 0.2],                      // caught: laughs, hand to her mouth
  [13.2, mix(f('delight', { look: -0.4, teeth: 0, smile: 0.6 }), REST), 0.4]]);

// the train: Louis smiles down into his open case, "Next stop, Paris. Then America.", then turns away to the window seat
TRACKS.push({ name: 'louis_T', outfit: CAST.louis, t0: 21.6, t1: 28.0, speaker: 'louis', plan: PT.louis_T, blinkSeed: 19, seed: 5,
  keys: [
    [21.6, mix(f('calm', { look: -0.05, gy: -0.5, gx: 0, smile: 0.4 }), H([10, -30, 1], [-10, -30, 1]), { lean: 8 })],
    [21.95, mix(f('delight', { look: -0.05, gy: -0.5, gx: 0, teeth: 0, smile: 0.55 })), 0.3],                   // the lid opens on his face
    [23.3, mix(f('proud', { look: -0.05, gy: -0.15, gx: 0, smile: 0.55 }), REST, { lean: 3 }), 0.5],           // "Then America." eyes come up to us
    [24.4, mix(f('calm', { look: -0.3, smile: 0.45 })), 0.3],
    [25.4, mix(f('calm', { look: 0.4, smile: 0.35 })), 0.4],
  ],
  blinks: [23.0, 26.4] });

// ================================================================== P: Paris, the porter finds the empty compartment (28.0 .. 35.4)
TRACKS.push({ name: 'porter_P', outfit: CAST.porter, t0: 28.0, t1: 35.4, speaker: 'porter', plan: PP.porter_P, blinkSeed: 43, seed: 9,
  keys: [
    [28.0, mix(f('calm', { look: -0.35, smile: 0.2 }), REST)],
    [28.55, mix(f('calm', { look: -0.2, smile: 0.25, gy: 0.15, browL: [1.4, 0.1], browR: [1.4, -0.1] }), H([4, -38, 1], [-8, 16, 1])), 0.3],   // "Monsieur?", hand at his mouth
    [29.6, mix(f('calm', { look: -0.1, smile: 0.1, gy: 0.2, browL: [1.8, 0.3], browR: [1.8, -0.3] })), 0.3],                                     // "Monsieur Le Prince?"
    [29.95, mix(f('calm', { look: 0.45, smile: 0 }), H([4, -38, 1], [-24, -4, 1]), { lean: 4 }), 0.25],                                            // takes the handle
    [30.45, mix(H([4, -38, 1], [-30, -2, 1]), { lean: 0 }), 0.3],                                                                                  // swings the door open
    [30.9, mix(f('worry', { look: 0.55, smile: -0.15 }), REST, { lean: 8 }), 0.35],                                                               // peers in
    [31.7, mix(f('shock', { look: 0.5, open: 0.35 }), H([4, -38, 1], [-6, -10, 1])), 0.3],                                                         // nobody there
  ],
  blinks: [29.2, 32.6] });

// ================================================================== E: Edison's Kinetoscope, 1891 (35.4 .. 42.0)
const CLAP = H([-16, -14, 1], [-12, -15, 1]);
const clapping = (a, b) => (t, P) => { if (t > a && t < b) { const c = clapC(t); P.hands.B[0] = -19 + 6 * c; P.hands.F[0] = -6 - 7 * c; } };
const FL1 = 40.25;
TRACKS.push({ name: 'edison_E', outfit: CAST.edison, t0: 35.4, t1: 42.0, speaker: null, plan: PE.edison_E, blinkSeed: 61, seed: 11,
  keys: [
    [35.4, mix(f('proud', { look: -0.25, smile: 0.5 }), H([4, -38, 1], [-24, -10, 1]), { dir: 1 })],            // hand on his cabinet
    [38.2, mix(f('proud', { look: -0.08, gx: 0, smile: 0.65, browL: [1.4, 0], browR: [0.6, 0] })), 0.4],           // to us: his moving pictures
    [FL1, mix(f('proud', { look: -0.1, lidL: 0.55, lidR: 0.55, smile: 0.6 })), 0.08],                              // squints in the flash
    [FL1 + 0.45, mix(f('joy', { look: -0.15, open: 0, blush: 0 }), H([4, -38, 1], [-14, 30, 1])), 0.3],           // raises his hand to the applause
    [41.3, mix(f('smirk', { look: -0.1, gx: 0, smile: 0.5 }), H([4, -38, 1], [-12, 34, 1])), 0.35],
  ],
  blinks: [37.1, 39.6],
  extra(t, P) { if (t > FL1 + 0.5 && t < 41.9) P.hands.F[0] += Math.sin((t - FL1) * 2 * Math.PI * 1.6) * 6; } });
TRACKS.push({ name: 'visitor2_E', outfit: CAST.visitor2, t0: 35.4, t1: 42.0, speaker: null, plan: PE.visitor2_E, blinkSeed: 63, seed: 13,
  keys: [
    [35.4, mix(f('amazed', { look: -0.55, gy: -0.6, gx: -0.4, open: 0.15 }), H([-12, -8, 1], [-16, -6, 1]), { dir: -1, lean: 24, crouch: 0.25 })],   // at the peephole
    [38.9, mix(f('delight', { look: -0.5, gy: -0.6, gx: -0.4, teeth: 0, smile: 0.7 })), 0.4],
    [39.9, mix(f('delight', { look: -0.3, gy: 0, gx: 0, teeth: 1, smile: 0.75 }), CLAP, { lean: 0, crouch: 0 }), 0.35],                      // straightens up, claps
  ],
  blinks: [36.6, 41.2],
  extra: clapping(40.3, 41.9) });
TRACKS.push({ name: 'visitor1_E', outfit: CAST.visitor1, t0: 35.4, t1: 42.0, speaker: null, plan: PE.visitor1_E, blinkSeed: 67, seed: 15,
  keys: [
    [35.4, mix(f('calm', { look: -0.45, smile: 0.3, gx: -0.3 }), H([4, -38, 1], [-6, -26, 1]), { dir: -1 })],                                // waits his turn
    [37.8, mix(f('calm', { look: -0.35, smile: 0.45, gx: -0.4, browL: [1.6, 0], browR: [1.6, 0] })), 0.4],
    [40.05, mix(f('delight', { look: -0.35, teeth: 0, smile: 0.6 }), CLAP), 0.3],
  ],
  blinks: [36.2, 39.0, 41.5],
  extra: clapping(40.15, 41.95) });
TRACKS.push({ name: 'reporter_E', outfit: CAST.reporter, t0: 35.4, t1: 42.0, speaker: null, plan: PE.reporter_E, blinkSeed: 69, seed: 17,
  keys: [
    [35.4, mix(f('focus', { look: 0.35, gy: 0 }), H([-10, 38, 1], [-24, -8, 1]), { dir: 1 })],                                              // flash tray up, hand on the bulb
    [FL1, mix(f('focus', { look: 0.35, lidL: 0.6, lidR: 0.6 })), 0.05],
    [FL1 + 0.4, mix(f('delight', { look: 0.2, teeth: 0, smile: 0.5 })), 0.3],
    [41.6, mix(f('focus', { look: 0.35, lidL: 0.6, lidR: 0.6 })), 0.2],
  ],
  blinks: [37.9] });

// ================================================================== C: the courtroom, 1898 (42.0 .. 51.8); everyone is gone at 49.2
TRACKS.push({ name: 'adolphe_C', outfit: CAST.adolphe, t0: 42.0, t1: 49.2, speaker: 'adolphe', plan: PC.adolphe_C, blinkSeed: 71, seed: 19,
  keys: [
    [42.0, mix(f('worry', { look: -0.3, smile: -0.1, gx: -0.3 }), H([-10, -14, 1], [-16, -14, 1]), { dir: -1 })],               // hands on the rail
    [44.6, mix(f('resolve', { look: -0.15, gx: 0, smile: 0 })), 0.4],
    [45.8, mix(f('resolve', { look: -0.08, gx: 0, browL: [0.6, 0.45], browR: [0.6, -0.45] }), H([4, -38, 1], [-14, 4, 1])), 0.3],   // "My father filmed it first."
    [47.25, mix(f('stern', { look: -0.45, gx: -0.5, browL: [0.2, -0.3], browR: [0.2, 0.3] }), H([4, -38, 1], [-34, 16, 1])), 0.25],   // points at the frames
    [48.2, mix(f('angry', { look: -0.15, gx: 0, sq: 0.2 }), H([4, -38, 1], [-14, 8, 1])), 0.25],                                  // "Two years before Edison!"
  ],
  blinks: [43.3, 46.9],
  extra(t, P) { if (t > 48.2 && t < 48.9) P.hands.F[1] += Math.sin((t - 48.2) * 2 * Math.PI * 2.5) * 4; } });
TRACKS.push({ name: 'judge_C', outfit: CAST.judge, t0: 42.0, t1: 49.2, speaker: null, plan: PC.judge_C, blinkSeed: 73, seed: 21,
  keys: [
    [42.0, mix(f('stern', { look: -0.15, gy: -0.2 }), H([-8, -14, 1], [-12, -14, 1]))],
    [46.0, mix(f('stern', { look: 0.25, gx: 0.6, gy: -0.1 })), 0.5],               // turns to the witness
    [48.4, mix(f('stern', { look: 0.25, gx: 0.6, browL: [1.4, -0.2], browR: [1.4, 0.2] })), 0.3],
  ],
  blinks: [44.0, 47.4] });
TRACKS.push({ name: 'lawyer_C', outfit: CAST.lawyer, t0: 42.0, t1: 49.2, speaker: null, plan: PC.lawyer_C, blinkSeed: 77, seed: 23,
  keys: [
    [42.0, mix(f('calm', { look: -0.3, smile: 0.1 }), H([-4, -30, 1], [-10, -24, 1]))],
    [44.4, mix(f('calm', { look: 0.4, smile: 0.1 }), H([4, -38, 1], [-24, -2, 1])), 0.4],   // turns to the stand: "tell the court"
    [45.6, mix(f('calm', { look: 0.45, smile: 0.05 }), REST), 0.4],
    [47.4, mix(f('worry', { look: 0.4, gx: -0.5 })), 0.4],
  ],
  blinks: [43.0, 46.2, 48.5] });

export const CROWD_SRC = [];
