"""Renders global frames FIRST..LAST of the Garrett Morgan short with Blender (Cycles), opening each scene's .blend in turn.

usage: python render_range.py FIRST LAST
Settings from the environment: RW, RH (size, default 1080x1920), SPP (samples, default 8).
Writes /home/user/gm3/render/<scene>/f_####.png (global frame numbers). Blender now and then crashes in the middle of a
long render, so each scene runs in its own process and is started again, skipping finished frames, until every frame exists.
"""
import os, subprocess, sys, time
G = '/home/user/gm3'
SEG = [('A', 1, 192), ('B', 193, 279), ('C', 280, 405), ('D', 406, 675), ('E', 676, 888),
       ('F', 889, 1017), ('G', 1018, 1239), ('H', 1240, 1386), ('I', 1387, 1755)]
WORKER = r'''
import bpy, os, sys
name, lo, hi = sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1]); G = '/home/user/gm3'
bpy.ops.wm.open_mainfile(filepath=f'{G}/blend/{name}.blend'); sc = bpy.context.scene; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = int(os.environ.get('RW', 1080)), int(os.environ.get('RH', 1920)), 100
sc.cycles.samples = int(os.environ.get('SPP', 8)); sc.frame_start, sc.frame_end, sc.frame_step = lo, hi, 1
r.filepath = f'{G}/render/{name}/f_'; r.image_settings.file_format = 'PNG'; r.use_overwrite = False; r.use_placeholder = False
bpy.ops.render.render(animation=True)
'''
a, b = int(sys.argv[-2]), int(sys.argv[-1])
for name, s, e in SEG:
    lo, hi = max(a, s), min(b, e)
    if lo > hi: continue
    os.makedirs(f'{G}/render/{name}', exist_ok=True)
    def missing():
        return [f for f in range(lo, hi + 1) if not os.path.exists(p := f'{G}/render/{name}/f_{f:04d}.png') or os.path.getsize(p) == 0]
    t = time.time()
    for attempt in range(5):
        for f in missing():
            p = f'{G}/render/{name}/f_{f:04d}.png'
            if os.path.exists(p): os.remove(p)                      # an empty file left by a crash
        if not missing(): break
        if attempt: print(f'scene {name}: Blender stopped, starting again at frame {min(missing())}', flush=True)
        subprocess.run([sys.executable, '-c', WORKER, name, str(lo), str(hi)], stdout=subprocess.DEVNULL)
    left = missing()
    if left: sys.exit(f'scene {name}: {len(left)} frames could not be rendered, first {left[0]}')
    print(f'scene {name} frames {lo}-{hi}: {time.time() - t:.0f} s, {(time.time() - t) / (hi - lo + 1):.1f} s per frame', flush=True)
