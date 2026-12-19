"""Scene C: the clearing, March 1974 (40.95 s to the end). His old commander flies in, now a bookseller in a suit and glasses.
He reads the order: 'Lieutenant. You are relieved of duty.' The soldier salutes, then holds out his rifle. Up over the jungle for the title."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
sys.path.insert(0, os.environ.get('CJ', '/home/user/cj') + '/audio')
from timeline import END
T0, T1 = 40.95, END
s = reset(T0, T1); R = math.radians
jungle()
card("off_C", loc=(1.35, 0.4, 0), scale=0.97, t0=T0, t1=T1, emis=0.4, face=[(T0, 0)])
card("sold_C", loc=(2.45, 0.4, 0), scale=0.95, t0=T0, t1=T1, emis=0.4, face=[(T0, 180)])
OF = Vector((1.35, 0.4, 1.62)); SO = Vector((2.45, 0.4, 1.55)); MID = (OF + SO) / 2
cam, E = camera()
cam_keys(cam, E, [
    (40.95, (1.75, -3.1, 1.45), MID + Vector((0, 0, -0.2)), MID, 24, 5.0),     # the old commander in a suit
    (43.6, (1.7, -2.5, 1.5), MID + Vector((-0.15, 0, -0.12)), OF, 25, 3.5),      # 'You are relieved of duty.'
    (46.6, (1.85, -2.5, 1.5), MID + Vector((0.0, 0, -0.15)), SO, 24, 4.0),     # he salutes, then holds out his rifle
    (49.6, (1.9, -2.8, 1.5), MID + Vector((0.0, 0, -0.2)), MID, 22, 5.0),
    (END, (2.0, -9.0, 9.5), MID + Vector((0, 0, 0.5)), MID, 22, 14.0),       # up over the jungle: the title
])
planned(51.3, END)
finalize(cam, E, "C", samples=8, res=(288, 512), exposure=0.45)
