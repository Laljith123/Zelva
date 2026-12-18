"""Part 1, scene B: the Abwehr office in Berlin (50.25-56.25 s). A wall map of Europe full of pins, a map table.
An officer reads Agent Arabel's latest report: 'Excellent! Agent Arabel is our best man in Britain.'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 50.25, 56.25
s = reset(T0, T1); R = math.radians
P = office('berlin')
card("officer_B", loc=(-0.4, 1.65, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
card("officer2_B", loc=(1.45, 1.75, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
OH = Vector((-0.4, 1.65, 1.62))
cam, E = camera()
cam_keys(cam, E, [
    (50.25, (0.5, -2.2, 2.3), Vector((0.2, 2.9, 1.95)), Vector((0.2, 2.9, 1.95)), 28, 5.0),                # the map of Europe, the pins
    (51.9, (0.2, -1.3, 1.75), OH + Vector((0.2, 0, -0.1)), OH, 30, 3.0),
    (52.8, (-0.1, -0.3, 1.68), OH, OH, 36, 2.6),                                                           # 'Excellent!'
    (54.9, (-0.1, -1.2, 1.7), OH + Vector((0.3, 0, -0.1)), OH, 30, 3.0),                                    # 'our best man in Britain'
    (56.25, (0.0, -1.45, 1.72), OH + Vector((0.35, 0, -0.1)), OH, 28, 3.2),
])
finalize(cam, E, "B", samples=8, res=(432, 768), exposure=0.3)
