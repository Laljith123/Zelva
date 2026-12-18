"""Scene R: a night platform, Paris-Est (41.0-44.6 s). An hour later the con man is on the train to Vienna:
grinning at his compartment window, he tips his hat as the carriage pulls away."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
T0, T1 = 41.0, 44.6
s = reset(T0, T1); R = math.radians
station()
car, wins, y0 = carriage()
GO = 41.8
def DX(t): u = max(0.0, t - GO); return 0.55 * u * u      # the train eases away
for t in [T0 + k * 0.05 for k in range(int((T1 - T0) / 0.05) + 2)]:
    car.location = (DX(t), 0, 0); car.keyframe_insert("location", frame=F(t))
SEAT = Vector((wins[3] - 0.55, -1.2, 0.41))     # window seat in the fourth compartment, facing the way the train goes (toward the camera)
card("con_R", path=lambda t: SEAT + Vector((DX(t), 0, 0)), scale=0.95, t0=T0, t1=T1, emis=0.5, face=[(T0, 0)], ride=True)
for k, (x, d) in enumerate(((-4, 0.2), (6, 0.35), (12, 0.25), (-9, 0.3))):    # steam along the platform edge
    smoke(Vector((x, -0.2, 0.3)), 2.2, col=(0.7, 0.72, 0.75), alpha=0.35, drift=(0.1, 0.05, 0.25), spin=d)
HD = lambda t: SEAT + Vector((DX(t), 0, 1.4))
cam, E = camera()
K = []
for t in [T0 + k * 0.2 for k in range(19)]:      # from along the platform: the lit carriage recedes behind him; it rolls toward us and past
    h = HD(t); u = min(1.0, (t - T0) / 1.6); u = u * u * (3 - 2 * u)
    cp = Vector((wins[3] + 6.5, 2.4, 2.1)).lerp(Vector((wins[3] + 4.2, 1.9, 1.75)), u) + Vector((0.55 * DX(t), 0, 0))
    K.append((t, cp, h + Vector((-1.2 * (1 - u), 0, -0.3 * (1 - u) - 0.1)), h, 22 + 6 * u, 6.0))
cam_keys(cam, E, K)
finalize(cam, E, "R", samples=8, res=(288, 512), exposure=0.9)
