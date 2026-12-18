"""Scene B: the same salon, a quiet corner, later (29.3-41.0 s).
The con man and the eager dealer alone at a small table. He asks for a bribe: 'A man in my position... earns so little.'
That is what convinces the dealer: only a real official would dare. An envelope of cash slides across the table."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
T0, T1 = 29.3, 41.0
s = reset(T0, T1); R = math.radians
salon()
card("dealer_B", loc=(2.0, 1.75, 0), scale=0.96, t0=T0, t1=T1, emis=0.4, face=[(T0, 0)], fwd=0.2)
card("con_B", loc=(3.2, 1.75, 0), scale=0.97, t0=T0, t1=T1, emis=0.4, face=[(T0, 180)], fwd=0.2)
# the envelope of banknotes: on the table under the dealer's hand from the start, slid across at 39.0 s
cash = M_("banknotes", (0.62, 0.58, 0.42), 0.8); band = M_("cashband", (0.55, 0.12, 0.1), 0.6)
env = box("envelope", (0, 0, 0), (0.22, 0.12, 0.04), cash); bnd = box("cashband", (0, 0, 0), (0.04, 0.125, 0.045), band); bnd.parent = env
p0, p1 = Vector((2.36, 1.68, 0.745)), Vector((2.86, 1.72, 0.745))
for t in [T0, 39.0] + [39.0 + k * 0.05 for k in range(1, 17)] + [T1]:
    u = max(0.0, min(1.0, (t - 39.0) / 0.8)); u = u * u * (3 - 2 * u)
    env.location = p0.lerp(p1, u); env.rotation_euler = (0, 0, R(8) * (1 - u) - R(4) * u)
    env.keyframe_insert("location", frame=F(t)); env.keyframe_insert("rotation_euler", frame=F(t))
DL = Vector((2.04, 1.75, 1.22)); CN = Vector((3.16, 1.75, 1.24)); MID = (DL + CN) / 2
cam, E = camera()
cam_keys(cam, E, [
    (29.3, (2.6, -0.85, 1.45), MID + Vector((0, 0, -0.15)), MID, 24, 4.0),      # the two of them alone at the little table
    (31.0, (2.65, -0.35, 1.4), MID + Vector((0.1, 0, -0.1)), MID, 26, 3.5),
    (32.4, (2.3, 0.05, 1.35), CN + Vector((0, 0, -0.1)), CN, 28, 3.0),          # he asks for a bribe
    (35.7, (2.28, 0.2, 1.33), CN + Vector((0, 0, -0.08)), CN, 29, 3.0),          # 'A man in my position... earns so little.'
    (36.8, (2.85, 0.5, 1.33), DL + Vector((0, 0, -0.06)), DL, 30, 3.0),          # the dealer: so he must be real
    (38.7, (2.9, 0.45, 1.36), DL + Vector((0.05, 0, -0.08)), DL, 30, 3.2),
    (39.4, (2.62, 0.2, 1.75), Vector((2.62, 1.72, 0.95)), Vector((2.62, 1.72, 0.85)), 21, 4.0),   # the cash slides across
    (41.0, (2.62, -0.35, 1.55), MID + Vector((0, 0, -0.2)), MID, 22, 4.0),
])
planned(39.0, 40.5)    # the cash sliding across the table
finalize(cam, E, "B", samples=8, res=(288, 512), exposure=0.3)
