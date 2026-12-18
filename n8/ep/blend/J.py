"""Scene J: the rainforest floor, Christmas morning and the days after (18.65 s to the end).
She wakes alone in her seat row, gets up among the wreckage, remembers her father: find water, follow it.
She walks along the creek, finds a shelter, sits. Two forest workers walk in. The camera rises over the river."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
sys.path.insert(0, os.environ.get('CJ', '/home/user/cj') + '/audio')
from timeline import END
T0, T1 = 18.65, END
s = reset(T0, T1); R = math.radians
jungle()
wreck(at=(-6.0, 0.6), yaw=-10)
H = hut((6.0, -0.4))
GIRL = walker((-6.48, 0.58), [(24.7, 26.0, [(-5.4, -0.15)]), (29.0, 31.4, [(-3.2, -1.55)]), (33.55, 39.3, [(4.6, -1.55), (6.0, -1.0)])])
card("girl_J", path=GIRL, scale=0.92, t0=T0, t1=T1, emis=0.35,
     face=[(T0, -100), (26.1, -60), (26.8, -125), (27.5, -80), (31.5, 0), (32.6, -20), (39.35, -90)])
W1 = walker((11.6, -1.25), [(40.0, 42.2, [(8.0, -1.25)])])
W2 = walker((12.4, -0.3), [(40.15, 42.35, [(8.9, -0.25)])])
card("w1_J", path=W1, scale=0.98, t0=39.8, t1=T1, emis=0.35, face=[(39.8, 180), (42.4, 175)])
card("w2_J", path=W2, scale=0.98, t0=39.8, t1=T1, emis=0.35, face=[(39.8, 180), (42.5, 185)])
GH = lambda t: GIRL(t) + Vector((0, 0, 1.12 if t < 24.4 or t > 39.9 else 1.5))
cam, E = camera()
K = [
    (18.65, (-6.2, -0.9, 5.2), Vector((-6.4, 0.5, 0.8)), GH(18.65), 26, 4.0),        # from above: a seat row in the leaves, a girl in it
    (20.4, (-7.0, -2.0, 1.9), GH(20.4) + Vector((0, 0, -0.15)), GH(20.4), 30, 3.0),  # she wakes, alone
    (23.0, (-7.35, -2.45, 1.4), GH(23.0), GH(23.0), 32, 2.8),
    (24.6, (-7.6, -2.9, 1.7), GH(24.6), GH(24.6), 28, 3.2),                          # gets up
    (26.4, (-8.6, -4.4, 2.5), Vector((-5.4, -0.2, 1.0)), GH(26.4), 22, 4.5),         # the wreckage, nobody else
    (27.4, (-6.7, -3.6, 1.6), GH(27.4) + Vector((0, 0, -0.1)), GH(27.4), 30, 3.0),   # she remembers her father
    (29.0, (-6.3, -3.7, 1.6), GH(29.0), GH(29.0), 30, 3.0),
]
for t in (29.6, 30.2, 30.8, 31.4):                                                 # walking to the water, from the side
    g = GH(t); K.append((t, g + Vector((-1.6, -3.2, 0.1)), g + Vector((0.3, 0, -0.1)), g, 28, 3.2))
K += [
    (32.3, (-0.9, -2.9, 1.5), GH(32.3), GH(32.3), 32, 3.0),                          # looks downstream: follow the water
    (33.4, (-0.6, -3.1, 1.55), GH(33.4) + Vector((0.4, 0, 0)), GH(33.4), 30, 3.2),
]
for t in [34.0 + 0.6 * k for k in range(9)]:                                          # along the bank, the camera across the creek
    g = GH(t); K.append((t, Vector((g.x + 1.4, -5.9, 1.55)), g + Vector((0.5, 0, -0.15)), g, 28, 3.5))
K += [
    (39.6, (6.9, -5.6, 1.6), Vector((6.2, -0.8, 1.2)), GH(39.6), 26, 4.0),           # a hut by the river; she sits
    (41.0, (6.9, -5.2, 1.6), Vector((6.9, -0.9, 1.25)), GH(41.0), 24, 4.5),          # two men walk in
    (43.3, (7.4, -5.6, 1.7), Vector((7.0, -0.8, 1.2)), GH(43.3), 24, 4.5),
    (45.2, (7.4, -9.0, 8.0), Vector((6.4, -1.0, 0.6)), Vector((6.4, -1.0, 0.6)), 24, 8.0),   # up over the river
    (T1, (6.8, -12.5, 27.0), Vector((5.5, -2.0, 0.0)), Vector((5.5, -2.0, 0.0)), 22, 16.0),
]
cam_keys(cam, E, K)
planned(45.6, T1)       # the closing shot over the forest
finalize(cam, E, "J", samples=8, res=(288, 512), exposure=0.55)
