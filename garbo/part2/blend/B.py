"""Part 2, scene B: Berlin, 1944 (31.3-38.5 s). Hitler knows the Allies are coming. But where?
The officers over the map of France; Federico on the telephone: 'Garbo. Where will they land?'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 31.3, 38.5
s = reset(T0, T1); R = math.radians
P = office('berlin')
card("officer_B", loc=(-0.4, 1.65, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
card("federico_B", loc=(1.45, 1.75, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
OH = Vector((-0.4, 1.65, 1.62)); FH = Vector((1.45, 1.75, 1.62))
cam, E = camera()
cam_keys(cam, E, [
    (31.3, (0.3, 0.0, 1.6), Vector((0.4, 0.6, 0.8)), Vector((0.4, 0.6, 0.8)), 26, 3.0),                    # the map table, the markers
    (33.6, (-0.2, -1.2, 1.75), OH + Vector((0.3, 0, -0.15)), OH, 28, 3.2),                                 # But where?
    (35.9, (0.6, -0.4, 1.68), FH, FH, 34, 2.8),                                                            # 'Garbo...'
    (38.5, (0.75, 0.1, 1.66), FH, FH, 38, 2.6),
])
finalize(cam, E, "B", samples=8, res=(432, 768), exposure=0.3)
