// Movement test, 5 s: walks a full circle (every angle: side, back, three-quarter, front), turns on the spot to us, waves.
import { CAST } from './cast.mjs';
import { PLAN, f, H, mix, REST } from './acting.mjs';
const P = PLAN('T');
export const TRACKS = [];
const WAVE = H([4, -38, 1, 2], [-12, 30, -1, 24]);          // front hand up beside the head, palm to us
TRACKS.push({ name: 'sold_T', outfit: CAST.soldier, t0: 0, t1: 5.0, speaker: null, plan: P.sold_T, blinkSeed: 3, seed: 2,
  keys: [
    [0, mix(f('calm', { look: 0, smile: 0.2 }), REST)],
    [3.9, mix(f('happy', { look: 0, smile: 0.7 }), REST), 0.3],
    [4.15, mix(f('happy', { look: 0, smile: 0.8 }), WAVE), 0.3],
  ],
  extra(t, P) { if (t > 4.25) { const w = Math.min(1, (t - 4.25) / 0.2); P.hands.F[0] += Math.sin((t - 4.25) * 2 * Math.PI * 2.6) * 7 * w; } } });
