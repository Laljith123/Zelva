"""Part 3, scene K: MI5, July 1944 (0-12.8 s). Germany awards Juan the Iron Cross: 'For me? How kind.'
Then a British officer pins a medal on him too. Decorated by both sides."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 0.0, 12.8
s = reset(T0, T1); R = math.radians
P = office('mi5')
box("medalbox", (0.55, 1.0, 0.8), (0.16, 0.11, 0.035), pbr("medalbox", (0.35, 0.05, 0.06), 0.5))
box("telegram", (0.05, 1.05, 0.79), (0.21, 0.15, 0.002), pbr("telegramp", (0.85, 0.78, 0.55), 0.8), rot=(0, 0, -0.2))
card("juan_K", loc=(-0.45, 0.4, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("briton_K", loc=(0.6, 0.45, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("harris_K", loc=(1.5, 2.3, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
JH = Vector((-0.45, 0.4, 1.58)); BH = Vector((0.6, 0.45, 1.6)); CH = Vector((-0.45, 0.4, 1.15))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (0.1, -0.85, 1.5), CH + Vector((0.05, 0, 0.1)), CH, 30, 2.4),           # the Iron Cross in his hand, wide enough that his whole head fits
    (2.6, (-0.2, -0.9, 1.55), JH + Vector((0, 0, -0.25)), JH, 24, 2.6),
    (5.6, (-0.35, -1.0, 1.58), JH, JH, 26, 2.6),                                                             # 'For me? How kind.'
    (7.4, (0.25, -1.6, 1.65), Vector((0.1, 0.45, 1.35)), JH, 26, 3.2),                                      # the British officer steps up
    (9.6, (0.05, -0.95, 1.5), Vector((-0.4, 0.4, 1.3)), Vector((-0.4, 0.4, 1.25)), 26, 2.4),               # a medal pinned on
    (11.2, (0.6, -2.2, 1.75), Vector((0.4, 0.9, 1.4)), JH, 24, 4.0),                                        # both sides of the war
    (12.8, (0.7, -2.5, 1.8), Vector((0.4, 0.9, 1.4)), JH, 22, 4.5),
])
finalize(cam, E, "K", samples=8, res=(432, 768), exposure=0.3)
