"""Scene Y: his hidden camp, the years after (19.45-27.85 s). Letters from his family: fake, he decides, and feeds one to the fire.
Years pass. His men are gone. Alone by the fire, then on his feet with his rifle: still he fights on."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 19.45, 27.85
s = reset(T0, T1); R = math.radians
jungle()
camp((6.0, -0.2))
FIRE = campfire("fire", (6.05, -1.0), T0, T1)
log_seat("seatlog", (6.0, -0.15), 65, 1.5)      # he sits turned three-quarters to us, so the sit reads
card("sold_Y", loc=(6.0, -0.15, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, -25)], fwd=0.33)
HD = Vector((6.0, -0.15, 1.2)); HDS = Vector((6.0, -0.15, 1.6))
cam, E = camera()
cam_keys(cam, E, [
    (19.45, (6.7, -3.1, 1.15), HD + Vector((0, 0, -0.15)), HD, 28, 4.0),     # by the fire with a letter
    (22.6, (6.45, -2.6, 1.15), HD + Vector((0, 0, -0.12)), HD, 32, 3.2),     # fake: into the fire
    (23.8, (6.9, -3.6, 1.6), HD + Vector((0, 0, 0.0)), HD, 26, 5.0),         # years pass, alone
    (26.0, (7.3, -4.4, 2.1), HDS + Vector((0, 0, -0.1)), HDS, 24, 6.0),      # on his feet: he fights on
    (27.85, (7.5, -4.8, 2.3), HDS + Vector((0, 0, -0.1)), HDS, 24, 6.0),
])
finalize(cam, E, "Y", samples=8, res=(288, 512), exposure=0.45)
