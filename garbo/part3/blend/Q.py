"""Part 3, scene Q: the little bookshop in Venezuela (18.0-32.2 s). 1949: Juan reads his own obituary (malaria, Africa) and smiles.
A dark dip: thirty-five years pass. The same counter, the same man, old now, still selling books."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 18.0, 32.2
s = reset(T0, T1); R = math.radians
P = office('shop')
card("juan_Q", loc=(0.6, 1.55, 0), scale=1.0, t0=T0, t1=27.9, emis=0.45)
card("juanold_Q", loc=(0.6, 1.55, 0), scale=1.0, t0=27.9, t1=T1, emis=0.45)
for k in range(6):   # thirty-five years of books stacked on the counter after the dip
    b = box(f"stack{k}", P['counter'] + Vector((-0.75 + 0.07 * (k % 2), 0.1, 0.05 + k * 0.06)), (0.24, 0.17, 0.055), pbr(f"stk{k}", (0.2 + 0.1 * (k % 3), 0.1, 0.08), 0.6), rot=(0, 0, 0.1 * k))
    key_vis(b, 27.9, None)
JH = Vector((0.6, 1.55, 1.58))
cam, E = camera()
cam_keys(cam, E, [
    (18.0, (-1.8, -2.4, 2.0), Vector((0.4, 1.2, 1.4)), JH, 24, 4.0),                                        # sun through the shop window
    (21.0, (0.1, -0.2, 1.5), JH + Vector((0, 0, -0.3)), JH, 30, 2.8),                                       # the newspaper
    (24.6, (0.4, 0.3, 1.55), JH + Vector((0, 0, -0.15)), JH + Vector((0, 0, -0.15)), 34, 2.4),             # his own obituary
    (27.75, (0.5, 0.75, 1.55), JH, JH, 36, 2.4),
    (28.4, (-0.6, -1.2, 1.7), Vector((0.5, 1.4, 1.35)), JH, 26, 3.5),                                       # thirty-five years later
    (32.2, (-0.3, -0.7, 1.62), JH, JH, 30, 3.0),
])
finalize(cam, E, "Q", samples=8, res=(432, 768), exposure=0.0)
