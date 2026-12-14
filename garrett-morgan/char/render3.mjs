import { character, renderPNG } from './rig.mjs'; import { TRACKS } from './clips3.mjs'; import fs from 'fs';
const only = process.argv[2] && process.argv[2] !== 'all' ? process.argv[2].split(',') : null;
const step = +(process.argv[3] ?? 1);
const meta = {};
for (const tr of TRACKS) meta[tr.name] = { t0: tr.t0, t1: tr.t1, scale: tr.scale, speed: tr.speed ?? 0, mirror: !!tr.pose(tr.t0).mirror, vcardPath: tr.vcardPath ?? null };
fs.writeFileSync('/home/user/gm3/char/meta.json', JSON.stringify(meta, null, 1));
for (const tr of TRACKS) {
  if (only && !only.includes(tr.name)) continue;
  const dir = `/home/user/gm3/char/frames/${tr.name}`; fs.mkdirSync(dir, { recursive: true });
  const f0 = Math.round(tr.t0 * 30) + 1, f1 = Math.round(tr.t1 * 30) + 1;
  for (let f = f0; f <= f1; f += step) {
    const P = tr.pose((f - 1) / 30); P.mirror = false;   // mirroring is done on the Blender card (keeps lighting side right)
    fs.writeFileSync(`${dir}/c_${String(f).padStart(4, '0')}.png`, renderPNG(character(P)));
  }
  console.log('track', tr.name, f1 - f0 + 1);
}
