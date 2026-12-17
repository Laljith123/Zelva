"""Part 2, scene H: the safe house (13.2-31.3 s). The board of 27 agents who never existed, red string between them.
Juan takes one off the board ('killed'), holds up the obituary: 'Poor man. His widow will need money.' Berlin pays her a pension."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 13.2, 31.3
s = reset(T0, T1); R = math.radians
P = office('safehouse')
gone = [o for o in bpy.data.objects if o.name in ("ac3", "ap3")]
for o in gone: key_vis(o, None, 21.6)                       # the agent he kills off comes down
cards = P['cards']
card("juan_H", loc=(-0.55, 2.35, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("harris_H", loc=(1.3, 2.3, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
JH = Vector((-0.55, 2.35, 1.58)); HH = Vector((1.3, 2.3, 1.6))
cam, E = camera()
cam_keys(cam, E, [
    (13.2, (-1.3, 1.6, 2.15), cards[0] + Vector((0.1, 0, -0.1)), cards[0], 30, 3.0),                      # the army of ghosts, card by card
    (16.0, (0.1, 1.5, 2.0), cards[13] + Vector((0, 0, -0.1)), cards[13], 30, 3.0),
    (18.3, (1.2, 1.5, 2.0), cards[8] + Vector((0, 0, -0.1)), cards[8], 30, 3.0),                          # not one of them is real
    (20.0, (0.3, -0.8, 1.75), Vector((0.3, 2.6, 1.6)), JH, 24, 4.0),
    (21.5, (-0.3, 0.6, 1.75), Vector((-0.3, 2.6, 1.95)), Vector((-0.25, 2.9, 2.2)), 28, 3.0),             # down comes one
    (23.6, (-0.4, 0.8, 1.55), JH + Vector((0.05, 0, -0.15)), JH, 32, 2.8),                                 # the obituary
    (26.6, (-0.55, 1.15, 1.56), JH, JH, 36, 2.6),                                                          # 'Poor man.'
    (29.0, (0.4, -0.3, 1.7), Vector((0.4, 2.4, 1.5)), HH, 26, 3.5),                                        # Berlin pays her a pension
    (31.3, (0.45, -0.1, 1.68), Vector((0.45, 2.4, 1.5)), HH, 28, 3.5),
])
finalize(cam, E, "H", samples=8, res=(432, 768), exposure=0.3)
