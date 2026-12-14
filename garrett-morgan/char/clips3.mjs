// v3 tracks. Global seconds; frame f = round(t*30)+1.
import fs from 'fs';
const MOUTH = JSON.parse(fs.readFileSync('/home/user/gm3/mouth.json'));
const E = t => t < 0 ? 0 : t > 1 ? 1 : t * t * (3 - 2 * t);
const W = (t, a, b) => E((t - a) / (b - a));
const blinkAt = (t, list) => list.some(b => t > b && t < b + 0.1);
const talk = (lid, t) => { const m = MOUTH[lid]; const i = Math.floor((t - m.t0) * 30); return i >= 0 && i < m.env.length ? Math.min(1, m.env[i] * 1.4) : null; };
const pick = (t, list) => { let v = list[0][1]; for (const [a, x] of list) if (t >= a) v = x; return v; };

export const MORGAN = { skin: 0x9a6644, skinSh: 0x7e5236, skinHi: 0xb4805c, moustache: 0x1b1310, outfit: 0x4a3b2e, outfitSh: 0x33291f, collar: 0xf2eee4, tie: 0x8a1f1f, buttons: 0x1a1411, seed: 7, hatColor: 0x231c17 };
const FRANK = { skin: 0x8f5d3d, skinSh: 0x734a30, skinHi: 0xa87050, outfit: 0x5b4a3a, outfitSh: 0x3f3328, collar: 0xe8e2d4, seed: 11, hatColor: 0x2a2a2a };
const WORKER = { outfit: 0x7f858f, outfitSh: 0x5a5f68, collar: 0x9da2aa, buttons: 0x2b2b2b, hat: 'helmet', trousers: 0x3a3630 };
const SURV = [{ outfit: 0x7f858f, outfitSh: 0x5a5f68 }, { outfit: 0x6d5a44, outfitSh: 0x4e4030, moustache: 0x3a2a1a }, { outfit: 0x51606e, outfitSh: 0x3a4550, skin: 0xc79a74, skinSh: 0xa87e5c }];

export const TRACKS = [];
const T = (name, t0, t1, scale, pose, extra = {}) => TRACKS.push({ name, t0, t1, scale, pose, ...extra });

// ================= A: tunnel crew (0 - 4.0)
T('w1', 0, 4.0, 0.95, t => ({ ...WORKER, t, seed: 41, loco: 'stand', arms: t < 0.45 ? 'pickaxe' : (t < 1.0 ? 'cover' : 'cover'), prop: t < 0.45 ? 'pickaxe' : null, swingRate: 1.4,
  look: t < 0.45 ? -0.7 : 0.4, wide: W(t, 0.45, 0.6), mouth: t < 0.45 ? 'flat' : 'o', brows: t < 0.45 ? 'determined' : 'worried', shake: t > 0.45 && t < 0.9 ? 1.5 : 0, cough: t > 1.6 ? 1 : 0, shock: t > 0.5 && t < 1.2 })) ;
T('w2', 0, 4.0, 0.95, t => { const s = talk('w1', t); return { ...WORKER, t, seed: 53, loco: 'stand', outfit: 0x8a7e6c, outfitSh: 0x665c4e, moustache: 0x2a2018,
  arms: t < 0.45 ? 'pickaxe' : (t < 1.7 ? 'reach' : 'cover'), prop: t < 0.45 ? 'pickaxe' : null, swingRate: 1.25,
  look: t < 0.45 ? -0.6 : 0.0, wide: Math.max(W(t, 0.45, 0.55), 0.7), squash: t > 0.45 && t < 0.75 ? 0.8 * Math.sin((t - 0.45) / 0.3 * Math.PI) : 0,
  talk: s, mouthIdle: t < 0.45 ? 'flat' : 'scream', brows: t < 0.45 ? 'flat' : 'up', shake: t > 0.45 && t < 0.8 ? 2 : 0, shock: t > 0.5 && t < 1.6, sweat: t > 1.0, blink: blinkAt(t, [0.2]) }; });
