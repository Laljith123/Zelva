"""Scene L: a clearing in the jungle, late 1945 (14.0-19.45 s). A plane roars over the trees; paper leaflets flutter down: THE WAR IS OVER.
The soldier catches one, reads it, crumples it: 'A trick. They want us to give up.'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 14.0, 19.45
s = reset(T0, T1); R = math.radians
jungle()
pl = plane_model()
for t in (T0, 17.4):
    u = (t - T0) / (17.4 - T0); pl.location = (-60 + 120 * u, -16.0, 26.0); pl.rotation_euler = (R(4), 0, 0); pl.keyframe_insert("location", frame=F(t))
for fc in pl.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
CATCH = 16.6
fl = leaflets((2.0, -9.0), 14.5, T1, n=70, spread=12, z0=24, land=(1.85, -0.8, CATCH))
key_vis(fl[0], 14.5, CATCH)              # the one he catches is in his hand from here on
card("sold_L", loc=(2.0, -1.0, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, 100), (16.0, 80)])
HD = Vector((2.0, -1.0, 1.6))
cam, E = camera()
cam_keys(cam, E, [
    (14.0, (2.5, 0.95, 0.9), Vector((-6.0, -16.0, 24.0)), HD, 20, 9.0),        # the plane over the trees
    (15.3, (2.5, 0.95, 0.95), Vector((1.0, -12.0, 14.0)), HD, 20, 9.0),        # leaflets fluttering down
    (16.4, (2.45, 0.95, 1.2), HD + Vector((0, 0, 0.1)), HD, 28, 4.0),          # he catches one
    (18.2, (2.3, 0.7, 1.3), HD + Vector((0, 0, -0.05)), HD, 32, 3.2),         # 'A trick.'
    (19.45, (2.25, 0.6, 1.32), HD + Vector((0, 0, -0.05)), HD, 33, 3.0),
])
planned(14.0, 15.9)      # the plane and the leaflets
finalize(cam, E, "L", samples=8, res=(288, 512), exposure=0.45)
