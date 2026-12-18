"""Part 1, scene C: a cafe terrace in Madrid at night (13.9-32.65 s).
Juan alone at a marble table with a crazier idea. A German spymaster in a long black coat sits in;
Juan shows his fake diplomatic passport. 'You will go to London.' Ink, a codebook and money land on the table."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 13.9, 32.65
s = reset(T0, T1); R = math.radians
P = street('madrid')
ink = cyl("inkbottle", (0.12, 3.0, 0.9), 0.035, 0.09, pbr("inkglass2", (0.05, 0.12, 0.35), 0.08), v=14)
cap = cyl("inkcap", (0.12, 3.0, 0.955), 0.02, 0.025, pbr("capblack", (0.02, 0.02, 0.02), 0.4), v=10)
book = box("codebook", (-0.16, 3.25, 0.9), (0.16, 0.22, 0.035), pbr("codecover", (0.35, 0.08, 0.06), 0.6), rot=(0, 0, 0.25))
notes = [box(f"note{k}", (0.3 + k * 0.01, 3.32 - k * 0.006, 0.888 + k * 0.006), (0.15, 0.08, 0.005), pbr(f"banknote{k}", (0.85, 0.82, 0.72), 0.8), rot=(0, 0, 0.1 - k * 0.07)) for k in range(5)]
for o, t in [(ink, 28.35), (cap, 28.35), (book, 29.45)] + [(n_, 30.55 + k * 0.05) for k, n_ in enumerate(notes)]: key_vis(o, t, None)
ZL = 0.14     # people stand on the pavement
FED = walker((4.8, 2.6), [(18.9, 23.3, [(2.4, 2.8), (0.72, 3.12)])])
WAIT = walker((-5.0, 4.55), [(15.0, 19.6, [(5.0, 4.55)])])
card("juan_C", loc=(-0.62, 3.05, 0), scale=1.0, t0=T0, t1=T1, emis=0.4, z_lift=ZL)
card("federico_C", path=FED, scale=1.0, t0=T0, t1=T1, emis=0.4, z_lift=ZL)
card("waiter_C", path=WAIT, scale=1.0, t0=T0, t1=20.0, emis=0.4, z_lift=ZL)
JH = Vector((-0.62, 3.05, 1.7)); FH = lambda t: FED(t) + Vector((0, 0, 1.72))
cam, E = camera()
cam_keys(cam, E, [
    (13.9, (-2.6, -1.6, 2.7), Vector((0.0, 3.4, 1.3)), Vector((0, 3.2, 1.2)), 24, 5.0),                    # the lit cafe at night
    (15.6, (-1.5, 0.5, 1.6), JH + Vector((0.2, 0, -0.1)), JH, 30, 2.8),                                   # Juan alone with an idea
    (18.6, (-1.1, 1.3, 1.62), JH, JH, 36, 2.6),
    (20.3, (0.1, 0.1, 1.65), FH(20.3) + Vector((-0.3, 0, -0.1)), FH(20.3), 26, 3.5),                                 # a long black coat walks up
    (21.8, (0.25, 0.4, 1.63), FH(21.8) + Vector((-0.2, 0, -0.1)), FH(21.8), 26, 3.3),
    (23.3, (0.15, 0.7, 1.6), Vector((0.05, 3.1, 1.4)), Vector((0.05, 3.1, 1.5)), 28, 3.2),
    (24.8, (-1.3, 1.6, 1.72), FH(24.8) + Vector((0, 0, -0.08)), FH(24.8), 34, 2.6),                        # 'You will go to London'
    (27.5, (-1.2, 1.7, 1.7), FH(27.5) + Vector((0, 0, -0.12)), FH(27.5), 34, 2.6),
    (28.3, (-0.35, 2.05, 1.62), Vector((0.08, 3.18, 0.92)), Vector((0.08, 3.15, 0.92)), 30, 2.2),           # ink, codebook, money
    (31.2, (-0.25, 2.15, 1.55), Vector((0.1, 3.2, 0.9)), Vector((0.1, 3.2, 0.9)), 34, 2.2),
    (32.65, (-1.25, 1.4, 1.62), JH + Vector((0, 0, -0.05)), JH, 34, 2.6),                                  # Juan's grin
])
finalize(cam, E, "C", samples=8, res=(432, 768), exposure=0.0)