T('w3', 0, 4.0, 0.95, t => ({ ...WORKER, t, seed: 67, loco: t < 1.2 ? 'stand' : 'run', vcard: 0, arms: t < 0.45 ? 'pickaxe' : 'swing', prop: t < 0.45 ? 'pickaxe' : null, swingRate: 1.55,
  look: -0.8, wide: W(t, 0.45, 0.6), mouth: t < 0.45 ? 'flat' : 'shout', brows: t < 0.45 ? 'determined' : 'up', mirror: false })) ;

// ================= B: rescuers rush in (6.4 - 9.4)
for (const [name, off, col, seed] of [['r1', 0.0, 0x6f5a45, 71], ['r2', 0.25, 0x45505f, 83]]) {
  T(name, 6.4, 9.4, 0.95, t => { const k = W(t, 8.25 + off, 8.75 + off); return { t, seed, outfit: col, outfitSh: col - 0x111111, hat: 'cap', hatColor: 0x2b2b2b, mirror: true,
    loco: t < 8.0 + off ? 'run' : (t < 8.25 + off ? 'walk' : 'kneel'), vcard: t < 8.0 + off ? 230 : 60, cadence: t < 8.0 + off ? 1.7 : 0.9, kneelT: k, phase: off,
    arms: t < 8.0 + off ? 'lantern' : (t < 8.25 + off ? 'cover' : 'cover'), prop: (t < 8.45 + off) ? 'lantern' : null,
    look: -0.5, wide: W(t, 7.9 + off, 8.1 + off), mouth: t < 7.9 + off ? 'flat' : 'o', brows: t < 7.9 + off ? 'determined' : 'worried', cough: t > 8.05 + off ? 1 : 0, lean: t < 8.0 + off ? 12 : 6 * k, eyesClosed: t > 9.0 + off ? true : false }; },
    { vcardPath: [[6.4, 230 * 0.95 / 100], [8.0 + off, 60 * 0.95 / 100], [8.25 + off, 0]] });
}

// ================= C: crib deck, police + Morgan arrives (9.3 - 13.6)
T('police', 9.3, 13.6, 1.0, t => { const s = talk('p1', t); return { t, seed: 5, outfit: 0x1d2a4a, outfitSh: 0x131c33, collar: 0x26365c, buttons: 0xe0bb4e, badge: true, hat: 'police', moustache: 0x5a4a3a, trousers: 0x161d33,
  arms: t < 11.0 ? 'phone' : (t < 12.05 ? 'rest' : 'shout'), prop: t < 11.0 ? 'phone' : (t >= 12.05 ? 'megaphone' : null),
  talk: t < 11.0 ? Math.abs(Math.sin(t * 9)) * 0.7 : s, mouthIdle: t < 11.6 ? 'flat' : 'o', look: t < 11.0 ? -0.5 : 0.6, brows: 'worried', wide: t > 11.0 && t < 12.0 ? 0.6 : 0.2, sweat: 1, breath: 1, blink: blinkAt(t, [10.2, 11.5]) }; });
const wramp = (t, a, b, r = 0.25) => Math.max(0, Math.min(1, (t - a) / r, (b - t) / r));
T('morgan_c', 10.4, 13.6, 1.0, t => ({ ...MORGAN, t, hat: 'bowler', loco: t < 11.9 ? 'front' : 'stand', cadence: 1.7, stride: 59, walkW: wramp(t, 10.0, 11.9), arms: t < 11.9 ? 'swing' : 'rest', prop: null, look: t < 11.9 ? 0 : 0.35,
  mouth: t < 12.4 ? 'flat' : 'smirk', brows: t < 12.4 ? 'determined' : 'determined', tilt: W(t, 12.6, 13.0) * 0.06, blink: blinkAt(t, [11.2, 13.0]) }), { speed: 1.0 });
T('crew_c', 9.3, 13.6, 1.0, t => ({ ...WORKER, t, seed: 17, loco: 'stand', arms: 'cover', look: 0.5, wide: 0.5, mouth: 'o', brows: 'worried', mirror: true, blink: blinkAt(t, [10.6, 12.6]) }));

