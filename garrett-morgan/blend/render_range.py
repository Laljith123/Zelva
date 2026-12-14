"""Renders global frames FIRST..LAST of the Garrett Morgan short with Blender (Cycles), opening each scene's .blend in turn.

usage: python render_range.py FIRST LAST
Settings from the environment: RW, RH (size, default 1080x1920), SPP (samples, default 8).
Writes /home/user/gm3/render/<scene>/f_####.png (global frame numbers).
"""
import bpy, os, sys, time
G = '/home/user/gm3'
SEG = [('A', 1, 192), ('B', 193, 279), ('C', 280, 405), ('D', 406, 675), ('E', 676, 888),
       ('F', 889, 1017), ('G', 1018, 1239), ('H', 1240, 1386), ('I', 1387, 1755)]
a, b = int(sys.argv[-2]), int(sys.argv[-1])
RW, RH, SPP = int(os.environ.get('RW', 1080)), int(os.environ.get('RH', 1920)), int(os.environ.get('SPP', 8))
for name, s, e in SEG:
    lo, hi = max(a, s), min(b, e)
    if lo > hi: continue
    bpy.ops.wm.open_mainfile(filepath=f'{G}/blend/{name}.blend'); sc = bpy.context.scene; r = sc.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100
    sc.cycles.samples = SPP; sc.frame_start, sc.frame_end, sc.frame_step = lo, hi, 1
    os.makedirs(f'{G}/render/{name}', exist_ok=True); r.filepath = f'{G}/render/{name}/f_'
    r.image_settings.file_format = 'PNG'; r.use_overwrite = False; r.use_placeholder = False
    t = time.time(); bpy.ops.render.render(animation=True)
    print(f'scene {name} frames {lo}-{hi}: {time.time() - t:.0f} s, {(time.time() - t) / (hi - lo + 1):.1f} s per frame', flush=True)
