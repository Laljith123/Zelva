// The acting: sparse keys per character, timed to the Cartesia voices (see audio/timeline.py).
// Keys: [t, pose, ease seconds]. Hands are targets from the shoulders in card cm: [dx, dy, elbow bend]. Characters face LEFT (-x).
// look: -1 profile left .. 0 front .. +1 turned away; gx/gy pupils; browL/R [height, tilt(+ inner up = worry, - = angry)].
import fs from 'fs';
import { CAST } from './cast.mjs';
const PLAN = n => { try { return JSON.parse(fs.readFileSync(`/home/user/cj/char/plan_${n}.json`)); } catch { return {}; } };
const PA = PLAN('A'), PB = PLAN('B');

const F = {   // faces
  calm:   { look: -0.3, smile: 0.25, browL: [0, 0], browR: [0, 0], lidL: 0.1, lidR: 0.1, wide: 0, open: 0, sq: 0, press: 0, smirk: 0, teeth: 0, lidBL: 0, lidBR: 0, gy: 0, gx: 0, tilt: 0, blush: 0 },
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
const crankRev = t => { if (t < 33.9) return 0; const u = t - 33.9; return 1.15 * (u - 0.5 * (1 - Math.exp(-u / 0.5))); };
const clapC = t => 0.5 + 0.5 * Math.sin(2 * Math.PI * 3.1 * t);

export const TRACKS = [];

// ------------------------------------------------------------------ Josephine, house and shed
TRACKS.push({ name: 'jo_A', outfit: CAST.jo, t0: 0, t1: 41.9, speaker: 'jo', plan: PA.jo_A, blinkSeed: 11, seed: 1,
  keys: [
    [0, mix(f('calm'), H([4, -38, 1], [-3, -38, 1]), { dir: -1 })],
    [3.4, mix(f('calm', { smile: 0.35, look: -0.5 }))],
    [4.27, mix(f('shock', { look: -0.6, gy: -0.3 }), H([10, -20, 1], [-4, 19, 1]), { carry: 1, noblink: true }), 0.1],          // the crash
    [4.54, mix(f('angry', { look: -0.65, gy: -0.4 }), H([6, -28, -1], [-30, -14, 1]), { lean: 5, carry: 1, noblink: false }), 0.18],   // "No! That's the family china!"
    [5.5, mix(f('angry', { look: -0.6, gy: -0.6, browL: [-2.6, -0.8], browR: [-2.6, 0.8] }), H([6, -28, -1], [-34, -8, 1])), 0.2],
    [6.75, mix(f('stern', { look: -0.55, gy: -0.6 }), H([-9, -18, 1], [12, -19, 1]), { lean: 0, carry: 0 }), 0.35],                // arms folded while the maid speaks
    [8.0, mix(f('worry', { look: -0.5, gy: -0.7, smile: -0.25 })), 0.6],
    [9.05, mix(f('stern', { look: -0.6, gy: -0.1 }), H([4, -38, 1], [-3, -38, 1])), 0.3],
    [11.55, mix(f('worry', { look: -0.7, gy: 0.3 }), H([2, -30, 1], [-28, 4, 1]), { dir: -1 }), 0.3],                               // reaches for a plate on the dresser
    [12.05, mix(f('sad', { look: -0.2, gy: -0.55, lidL: 0.3, lidR: 0.3 }), H([-12, -16, 1], [-24, -10, 1]), { prop: 'plate_chip', dir: 1 }), 0.3],
    [12.35, { face: { tilt: 0.09 } }, 0.15], [12.65, { face: { tilt: -0.08 } }, 0.15], [12.95, { face: { tilt: 0.05 } }, 0.15], [13.2, { face: { tilt: 0 } }, 0.2],   // "again, and again"
    [13.3, mix(f('stern', { look: -0.3, gy: 0 }), H([4, -38, 1], [-3, -38, 1]), { prop: null }), 0.25],
    [13.51, mix(f('resolve', { look: -0.25, press: 0 })), 0.25],                                                                       // "If nobody will build a machine for this..."
    [15.35, mix(f('resolve', { look: 0.05, smirk: 0.45, smile: 0.3, browL: [1.8, 0], browR: [-0.6, 0.3], press: 0 }), H([4, -38, 1], [-12, 14, 1]), { carry: 0.7 }), 0.25],  // "...I'll build it myself."
    [16.7, mix(f('resolve', { look: -0.2, press: 0 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],
    [17.6, mix(f('sad', { look: 0.35, gy: 0.65 }), H([-6, -24, 1], [-10, -24, 1]), { carry: 1 }), 0.5],                               // at the portrait
    [19.4, mix(f('sad', { look: 0.3, gy: 0.5, lidL: 0.55, lidR: 0.55 })), 0.8],
    [20.2, mix(f('worry', { look: -0.1, gy: -0.3 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],
    [21.95, mix(f('worry', { look: 0.1, gy: -0.5 }), H([2, -32, 1], [-24, -16, 1]), { carry: 1 }), 0.3],                               // picks up a bill
    [22.3, mix(f('worry', { look: 0.0, gy: -0.25, open: 0.15, browL: [2.2, 0.9], browR: [2.2, -0.9] }), H([2, -32, 1], [-16, 4, 1]), { prop: 'letter' }), 0.3],
    [23.2, mix(f('resolve', { look: -0.1, gy: 0 }), H([2, -32, 1], [-16, 2, 1])), 0.2],                                               // sets her jaw
    [23.6, mix(f('resolve', { look: -0.2, press: 0, smile: 0.2 }), H([4, -38, 1], [-3, -38, 1]), { prop: null, carry: 0 }), 0.25],
    [28.5, mix(f('focus', { look: -0.1 }), H([-4, -14, 1], [-36, -12, 1]), { prop: 'tape', carry: 1 }), 0.35],                         // measures the plates
    [29.8, mix(f('focus', { look: -0.2, gy: -0.4, smirk: 0.4 }), H([-6, -16, 1], [-26, -14, 1]), { prop: 'wire' }), 0.3],             // bends the wire racks
    [31.05, mix(f('delight', { look: 0.2, gy: 0.2 }), H([4, -38, 1], [-3, -38, 1]), { prop: null, carry: 0, dir: 1 }), 0.2],           // George: "Wheel's ready!"
    [32.75, mix(f('delight', { look: -0.35, open: 0.3, browL: [3, 0.1], browR: [3, -0.1] }), H([6, -26, 1], [-38, 7, 1]), { carry: 1, lean: 5 }), 0.15],   // "Turn it!"
    [33.7, mix(f('amazed', { look: -0.4, gy: -0.5 }), H([-4, 9, 1], [-11, 9, 1]), { lean: 2 }), 0.35],                                // watches the wheel spin
    [36.0, mix(f('amazed', { look: -0.45, gy: -0.6, smile: 0.6 })), 0.6],
    [37.6, mix(f('amazed', { look: -0.3, gy: -0.1 }), H([-2, 12, 1], [-12, 16, 1]), { prop: 'plate_up' }), 0.35],                    // lifts a clean plate
    [38.42, mix(f('amazed', { look: -0.15, gy: 0.3, smile: 0.5 })), 0.2],                                                              // "Not..."
    [39.05, { face: { browL: [3.8, 0.2], browR: [3.8, -0.2] } }, 0.12],                                                                // "...one..."
    [39.6, mix(f('joy', { look: 0.0, gy: 0.0 })), 0.25],                                                                               // "...chip." (to camera)
    [40.6, mix(f('joy', { look: -0.2, smile: 1, open: 0.45 })), 0.3],
  ],
  blinks: [9.1, 13.4, 20.1, 23.65, 28.45, 31.0, 40.0],
  extra(t, P, R) {
    P.outfit = t >= 17.0 ? CAST.jo_mourn : CAST.jo;                         // the wall wipe at 17.0 s hides the change of dress (time has passed)
    if (P.prop === 'wire') { P.hands.F[1] += Math.sin(t * 7) * 2.5; P.hands.B[0] += Math.sin(t * 7 + 1) * 2; }
    if (P.prop === 'tape') { P.hands.F[0] += Math.sin(t * 2.2) * 3; }
    if (t > 40.2) { P.face.hy = Math.sin(t * 22) * 0.8; }                  // laughing shake
  } });

// ------------------------------------------------------------------ the maid
TRACKS.push({ name: 'maid_A', outfit: CAST.maid, t0: 0, t1: 20.0, speaker: 'maid', plan: PA.maid_A, blinkSeed: 23, seed: 3,
  keys: [
    [0, mix(f('calm', { look: -0.55, gy: -0.6, smile: 0.35 }), H([-14, -18, 1], [-30, -20, 1]), { prop: 'plate', carry: 1, dir: -1 })],
    [2.9, mix(f('calm', { look: -0.3, gy: 0.5, smile: 0.4 })), 0.4],                                                // glances up at the window
    [3.72, mix(f('shock', { look: -0.55, gy: -0.7 }), H([-6, -26, 1], [-28, -30, 1]), { prop: null, noblink: true }), 0.08],   // it slips
    [4.27, mix({ face: { lidL: 0.7, lidR: 0.7, sq: 0.45, wide: 0.3, open: 0.4 } }, { crouch: 0.25, lean: -3 }), 0.08],          // flinch at the crash
    [4.7, mix(f('worry', { look: 0.25, gy: 0.2, wide: 0.6, browL: [2.6, 0.9], browR: [2.6, -0.9] }), H([-2, -24, 1], [-10, -22, 1]), { crouch: 0, lean: 0, dir: 1, noblink: false }), 0.25],   // turns to Josephine
    [6.0, mix({ crouch: 2.2, lean: 8 }, H([-10, -40, 1], [-20, -42, 1]), { dir: -1 }), 0.45],                        // kneels for the pieces
    [6.6, mix(f('worry', { look: 0.3, gy: 0.6 }), H([-8, -20, 1], [-18, -18, 1]), { prop: 'plate_chip', dir: 1, lean: 2 }), 0.3],   // holds up the chipped plate
    [6.87, mix(f('worry', { look: 0.35, gy: 0.7, smile: -0.45, browL: [2.8, 1.0], browR: [2.8, -1.0] })), 0.2],      // "Sorry, ma'am. It just slipped."
    [7.9, { face: { nod: 1.5 } }, 0.15], [8.2, { face: { nod: 0 } }, 0.25],
    [8.9, mix(f('sad', { look: 0.2, gy: -0.6 })), 0.4],
    [10.4, mix({ crouch: 0, lean: 0 }, H([-14, -18, 1], [-30, -20, 1]), { prop: 'cloth', dir: -1 }), 0.6],
    [11.0, mix(f('sad', { look: -0.55, gy: -0.6, lidL: 0.3, lidR: 0.3 })), 0.5],
  ],
  extra(t, P) {
    if (t < 3.6 && P.prop === 'plate') { P.hands.F[0] += Math.sin(t * 9) * 3; P.hands.F[1] += Math.cos(t * 9) * 1.5; P.hands.B[1] += Math.sin(t * 9 + 2) * 1.2; }   // scrubbing
    if (t > 11 && P.prop === 'cloth') { P.hands.F[0] += Math.sin(t * 6) * 3; }
  } });

// ------------------------------------------------------------------ George Butters, the mechanic
TRACKS.push({ name: 'george_A', outfit: CAST.george, t0: 24.0, t1: 41.9, speaker: 'george', plan: PA.george_A, blinkSeed: 31, seed: 5,
  keys: [
    [24, mix(f('focus', { look: -0.55, gy: -0.6 }), H([-20, -22, 1], [-30, -20, 1]), { carry: 1, dir: -1, lean: 6 })],
    [30.6, mix(f('calm', { look: -0.4, gy: 0.1, smile: 0.5 }), H([-4, -30, 1], [-20, -18, 1]), { lean: 0 }), 0.3],
    [31.05, mix(f('delight', { look: -0.45, gy: 0.2, smile: 0.85 }), H([10, -24, -1], [-34, 6, 1]), { lean: -2 }), 0.2],    // "Wheel's ready, Missus Cochran!"
    [32.7, mix(f('delight', { look: -0.5, smile: 0.6 }), H([-4, -30, 1], [-16, -20, 1])), 0.3],
    [33.2, { face: { nod: 2 } }, 0.12], [33.45, { face: { nod: 0 } }, 0.2],
    [33.7, mix(f('focus', { look: -0.5, gy: -0.3, smirk: 0, smile: 0.55, teeth: 1 }), H([-24, -22, 1], [-32, -24, 1]), { lean: 5 }), 0.25],   // grabs the crank
    [38.4, mix(f('proud', { look: -0.6, gy: 0.1, smile: 0.8 })), 0.4],
    [40.3, mix(f('joy', { look: -0.5 })), 0.3],
  ],
  extra(t, P) {
    if (t < 30.5) { P.hands.F[0] += Math.sin(t * 5) * 2.5; P.hands.F[1] += Math.sin(t * 3.3) * 1.5; }   // fiddling with the gears
    const r = crankRev(t);
    if (r > 0) { const a = 2 * Math.PI * r, k = Math.min(1, (t - 33.7) / 0.3); P.hands.F[1] += k * 7 * Math.sin(a); P.hands.B[1] += k * 7 * Math.sin(a); P.hands.F[0] += k * 2 * Math.cos(a); P.lean = (P.lean ?? 0) + k * 2 * Math.sin(a); }
    if (t > 40.2) P.face.hy = Math.sin(t * 20) * 0.7;
  } });

// ------------------------------------------------------------------ the fair: Josephine
TRACKS.push({ name: 'jo_B', outfit: CAST.jo, t0: 41.8, t1: 58.08, speaker: 'jo', plan: PB.jo_B, blinkSeed: 41, seed: 1,
  keys: [
    [41.8, mix(f('proud', { look: -0.3 }), H([8, -26, -1], [-30, -6, 1]), { carry: 1, dir: 1 })],                     // presents her machine
    [45.8, mix(f('proud', { look: -0.35, gy: 0.1, smile: 0.5 }), H([-6, -24, 1], [-10, -24, 1])), 0.4],
    [47.55, mix(f('joy', { look: -0.2, gy: 0.1 }), H([-3, 20, 1], [-10, 20, 1])), 0.18],                              // the ribbon: hands to cheeks
    [48.6, mix(f('delight', { look: -0.45 }), H([-6, -24, 1], [-10, -24, 1])), 0.4],
    [50.7, mix(f('proud', { look: -0.15 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],               // steps out toward us
    [51.72, { dir: -1 }, 0],                                                                                          // then turns to face the room
    [52.0, mix(f('proud', { look: -0.05, gy: -0.3 }), H([-10, -16, 1], [-20, -14, 1]), { prop: 'plate_chip', carry: 1 }), 0.35],   // the chipped plate
    [53.6, mix(f('sad', { look: 0.0, gy: -0.5, smile: 0.2, lidL: 0.3, lidR: 0.3 })), 0.6],
    [54.4, mix(f('proud', { look: 0.0, gy: -0.3 }), H([-6, -4, 1], [-16, -2, 1])), 0.4],                             // lifts it: "one chipped plate"
    [55.6, mix(f('smirk', { look: 0.0, gy: 0, gx: 0.1, smirk: 0.4, browL: [1, 0], browR: [0, 0], lidR: 0.1 })), 0.3], // looks at us
    [56.02, mix(f('smirk', { look: 0.05, gx: 0.15 }), { face: { tilt: 0.1 } }), 0.2],                                  // "You're welcome."
    [56.85, { face: { lidR: 1, lidBL: 0.45, smile: 0.7, sq: 0.15 } }, 0.05],                                          // wink
    [57.15, { face: { lidR: 0.25, lidBL: 0.15, smile: 0.55, sq: 0 } }, 0.12],
    [57.5, { face: { nod: 1.2, tilt: 0.05 } }, 0.2], [57.8, { face: { nod: 0 } }, 0.25],
  ],
  blinks: [43.2, 46.0, 50.6, 53.0],
  extra(t, P) { if (t > 47.55 && t < 48.6) P.face.hy = Math.sin(t * 18) * 0.6; } });

// the judge with the blue ribbon
const JUDGE = { ...CAST.gent, top: 0x4a2a2a, topSh: 0x341c1c, tie: 0x1f3a8a, moustache: 0x8a8a8a, hairCol: 0x8a8a8a };
TRACKS.push({ name: 'judge_B', outfit: JUDGE, t0: 41.8, t1: 58.08, speaker: null, plan: PB.judge_B, blinkSeed: 53, seed: 7,
  keys: [
    [41.8, mix(f('calm', { look: -0.4, smile: 0.2 }), H([4, -38, 1], [-3, -38, 1]), { dir: -1 })],
    [45.8, mix(f('proud', { look: -0.4 }), H([4, -38, 1], [-22, -14, 1]), { carry: 0.6 }), 0.3],
    [46.9, mix(f('proud', { look: -0.45, gy: -0.2 }), H([0, -30, 1], [-36, -8, 1]), { carry: 1, lean: 6 }), 0.35],    // pins the ribbon
    [47.6, mix(f('delight', { look: -0.3 }), H([4, -38, 1], [-3, -38, 1]), { lean: 0, carry: 0 }), 0.3],
    [49.2, mix(f('delight', { look: -0.35 }), H([-16, -14, 1], [-12, -15, 1]), { carry: 1, dir: -1 }), 0.25],          // claps
    [50.9, mix(f('proud', { look: -0.35 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],
  ],
  extra(t, P) { if (t > 49.3 && t < 50.8) { const c = clapC(t); P.hands.B[0] = -19 + 6 * c; P.hands.F[0] = -6 - 7 * c; } } });

// the hotel chef
TRACKS.push({ name: 'chef_B', outfit: CAST.chef, t0: 47.9, t1: 58.08, speaker: 'chef', plan: PB.chef_B, blinkSeed: 61, seed: 9,
  keys: [
    [47.9, mix(f('amazed', { look: -0.5 }), H([4, -38, 1], [-3, -38, 1]), { dir: -1 })],
    [48.97, mix(f('amazed', { look: -0.2, gy: 0.1, smile: 0.7, wide: 0.6, teeth: 1 }), H([16, 10, -1], [-34, 12, 1]), { carry: 1, lean: -3 }), 0.18],   // "Hotels will want hundreds of these!"
    [49.85, mix({ face: { browL: [4, 0.1], browR: [4, -0.1] } }, H([14, 4, -1], [-26, 24, 1])), 0.12],                  // "hundreds"
    [51.1, mix(f('joy', { look: -0.35 }), H([-6, -22, 1], [-12, -20, 1]), { lean: 0 }), 0.3],
    [52.0, mix(f('proud', { look: -0.4, smile: 0.7 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],
  ],
  extra(t, P) { if (t > 51.1 && t < 51.9) { const c = clapC(t); P.hands.B[0] = -19 + 6 * c; P.hands.F[0] = -6 - 7 * c; } } });

// the crowd: four outfits facing either way, each rendered once over the whole fair scene (with a margin);
// the 12 crowd cards point at these by symlink, shifted a few frames each so nobody moves in step.
export const CROWD_SRC = [];
for (const v of ['gent', 'gent2', 'lady', 'lady2']) for (const dir of [-1, 1]) {
  const sd = v.length * 7 + (dir > 0 ? 3 : 0);
  CROWD_SRC.push({ name: `crowdsrc_${v}_${dir > 0 ? 'R' : 'L'}`, outfit: CAST[v], t0: 41.4, t1: 58.5, speaker: null, plan: null, blinkSeed: sd, seed: sd,
    keys: [
      [41.4, mix(f('calm', { look: -0.4, smile: 0.3 }), H([4, -38, 1], [-3, -38, 1]), { dir })],
      [44.0, mix(f('amazed', { look: -0.45, smile: 0.45, wide: 0.3 })), 0.5],
      [47.6, mix(f('delight', { look: -0.4, smile: 0.85 }), H([-16, -14, 1], [-12, -15, 1]), { carry: 1 }), 0.25],
      [50.2, mix(f('proud', { look: -0.35, smile: 0.55 }), H([4, -38, 1], [-3, -38, 1]), { carry: 0 }), 0.4],
    ],
    extra(t, P) {
      if (t > 47.75 && t < 50.1) { const c = 0.5 + 0.5 * Math.sin(2 * Math.PI * (2.9 + sd * 0.01) * t + sd); P.hands.B[0] = -19 + 6 * c; P.hands.F[0] = -6 - 7 * c; P.face.hy = c * 0.5; }
      P.face.look += 0.18 * Math.sin(t * (0.7 + sd * 0.013) + sd); P.face.gx = 0.3 * Math.sin(t * 0.9 + sd);
    } });
}
