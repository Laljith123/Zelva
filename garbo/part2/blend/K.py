"""Part 2, scene K: MI5, London 1942 (0-13.2 s). This time the British say yes.
Tomas Harris shakes Juan's hand: 'You made up a whole spy network? Then let's make it bigger.' Codename: Garbo. Juan bows like an actor."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 0.0, 13.2
s = reset(T0, T1); R = math.radians
P = office('mi5')
fold = box("garbofile", (0.05, 1.05, 0.79), (0.34, 0.26, 0.02), pbr("garbobuff", (0.75, 0.62, 0.38), 0.8), rot=(0, 0, 0.12))
tx = text3d("GARBO", (0.05, 1.05, 0.802), 0.07, emit("stampred", (0.6, 0.05, 0.04), 0.4), rot=(0, 0, 0.12), extrude=0.001)
card("juan_K", loc=(-0.45, 0.4, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("harris_K", loc=(0.6, 0.45, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("mi5a_K", loc=(-1.6, 2.4, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
JH = Vector((-0.45, 0.4, 1.58)); HH = Vector((0.6, 0.45, 1.6))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (2.2, -2.8, 2.2), Vector((0.0, 1.2, 1.4)), Vector((0.0, 0.5, 1.4)), 24, 5.0),                    # London: MI5's office, a handshake
    (2.8, (0.1, -1.8, 1.65), Vector((0.0, 0.5, 1.3)), Vector((0.0, 0.45, 1.3)), 28, 3.2),
    (4.7, (0.35, -1.1, 1.62), HH, HH, 26, 2.8),                                                             # Harris
    (8.6, (0.3, -1.15, 1.62), HH + Vector((-0.1, 0, 0)), HH, 26, 2.8),
    (9.5, (0.05, -0.55, 2.35), Vector((0.05, 1.05, 0.8)), Vector((0.05, 1.05, 0.8)), 40, 2.0),             # the file: GARBO
    (10.2, (-0.2, -0.95, 1.9), JH + Vector((0, 0, -0.2)), JH, 24, 2.8),
    (10.9, (-0.3, -1.05, 1.55), JH, JH, 26, 2.8),                                                            # the best actor in the world
    (13.2, (-0.25, -1.15, 1.55), JH, JH, 26, 3.0),
])
finalize(cam, E, "K", samples=8, res=(432, 768), exposure=0.3)
