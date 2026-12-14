#!/usr/bin/env python3
"""Colour grade and fixes on rendered frames, written as JPG for the final video.

usage: grade.py FIRST LAST OUT_DIR
Reads /home/user/gm3/render/<scene>/f_####.png. The daytime scenes (F, G, H) get a contrast and colour grade, and the
dark top of the mine shaft in the opening (frames 138-162) gets the brightening curves in shaft_fix.json.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
G = '/home/user/gm3'; HERE = os.path.dirname(os.path.abspath(__file__))
SEG = [('A', 1, 192), ('B', 193, 279), ('C', 280, 405), ('D', 406, 675), ('E', 676, 888),
       ('F', 889, 1017), ('G', 1018, 1239), ('H', 1240, 1386), ('I', 1387, 1755)]
GRADE = {'F': 'eq=contrast=1.15:saturation=1.5:brightness=-0.06:gamma=0.9',
         'G': 'eq=contrast=1.2:saturation=1.4:brightness=-0.06:gamma=0.9',
         'H': 'eq=gamma=1.3:contrast=1.12:saturation=1.05'}
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; os.makedirs(out, exist_ok=True)
for name, s, e in SEG:
    lo, hi = max(a, s), min(b, e)
    if lo > hi: continue
    for f in range(lo, hi + 1):
        if not os.path.exists(f'{G}/render/{name}/f_{f:04d}.png'): sys.exit(f'frame {f} was not rendered')
    vf = ['-vf', GRADE[name]] if name in GRADE else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-start_number', str(lo), '-i', f'{G}/render/{name}/f_%04d.png', '-frames:v', str(hi - lo + 1),
                    *vf, '-q:v', '2', '-start_number', str(lo), f'{out}/f_%04d.jpg'], check=True)
fix = json.load(open(f'{HERE}/shaft_fix.json'))['frames']
for k, luts in fix.items():
    f = int(k)
    if not a <= f <= b: continue
    img = np.asarray(Image.open(f'{G}/render/A/f_{f:04d}.png').convert('RGB'))
    lut = np.array(luts, np.uint8)
    Image.fromarray(np.stack([lut[c][img[..., c]] for c in range(3)], -1)).save(f'{out}/f_{f:04d}.jpg', quality=95)
print('graded frames', a, '-', b)