// ================= D: the hood (13.5 - 22.6)
T('morgan_d', 13.5, 22.6, 1.0, t => { const on = t >= 17.25;
  const s1 = talk('g1', t) ?? talk('g2', t), s2 = talk('g3', t) ?? talk('g4', t);
  const base = { ...MORGAN, t, hat: t < 16.45 ? 'bowler' : null, hood: on, loco: (t > 14.45 && t < 16.35) || t > 22.0 ? 'front' : 'stand', cadence: t > 22.0 ? 1.6 : 1.25, stride: t > 22.0 ? 55 : 50, walkW: t > 22.0 ? wramp(t, 22.0, 99, 0.2) : wramp(t, 14.45, 16.35, 0.3), blink: blinkAt(t, [14.2, 19.0, 21.2]) };
  if (t < 14.45) return { ...base, arms: 'hold_up', armT: 0.35 + 0.35 * W(t, 13.5, 13.75), prop: 'hood_in_hand', talk: s1, mouthIdle: 'smirk', brows: 'determined', look: W(t, 13.5, 13.8) * 0.3 - 0.3, tilt: 0.04, squash: t > 13.6 && t < 13.8 ? 0.25 : 0 };
  if (t < 16.45) return { ...base, arms: 'hold_up', armT: 0.45 + 0.1 * Math.sin(t * 4), prop: 'hood_in_hand', talk: s1, mouthIdle: 'grin', brows: t < 15.7 ? 'determined' : 'happy', look: 0.05, wide: t > 15.6 ? 0.3 : 0, tilt: Math.sin(t * 2.5) * 0.04 };
  if (!on) return { ...base, arms: 'pull_on', armT: W(t, 16.45, 16.85), prop: 'hood_over', mouth: 'grin', brows: 'happy', look: 0, eyesClosed: t > 16.9 ? 'happy' : false, squash: -W(t, 16.9, 17.2) * 0.3 };
  if (t < 17.55) return { ...base, arms: 'pull_on', armT: 1 - W(t, 17.25, 17.55), squash: t < 17.45 ? 0.45 * Math.sin((t - 17.25) / 0.2 * Math.PI) : 0, look: 0, tubeX: -30 };
  if (t < 19.75) return { ...base, arms: t < 18.6 ? 'tube_show' : 'gesture', armT: W(t, 17.55, 17.9), tubeHeld: t < 18.6, talk: s2, look: Math.sin(t * 0.9) * 0.15, tilt: Math.sin(t * 2.1) * 0.05, wide: 0.25, tubeX: -30 };
  if (t < 21.75) return { ...base, arms: 'squeeze', tubeHeld: true, talk: s2, look: 0.1, tilt: Math.sin(t * 3) * 0.03, wide: 0.3 };
  return { ...base, arms: 'thumbs', armT: W(t, 21.75, 21.95), inhale: Math.sin(W(t, 21.7, 22.2) * Math.PI), look: 0, wide: 0.4, tubeX: -30, squash: t > 21.75 && t < 21.95 ? 0.3 : 0 }; });
T('frank_d', 13.5, 22.6, 1.0, t => ({ ...FRANK, t, hat: t < 17.6 ? 'cap' : null, hood: t >= 17.6, loco: t > 22.05 ? 'front' : 'stand', cadence: 1.6, stride: 55, walkW: wramp(t, 22.05, 99, 0.2), phase: 0.3, arms: t > 17.6 && t < 21.9 ? 'hips' : 'rest',
  look: t < 17 ? 0.7 : 0.3, mouth: t < 15.6 ? 'smile' : 'o', wide: W(t, 15.6, 15.9) * 0.8, brows: 'up', blink: blinkAt(t, [15.0, 20.3]), mirror: true, tubeX: -26, squash: t > 17.6 && t < 17.8 ? 0.3 : 0 }));

// ================= E: cage down, rescues (22.5 - 29.6)
T('morgan_cage', 22.5, 24.2, 1.0, t => ({ ...MORGAN, t, hood: true, loco: 'stand', arms: t < 22.6 ? 'rest' : 'point', look: 0.6, wide: 0.2, blink: blinkAt(t, [23.4]), tubeX: -24 }));
T('frank_cage', 22.5, 24.2, 1.0, t => ({ ...FRANK, t, hood: true, loco: 'stand', arms: 'rest', look: -0.5, mirror: true, tubeX: -24 }));
for (const [name, who, sv, ph, t0] of [['drag1', MORGAN, SURV[0], 0.0, 24.1], ['drag2', FRANK, SURV[1], 0.3, 24.1], ['drag3', MORGAN, SURV[2], 0.6, 24.1]])
  T(name, t0, 29.6, 1.0, t => ({ ...who, t, hood: true, loco: 'walk', vcard: 42, cadence: 0.75, phase: ph, arms: 'drag', dragging: sv, lean: 22, crouch: 0.45, offx: -42, look: -0.4, wide: 0.4 }), { speed: 0.42 });
