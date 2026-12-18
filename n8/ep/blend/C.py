"""Scene C: inside the airliner, minutes earlier (6.75-14.3 s).
A 17-year-old at the window seat in glasses, her mother beside her, a man on the aisle. Storm outside, turbulence.
'Now it's all over,' her mother says. Lightning hits: the window blazes white."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
T0, T1 = 6.75, 14.3
s = reset(T0, T1); R = math.radians
FL = (8.2, 10.4, 13.15)
rows = cabin(FL)
# row (1, 0): seats at x 0.45 (aisle), 0.92, 1.39 (window); everyone faces the front of the plane (-y)
SEATS = {"girl_C": (1.39, -0.06), "mom_C": (0.92, -0.06), "man_C": (0.45, -0.06), "pass1_C": (-0.45, -0.06), "pass2_C": (0.92, 0.76), "pass3_C": (-1.39, 0.76)}
for n_, (x, y) in SEATS.items():
    card(n_, loc=(x, y, 0), scale=0.92 if n_ == "girl_C" else 0.97, t0=T0, t1=T1, emis=0.45, face=[(T0, -90)])
G = Vector((1.39, -0.06, 1.13)); M = Vector((0.92, -0.06, 1.17)); WIN = Vector((1.68, 0.1, 1.05))
cam, E = camera()
cam_keys(cam, E, [
    (6.75, (0.05, -2.3, 1.62), Vector((0.95, 0.0, 1.0)), M, 22, 4.5),                       # the row: storm in the window, the three of them
    (8.4, (0.25, -2.15, 1.58), Vector((1.1, 0.0, 1.02)), G, 24, 4.0),
    (10.3, (0.45, -2.05, 1.55), (G + M) / 2 + Vector((0, 0, -0.08)), G, 26, 3.5),           # seventeen, mother beside her
    (11.4, (0.55, -2.0, 1.52), M + Vector((0.08, 0, -0.1)), M, 28, 3.2),                    # 'Now it's all over.'
    (12.7, (0.6, -2.0, 1.52), M + Vector((0.18, 0, -0.1)), M, 28, 3.2),
    (13.3, (0.8, -1.95, 1.5), (G + WIN) / 2 + Vector((0, 0, -0.05)), G, 26, 3.5),           # lightning: the window blazes
    (14.3, (0.85, -1.9, 1.48), (G + WIN) / 2 + Vector((0, 0, -0.03)), G, 27, 3.5),
])
shake(E, 7.0, 12.9, 0.012); shake(E, 12.95, 14.3, 0.05, scale=1.0)
finalize(cam, E, "C", samples=8, res=(288, 512), exposure=0.2)
