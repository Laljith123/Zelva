"""Scene T: the Champ de Mars, a spring morning, 1925 (0-13.9 s).
The Eiffel Tower fills the sky. Under it, at a cafe table, a well-dressed man reads the paper. 'This man is about to sell the Eiffel Tower.'
He looks up at us and grins: 'Small problem... it isn't his.' The paper on the table: THE EIFFEL TOWER IS RUSTING. He looks up at the tower."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
T0, T1 = 0.0, 13.9
s = reset(T0, T1); R = math.radians
champ()
TAB = cafe_table("ctab", (0.0, 0.0))
bistro_chair("chA", 0.55, 0.02, R(180)); bistro_chair("chB", -0.55, 0.02, R(0))
for k, (x, y) in enumerate(((3.2, -1.4), (-3.4, 1.2), (3.6, 2.6))):          # the other tables of the terrace, empty this early
    cafe_table(f"ot{k}", (x, y)); bistro_chair(f"oc{k}a", x + 0.55, y, R(180)); bistro_chair(f"oc{k}b", x - 0.55, y, R(0))
NEWS = Vector((-0.16, -0.1, 0.76)); newspaper("news", NEWS, rot_z=R(0))
cup((0.18, 0.16, 0.79))
card("con_T", loc=(0.55, 0.02, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, 180)], fwd=0.22)
HD = Vector((0.5, 0.02, 1.22))          # his head, seated
TOP = TW + Vector((0, 0, 150))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (-0.2, -3.3, 0.45), Vector((-0.6, 60, 44)), HD, 18, 8.0),           # the tower fills the sky; the man at the bottom of the frame
    (1.3, (-0.25, -3.0, 0.62), Vector((-0.3, 26, 16)), HD, 19, 8.0),
    (3.0, (-0.5, -2.3, 0.95), HD + Vector((-0.35, 3.0, 1.0)), HD, 21, 5.0),   # down to him, the tower behind
    (5.0, (-0.45, -1.45, 1.15), HD + Vector((0.0, 0.6, 0.15)), HD, 26, 3.5),
    (7.2, (-0.3, -1.15, 1.2), HD + Vector((0.0, 0.3, 0.0)), HD, 30, 3.0),     # 'it isn't his' - close, the grin
    (8.6, (-0.6, -1.45, 1.25), HD + Vector((-0.15, 0.2, -0.2)), HD, 26, 3.2),
    (9.7, (-0.62, -0.62, 1.38), NEWS + Vector((-0.02, -0.02, 0)), NEWS, 32, 3.5),  # the paper: the tower is rusting
    (11.6, (-0.6, -0.58, 1.32), NEWS + Vector((-0.02, 0.0, 0)), NEWS, 34, 3.5),
    (12.6, (-0.6, -1.9, 0.95), HD + Vector((-0.25, 3.0, 0.5)), HD, 22, 6.0),     # he looks up at the tower
    (13.9, (-0.7, -2.5, 0.8), HD + Vector((-0.4, 8.0, 3.0)), HD, 20, 8.0),
])
planned(0.0, 1.6)        # the tower first, the man at the foot of the frame
planned(9.3, 12.8)       # the newspaper insert and the move back up from it
finalize(cam, E, "T", samples=8, res=(288, 512), exposure=0.25)
