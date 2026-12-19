"""Scene N: night by the creek, 1974 (27.85-40.95 s). A young backpacker at his campfire, a list in his hand: the lost soldier, a panda,
the Abominable Snowman. Out of the dark walks the soldier, rifle in hand. 'I surrender only if my commander orders it.'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 27.85, 40.95
s = reset(T0, T1); R = math.radians
jungle(); night()
tent((-4.3, 0.35))
FIRE = campfire("fire", (-2.45, -0.85), T0, T1, big=0.9, power=55, glow=0.3)    # beside him, not in front
log_seat("seatlog", (-1.6, -0.25), -65, 1.4)    # turned three-quarters to us, toward the fire
card("pack_N", loc=(-1.6, -0.25, 0), scale=0.95, t0=T0, t1=T1, emis=0.15, face=[(T0, -155), (35.6, -40)], fwd=0.33)
SOL = walker((2.6, -0.5), [(34.7, 36.7, [(-0.35, -0.75)])])
card("sold_N", path=SOL, scale=0.95, t0=T0, t1=T1, emis=0.2, face=[(T0, 180), (36.8, 170)])
BP = Vector((-1.6, -0.25, 1.2)); SH = Vector((-0.35, -0.75, 1.6)); MID = (BP + SH) / 2
cam, E = camera()
cam_keys(cam, E, [
    (27.85, (-1.3, -3.3, 1.25), BP + Vector((0, 0, -0.15)), BP, 28, 4.0),     # at his fire with his list
    (33.0, (-1.2, -2.9, 1.22), BP + Vector((0, 0, -0.1)), BP, 31, 3.5),       # ... and the Abominable Snowman
    (35.4, (-0.7, -3.4, 1.35), MID + Vector((0.2, 0, -0.2)), BP, 24, 5.0),    # out of the dark: the soldier
    (37.4, (-0.85, -3.0, 1.4), MID + Vector((0, 0, -0.15)), MID, 26, 4.5),    # 'I surrender only if my commander orders it.'
    (40.95, (-0.8, -2.8, 1.45), SH + Vector((-0.2, 0, -0.15)), SH, 28, 4.0),
])
finalize(cam, E, "N", samples=8, res=(288, 512), exposure=1.0)
