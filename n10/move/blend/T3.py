"""Movement test with a real 3D body (0-5 s): on the beach he walks a full circle, so we see him from every side; then he turns
on the spot to face us and waves. Same set and camera as the card test, so the two can be compared."""
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
from toon3d import Toon, animate
T0, T1 = 0.0, 5.0
s = reset(T0, T1); R = math.radians
beach()
C, RAD = (0.0, 0.55), 0.7
pts = [(C[0] + RAD * math.cos(R(-90 + 15 * k)), C[1] + RAD * math.sin(R(-90 + 15 * k))) for k in range(1, 25)]
SOL = walker((C[0], C[1] - RAD), [(0.25, 3.45, pts)])
path = lambda t: tuple(SOL(max(0.0, t))[:2])
face_at = lambda t: 0.0 if t < 3.5 else R(-90)
def wave(t):
    if t < 3.95: return {}
    k = min(1.0, (t - 3.95) / 0.3); osc = math.sin((t - 4.2) * 2 * math.pi * 2.4) * R(22) * min(1.0, max(0.0, (t - 4.2) / 0.2))
    return {"R": ({"x": R(-150), "y": R(-10), "k": k}, {"x": R(-30) + osc, "y": 0.0})}
T = Toon("sold3d")
animate(T, range(s.frame_start, s.frame_end + 1), FPS, path, face_at, gesture=wave)
MID = Vector((C[0], C[1], 1.0))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (0.0, -3.7, 1.55), MID + Vector((0, 0, -0.1)), MID, 32, 6.0),
    (3.4, (0.1, -3.5, 1.52), MID + Vector((0, -0.2, -0.1)), MID, 32, 6.0),
    (5.0, (0.05, -2.4, 1.5), Vector((C[0], C[1] - RAD, 1.2)), Vector((C[0], C[1] - RAD, 1.5)), 32, 5.0),
])
finalize(cam, E, "T", samples=8, res=(288, 512), exposure=-0.35)
