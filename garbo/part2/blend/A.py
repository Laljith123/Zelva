"""Part 2, scene A: the beach at Calais, night (61.6-68.6 s). German soldiers in steel helmets watch an empty sea,
a searchlight sweeps it, the guns point at nothing. Twenty-one divisions wait for an army that isn't there."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 61.6, 68.6
s = reset(T0, T1); R = math.radians
P = beach('calais')
sl = P['searchlight']
for t, a in ((T0, -35), (64.0, 10), (66.3, -20), (T1, 15)):
    sl.rotation_euler = (R(70), 0, R(a)); sl.keyframe_insert("rotation_euler", frame=F(t))
for i, (x, y) in enumerate(P['soldiers']):
    card(f"soldier{i}_A", loc=(x, y, 0), scale=1.0, t0=T0, t1=T1, emis=0.35, z_lift=0.06)
cam, E = camera()
cam_keys(cam, E, [
    (61.6, (0.6, 0.6, 1.2), Vector((0.2, 6, 1.5)), Vector((0.0, 4.6, 1.5)), 24, 3.5),                      # behind the soldiers
    (64.8, (-0.4, 1.4, 2.0), Vector((0.0, 16, 0.6)), Vector((0.0, 6, 1.4)), 22, 6.0),                      # the empty sea
    (T1, (-0.8, 0.9, 3.4), Vector((0.0, 20, 0.4)), Vector((0.0, 8, 1.0)), 20, 8.0),                        # rising: nothing out there
])
finalize(cam, E, "A", samples=8, res=(432, 768), exposure=0.9)
