"""Part 3, scene S: London at night, after the war (12.8-18.0 s). Fog, wet cobbles. A long black coat waits under a far lamp.
Juan walks, looks back over his shoulder: escaped Nazis might want to know who fooled them."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 12.8, 18.0
s = reset(T0, T1); R = math.radians
P = street('london')
JUAN = walker((-3.6, 2.7), [(12.9, 17.6, [(-1.2, 2.75), (1.2, 2.8)])])
card("juan_S", path=JUAN, scale=1.0, t0=T0, t1=T1, emis=0.4)
card("federico_S", loc=(5.9, 4.6, 0), scale=1.0, t0=T0, t1=T1, emis=0.12, z_lift=0.14)
JH = lambda t: JUAN(t) + Vector((0, 0, 1.55))
cam, E = camera()
cam_keys(cam, E, [
    (12.8, (-2.4, -1.4, 1.5), JH(12.8) + Vector((0.6, 0, -0.1)), JH(12.8), 28, 3.0),                          # Juan walking in the fog
    (15.2, (-0.6, -0.9, 1.55), JH(15.2), JH(15.2), 32, 2.8),                                                  # he looks back...
    (16.3, (-0.2, -0.6, 1.6), Vector((3.2, 3.9, 1.5)), Vector((5.9, 4.6, 1.5)), 38, 4.0),                    # ...a coat under the far lamp, Juan still in shot
    (18.0, (0.0, -0.5, 1.6), Vector((5.9, 4.6, 1.55)), Vector((5.9, 4.6, 1.5)), 70, 4.0),
])
finalize(cam, E, "S", samples=8, res=(432, 768), exposure=0.6)
