"""Scene F: a beach on the island, February 1945 (6.7-14.0 s). His last orders: hold out, never surrender.
His commander, in a peaked cap: 'It may take years. But we will come back for you.' The young lieutenant salutes."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 6.7, 14.0
s = reset(T0, T1); R = math.radians
beach()
card("off_F", loc=(0.75, 0.0, 0), scale=0.98, t0=T0, t1=T1, emis=0.4, face=[(T0, 180)])
card("sold_F", loc=(-0.75, 0.0, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, 0)])
OF = Vector((0.75, 0.0, 1.62)); SO = Vector((-0.75, 0.0, 1.55)); MID = (OF + SO) / 2
cam, E = camera()
cam_keys(cam, E, [
    (6.7, (0.2, 4.2, 1.5), MID + Vector((0, 0, -0.25)), MID, 24, 5.0),        # the two of them on the sand, the sea behind
    (9.0, (0.1, 3.4, 1.5), MID + Vector((0, 0, -0.15)), MID, 26, 4.0),        # never surrender: he salutes
    (10.5, (-0.3, 2.9, 1.55), OF + Vector((-0.1, 0, -0.12)), OF, 28, 3.2),    # 'It may take years...'
    (14.0, (-0.45, 2.45, 1.58), OF + Vector((-0.05, 0, -0.1)), OF, 30, 3.0),
])
finalize(cam, E, "F", samples=8, res=(288, 512), exposure=-0.35)
