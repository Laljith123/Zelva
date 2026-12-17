"""Part 3, scene N: New Orleans, 1984 (32.2-47.1 s). A golden evening, iron balconies, a tram.
Nigel West walks up with an old photograph: 'Juan Pujol? You're supposed to be dead.' Juan: 'I was. It was my best performance.'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 32.2, 47.1
s = reset(T0, T1); R = math.radians
P = street('orleans')
WEST = walker((-5.2, 2.6), [(33.8, 38.0, [(-2.6, 2.75), (-0.2, 2.95)])])
card("juanold_N", loc=(0.75, 3.1, 0), scale=1.0, t0=T0, t1=T1, emis=0.4, z_lift=0.14)
card("west_N", path=WEST, scale=1.0, t0=T0, t1=T1, emis=0.4, z_lift=0.14)
JH = Vector((0.75, 3.1, 1.7)); WH = lambda t: WEST(t) + Vector((0, 0, 1.7))
cam, E = camera()
cam_keys(cam, E, [
    (32.2, (-1.8, -3.2, 3.2), Vector((0.0, 6.0, 4.2)), Vector((0, 5.5, 3.5)), 24, 6.0),                     # balconies in the sunset
    (34.6, (-2.6, -1.2, 1.7), WH(34.6), WH(34.6), 28, 3.5),                                                  # a writer, hunting
    (37.4, (-0.9, -1.0, 1.75), Vector((0.3, 3.0, 1.6)), JH, 26, 3.2),                                        # an old man with a hat
    (40.9, (-0.1, 0.5, 1.75), WH(40.9), WH(40.9), 34, 2.8),                                                   # 'You're supposed to be dead.'
    (44.2, (0.15, 0.8, 1.76), JH, JH, 36, 2.6),                                                               # 'I was.'
    (47.1, (0.2, 0.55, 1.76), JH, JH, 40, 2.6),
])
finalize(cam, E, "N", samples=8, res=(432, 768), exposure=0.0)
