"""Part 3, scene Z: Normandy, June 1984 (47.1 s to the end). Forty years after D-Day, old Juan walks the beach to the memorial,
flags in the wind, the calm sea where his lies saved thousands of lives. The camera rises; the title."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
sys.path.insert(0, CJ + '/audio'); from timeline import END
T0, T1 = 47.1, END
s = reset(T0, T1); R = math.radians
P = beach('normandy')
JUAN = walker((-2.4, 1.0), [(47.8, 53.6, [(0.0, 2.2), (1.7, 3.35)])])
card("juanold_Z", path=JUAN, scale=1.0, t0=T0, t1=T1, emis=0.4, z_lift=0.05)
birds((0, 14, 6), 9, 6, seed=4)
JH = lambda t: JUAN(t) + Vector((0, 0, 1.55))
cam, E = camera()
cam_keys(cam, E, [
    (47.1, (-4.2, -1.6, 1.7), JH(47.1) + Vector((1.0, 0.8, -0.2)), JH(47.1), 26, 4.0),                       # an old man on the sand
    (51.0, (-1.4, -0.6, 1.6), JH(51.0), JH(51.0), 30, 3.2),
    (54.6, (0.6, 1.4, 1.55), Vector((2.5, 4.2, 1.3)), JH(54.6), 30, 3.0),                                     # at the memorial
    (57.4, (0.2, 0.9, 1.58), JH(57.4), JH(57.4), 34, 3.0),                                                    # never stole a single secret
    (60.4, (-0.6, -0.8, 2.4), Vector((1.4, 6.0, 1.2)), JH(60.4), 24, 5.0),
    (T1, (-1.4, -2.6, 5.5), Vector((1.0, 18.0, 0.6)), Vector((1.5, 6.0, 1.0)), 20, 8.0),                     # rising over the beach
])
finalize(cam, E, "Z", samples=8, res=(432, 768), exposure=-0.2)