T('lying1', 22.5, 26.0, 1.0, t => ({ ...WORKER, t, loco: 'stand', arms: 'limp', eyesClosed: true, mouth: 'o', look: 0.3, hat: 'helmet' }));

// ================= F: medals (29.6 - 34.0)
for (const [name, col, seed, mo, at] of [['hero1', 0x2c2c34, 13, 0x6a5a48, 30.0], ['hero2', 0x343a2e, 17, null, 30.4], ['hero3', 0x3a2c2c, 19, 0x2a2018, 30.8]])
  T(name, 29.6, 34.0, 1.0, t => ({ t, seed, outfit: col, outfitSh: col - 0x0a0a0a, collar: 0xf0ece2, tie: 0x2c4ea0, medal: t > at, loco: 'stand', arms: t > at && t < at + 1.2 ? 'cheer' : 'rest',
    mouth: t > at ? 'grin' : 'smile', brows: 'happy', look: Math.sin(t * 1.3 + seed) * 0.3, moustache: mo, squash: t > at && t < at + 0.25 ? 0.4 : 0, blink: blinkAt(t, [30 + seed * 0.05, 32.6]) }));
T('photog', 29.6, 34.0, 1.0, t => ({ t, seed: 3, outfit: 0x6b5a48, outfitSh: 0x4a3e32, hat: 'cap', hatColor: 0x4a4038, loco: 'stand', arms: 'hold_up', armT: 0.55, look: 0.7, mouth: 'smile', brows: 'up', mirror: true }));
T('morgan_f', 29.6, 34.0, 1.0, t => ({ ...MORGAN, t, hat: 'bowler', loco: 'stand', arms: t < 32.4 ? 'rest' : 'rest',
  look: t < 31.9 ? -0.7 : (t < 32.9 ? 0.0 : 0.05), dart: t < 31.9 ? -1.2 : 0, brows: t < 32.0 ? 'up' : 'sad', mouth: t < 32.0 ? 'smile' : 'frown',
  tilt: -W(t, 32.3, 32.9) * 0.08, eyesClosed: t > 33.1 && t < 33.5, blink: blinkAt(t, [30.4, 31.5]) }));

// ================= G: the fair, actor (33.9 - 41.4)
T('actor', 33.9, 41.4, 1.0, t => { const s = talk('a1', t); return { t, seed: 23, outfit: 0x22222a, outfitSh: 0x15151b, collar: 0xffffff, tie: 0x8a1c1c, hat: 'top', hatColor: 0x18181c, moustache: 0x7a5a3a, trousers: 0x1a1a20,
  loco: 'stand', arms: t < 38.9 ? 'present' : 'hold_up', armT: W(t, 38.9, 39.3), prop: t < 38.9 ? 'cane' : 'hood_in_hand', talk: t < 38.9 ? Math.abs(Math.sin(t * 8)) * 0.6 : s, mouthIdle: 'grin',
  brows: 'happy', look: t < 38.9 ? Math.sin(t * 1.7) * 0.5 : 0.1, tilt: Math.sin(t * 2) * 0.05, squash: t > 39.0 && t < 39.3 ? 0.3 : 0, blink: blinkAt(t, [34.4, 36.9]) }; });
for (const [name, seed, col, hat, ph] of [['c1', 31, 0x6d4c41, 'bowler', 0], ['c2', 37, 0x445566, 'cap', 0.3], ['c3', 43, 0x7a6a3a, 'bowler', 0.6], ['c4', 47, 0x5a3a4a, 'wide', 0.9]])
  T(name, 33.9, 41.4, 1.0, t => ({ t: t + ph, seed, outfit: col, outfitSh: col - 0x101010, hat, hatColor: 0x2e2a26, loco: 'stand', look: 0.6,
    arms: t > 39.1 ? 'cheer' : (t > 36 ? 'arms_up' : 'rest'), mouth: t > 39.1 ? 'grin' : (t > 36 ? 'o' : 'smile'), wide: t > 39.1 ? 0.7 : 0.2, brows: 'up', squash: t > 39.1 && t < 39.35 ? 0.5 : 0, blink: blinkAt(t, [34.6 + ph, 37.5]) }));
