"""Movement test (0-5 s): on the beach he walks a full circle, so we see him from the side, from behind, three-quarter and
from the front; then he turns on the spot to face us and waves. One fixed set, one slow camera."""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 0.0, 5.0
s = reset(T0, T1); R = math.radians
beach()
C, RAD = (0.0, 0.55), 0.7
pts = [(C[0] + RAD * math.cos(R(-90 + 15 * k)), C[1] + RAD * math.sin(R(-90 + 15 * k))) for k in range(1, 25)]   # counter-clockwise, all the way round
SOL = walker((C[0], C[1] - RAD), [(0.25, 3.45, pts)])
card("sold_T", path=SOL, scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, 0), (3.55, -90)])
MID = Vector((C[0], C[1], 0.95))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (0.0, -3.6, 1.5), MID + Vector((0, 0, -0.1)), MID, 32, 6.0),
    (3.4, (0.1, -3.4, 1.48), MID + Vector((0, -0.2, -0.1)), MID, 32, 6.0),
    (5.0, (0.05, -2.3, 1.45), Vector((C[0], C[1] - RAD, 1.15)), Vector((C[0], C[1] - RAD, 1.4)), 32, 5.0),   # closer for the wave
])
finalize(cam, E, "T", samples=8, res=(288, 512), exposure=-0.35)
