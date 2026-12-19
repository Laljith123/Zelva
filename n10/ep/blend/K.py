"""Scene K: the jungle, 1974 (0-6.7 s). The hook: through the leaves, a soldier in a faded uniform crouches with his rifle, watching.
'World War Two ended in 1945. This soldier kept fighting... for twenty-nine more years.'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 0.0, 6.7
s = reset(T0, T1); R = math.radians
jungle()
g = leafy("nearleaf", (0.05, 0.16, 0.04), (0.2, 0.4, 0.09), 2.5)
for k, (x, y, r) in enumerate(((1.0, -1.9, 0.65), (3.4, -1.7, 0.7), (0.4, 0.9, 0.8), (3.8, 1.1, 0.75))): crown(f"near{k}", (x, y, 0.35), r, g, sub=2, squash=0.8)
card("sold_K", loc=(2.2, 0.6, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, -60), (3.3, -95)])
HD = Vector((2.2, 0.6, 1.25))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (2.9, -5.6, 1.0), HD + Vector((0.0, 0, 0.2)), HD, 24, 6.0),       # across the creek, through the leaves
    (2.2, (2.55, -3.6, 1.05), HD + Vector((0.0, 0, 0.05)), HD, 28, 4.0),
    (3.6, (2.4, -2.4, 1.1), HD + Vector((0.0, 0, 0.0)), HD, 32, 3.0),        # he turns to us
    (6.7, (2.3, -1.85, 1.12), HD + Vector((0.0, 0, -0.02)), HD, 34, 2.8),    # twenty-nine more years
])
finalize(cam, E, "K", samples=8, res=(288, 512), exposure=0.45)
