"""Part 1, scene K: MI5 in London (56.25 s to the end). A map of Britain full of pins: they are hunting a German spy
who is not even in Britain. Then three knocks at the door. It opens: Juan Pujol, hat in hand. Title."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
sys.path.insert(0, CJ + '/audio'); from timeline import END
T0, T1 = 56.25, END
s = reset(T0, T1); R = math.radians
P = office('mi5')
hinge = P['door_hinge']
for t, a in ((T0, 0), (68.05, 0), (68.2, -8), (68.75, -96), (68.9, -90), (69.0, -92), (T1, -92)):
    hinge.rotation_euler = (0, 0, R(a)); hinge.keyframe_insert("rotation_euler", frame=F(t))
JUAN = walker((4.7, -1.6), [(68.2, 69.5, [(3.15, -1.6)])])
card("juan_K", path=JUAN, scale=1.0, t0=T0, t1=T1, emis=0.45)
card("mi5a_K", loc=(1.05, 2.45, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
card("mi5b_K", loc=(0.2, 1.9, 0), scale=1.0, t0=T0, t1=T1, emis=0.4)
JH = lambda t: JUAN(t) + Vector((0, 0, 1.55)); AH = Vector((1.05, 2.45, 1.6)); BH = Vector((0.2, 1.9, 1.6))
cam, E = camera()
cam_keys(cam, E, [
    (56.25, (0.1, -1.0, 2.0), Vector((0.0, 2.94, 1.95)), Vector((0.0, 2.94, 1.95)), 34, 4.0),              # the map of Britain, the pins
    (58.6, (-1.0, -1.2, 1.7), Vector((0.6, 2.1, 1.5)), AH, 26, 3.5),                                       # the hunters
    (61.0, (-0.4, 0.3, 1.65), BH, BH, 34, 2.8),                                                            # on the telephone
    (63.2, (0.4, -2.4, 1.8), Vector((0.6, 1.6, 1.4)), BH, 24, 4.0),
    (65.6, (0.1, -0.9, 1.65), Vector((3.6, -1.6, 1.4)), Vector((3.6, -1.6, 1.4)), 28, 3.2),                 # the door
    (67.6, (0.6, -1.0, 1.62), Vector((3.6, -1.6, 1.35)), Vector((3.6, -1.6, 1.35)), 30, 3.2),              # knock, knock, knock
    (69.4, (0.75, -1.2, 1.62), JH(69.4), JH(69.4), 30, 3.0),                                               # Juan Pujol
    (T1, (1.85, -1.35, 1.62), JH(T1), JH(T1), 32, 2.8),
])
finalize(cam, E, "K", samples=8, res=(432, 768), exposure=0.3)
