// Render character cards: node render.mjs <names|all|crowd> [step=2] [resH=768]
// Each track gets one PNG per rendered frame (named by the global frame number) and an entry in meta.json.
// Card resolution comes from the Blender plan: big enough for the closest framing, capped for the preview.
import fs from 'fs';
const args = process.argv.slice(2);
const want = args[0] ?? 'all', step = +(args[1] ?? 2), RH = +(args[2] ?? 768), CAP = +(process.env.CARD_CAP ?? 2200);
const { TRACKS, CROWD_SRC } = await import('./acts.mjs');
const { build, FPS } = await import('./perf.mjs');
const plans = {}; for (const n of ['S', 'G', 'T', 'P', 'E', 'C']) { try { Object.assign(plans, JSON.parse(fs.readFileSync(`/home/user/cj/char/plan_${n}.json`))); } catch {} }
const OUT = '/home/user/cj/char/frames/', META = '/home/user/cj/char/meta.json';
const meta = fs.existsSync(META) ? JSON.parse(fs.readFileSync(META)) : {};

function neededSize(names) {
  let need = 0;
  for (const n of names) {
    const p = plans[n]; if (!p) continue;
    for (const fr of Object.values(p.frames)) {
      const [, , fx, fy, hy, z] = fr;
      if (z <= 0 || fx < -0.4 || fx > 1.4 || hy < -0.1 || fy > 1.1) continue;
      need = Math.max(need, (hy - fy) * RH * 200 / 175);
    }
  }
  return Math.min(CAP, Math.max(500, Math.ceil(need / 50) * 50));
}
const odd = f => step === 1 || f % 2 === 1;
const LO = +(process.env.FR_LO ?? 0), HI = +(process.env.FR_HI ?? 1e9);   // render only this frame range (keeps memory low)

async function renderTrack(tr, size) {
  process.env.CARD_SIZE = String(size);
  const { character, renderPNG } = await import(`./rig.mjs?size=${size}`);
  const dir = OUT + tr.name; fs.mkdirSync(dir, { recursive: true });
  const frames = build(tr); let n = 0;
  for (const [f, P] of frames) {
    if (!odd(f) || f < LO || f > HI) continue;
    fs.writeFileSync(`${dir}/c_${String(f).padStart(4, '0')}.png`, renderPNG(character(P))); n++;
  }
  console.log(tr.name, 'size', size, 'frames', n);
}

const CROWD_B = [  // must match blend/blocking.py CROWD_B: (variant, facing)
  ['gent', 1], ['lady', 1], ['gent2', 1], ['lady2', 1], ['lady2', -1], ['gent', -1], ['lady', -1], ['gent2', -1], ['lady', 1], ['gent2', -1], ['gent', -1], ['gent2', 1]];

for (const tr of TRACKS) {
  if (want !== 'all' && !want.split(',').includes(tr.name)) continue;
  const size = neededSize([tr.name]);
  await renderTrack(tr, size);
  const m2 = fs.existsSync(META) ? JSON.parse(fs.readFileSync(META)) : {};   // read again: other tracks may render at the same time
  m2[tr.name] = { t0: tr.t0, t1: tr.t1, scale: plans[tr.name]?.scale ?? 1, size };
  fs.writeFileSync(META, JSON.stringify(m2, null, 1));
}
if (want === 'all' || want.split(',').includes('crowd')) {
  for (const src of CROWD_SRC) {
    const users = CROWD_B.map((c, i) => [c, `crowd${String(i).padStart(2, '0')}_B`]).filter(([c]) => `crowdsrc_${c[0]}_${c[1] > 0 ? 'R' : 'L'}` === src.name).map(x => x[1]);
    if (!users.length) continue;
    await renderTrack(src, neededSize(users));
  }
  // each crowd card links to its source, shifted a few frames (even shift keeps odd frames on odd frames)
  for (const [i, [v, d]] of CROWD_B.entries()) {
    const name = `crowd${String(i).padStart(2, '0')}_B`, src = OUT + `crowdsrc_${v}_${d > 0 ? 'R' : 'L'}`, dir = OUT + name;
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const shift = (i * 6) % 14 - 6, f0 = Math.round(41.8 * FPS) + 1, f1 = Math.round(58.08 * FPS) + 1;
    for (let f = f0; f <= f1; f++) {
      if (!odd(f)) continue;
      let g = f + shift; if (!odd(g)) g += 1;
      const file = `${src}/c_${String(g).padStart(4, '0')}.png`;
      if (fs.existsSync(file)) fs.symlinkSync(file, `${dir}/c_${String(f).padStart(4, '0')}.png`);
    }
    meta[name] = { t0: 41.8, t1: 58.08, scale: plans[name]?.scale ?? 1 };
  }
  const m3 = fs.existsSync(META) ? JSON.parse(fs.readFileSync(META)) : {};
  for (const k of Object.keys(meta)) if (k.startsWith('crowd')) m3[k] = meta[k];
  fs.writeFileSync(META, JSON.stringify(m3, null, 1));
  console.log('crowd linked');
}
