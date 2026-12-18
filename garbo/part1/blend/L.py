"""Part 1, scene L: a hotel room in Lisbon (32.65-50.25 s). Juan never goes to London.
He looks out over the rooftops, turns to us: 'Why travel... when I can just make it up?'
At the desk with a guidebook, a railway timetable and magazines he writes spy reports from a country he has never seen."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 32.65, 50.25
s = reset(T0, T1); R = math.radians
P = office('hotel')
JUAN = walker((0.35, 2.5), [(38.9, 40.7, [(-0.2, 1.7), (-0.6, 1.95)])])
card("juan_L", path=JUAN, scale=1.0, t0=T0, t1=T1, emis=0.45)
JH = lambda t: JUAN(t) + Vector((0, 0, 1.55))
cam, E = camera()
cam_keys(cam, E, [
    (32.65, (-0.9, 0.0, 1.95), Vector((0.25, 6.0, 2.1)), Vector((-0.6, 4.5, 2.0)), 26, 4.5),               # Lisbon roofs through the window
    (34.8, (0.0, 0.1, 1.75), JH(34.8) + Vector((-0.3, 0, -0.1)), JH(34.8), 28, 3.2),                       # Juan at the window
    (36.6, (0.35, 1.0, 1.62), JH(36.6), JH(36.6), 34, 2.8),                                                # turns to us
    (38.9, (0.5, 0.9, 1.65), JH(38.9), JH(38.9), 32, 3.0),
    (40.7, (1.3, 1.55, 1.55), Vector((-0.5, 2.2, 1.15)), JH(40.7), 28, 3.2),                                # to the desk
    (43.2, (0.6, 1.45, 1.75), Vector((-0.6, 2.3, 1.15)), Vector((-0.65, 2.42, 0.85)), 28, 2.4),            # guidebook, timetable, his pencil, his whole head in shot
    (45.3, (0.95, 1.3, 1.58), JH(45.3) + Vector((0, 0.1, -0.1)), JH(45.3), 32, 2.8),                        # reads it back, delighted
    (50.25, (0.7, 1.5, 1.58), JH(50.25), JH(50.25), 30, 3.0),
])
finalize(cam, E, "L", samples=8, res=(432, 768), exposure=0.2)