T('morgan_g', 39.2, 41.4, 1.0, t => ({ ...MORGAN, t, hat: 'wide', hatColor: 0x3b2f27, beard: 0x1b1310, outfit: 0x5c3f2a, outfitSh: 0x3f2b1c, loco: t < 40.4 ? 'stand' : 'walk', vcard: 60, arms: t < 40.4 ? 'rest' : 'swing',
  look: t < 40.4 ? 0.2 : -0.6, eyesClosed: t > 39.8 && t < 40.15 ? 'happy' : false, mouth: 'smirk', brows: 'determined', mirror: true }), { speed: 0.6 });

// ================= H: inside the tent (41.3 - 46.2)
T('morgan_h', 41.3, 46.2, 0.95, t => { const s = talk('g5', t); return { ...MORGAN, t, hood: true, outfit: 0x5c3f2a, outfitSh: 0x3f2b1c, loco: t < 44.15 ? 'sit' : (t < 45.0 ? 'stand' : 'front'), seatY: 46, cadence: 1.6, stride: 56, walkW: wramp(t, 45.0, 99, 0.25),
  arms: t < 44.15 ? 'rest' : (t < 45.0 ? 'gesture' : 'thumbs'), armT: W(t, 45.0, 45.3), talk: s, look: t < 43.5 ? -0.2 : 0.05, blink: t > 41.8 && t < 43.6, tubeX: -40, breath: 1,
  squash: t > 44.15 && t < 44.35 ? 0.35 : 0, inhale: t > 43.6 && t < 44.15 ? Math.sin((t - 43.6) / 0.55 * Math.PI) : 0 }; });

// ================= I: 1920s street (46.1 - 51.3)
T('morgan_i', 46.1, 51.3, 1.0, t => ({ ...MORGAN, t, hat: 'bowler', loco: 'stand', arms: t < 49.8 ? 'rest' : 'point', armT: W(t, 49.8, 50.1), look: t < 47.5 ? -0.6 : (t < 49.8 ? 0.5 : 0.2), talk: talk('g6', t), mouthIdle: 'smile', squash: t > 50.6 && t < 50.85 ? 0.35 : 0,
  dart: t > 47.5 && t < 49.9 ? 1.2 : 0, wide: t > 47.0 && t < 47.6 ? 0.8 : 0, mouth: t < 47.0 ? 'flat' : (t < 49.9 ? 'o' : 'smile'), brows: t < 49.9 ? 'up' : 'happy', shock: t > 47.0 && t < 47.6, blink: blinkAt(t, [48.5]) }));
T('ped1', 46.1, 51.3, 1.0, t => ({ t, seed: 61, outfit: 0x8a3a3a, outfitSh: 0x6a2a2a, hat: 'wide', hatColor: 0xd8c8a0, loco: t < 49.95 ? 'walk' : 'stand', vcard: 65, arms: t < 49.95 ? 'swing' : 'rest', look: -0.7, mouth: 'flat' }), { speed: 0.65 });

// ================= J: modern street (51.2 - 58.5)
T('morgan_j', 51.2, 58.5, 1.0, t => ({ ...MORGAN, t, hat: t > 56.2 && t < 57.0 ? null : 'bowler', loco: 'stand', arms: t > 55.6 && t < 57.2 ? 'tip_hat' : 'rest', armT: W(t, 55.6, 56.0) - W(t, 56.8, 57.2),
  look: t < 54.2 ? 0.5 : -0.05, dart: t < 54.2 ? 1.0 : 0, mouth: t < 54.2 ? 'smile' : 'grin', brows: 'happy', tilt: W(t, 55.8, 56.2) * 0.07, eyesClosed: t > 56.2 && t < 56.6 ? 'happy' : false, blink: blinkAt(t, [52.6, 53.9]) }));
