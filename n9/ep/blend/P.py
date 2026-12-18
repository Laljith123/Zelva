"""Scene P: the Champ de Mars again (44.6-47.6 s). The dealer under the tower he paid for. A policeman strolls past behind him;
the dealer looks away and pulls his hat down: too embarrassed to tell anyone."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
T0, T1 = 44.6, 47.6
s = reset(T0, T1); R = math.radians
champ()
card("dealer_P", loc=(1.5, 30.0, 0), scale=0.96, t0=T0, t1=T1, emis=0.4, face=[(T0, -95), (45.9, -40), (46.6, -120)])
COP = walker((4.6, 34.6), [(44.75, 47.6, [(2.5, 31.6)])])
card("cop_P", path=COP, scale=0.98, t0=T0, t1=T1, emis=0.4, face=[(T0, 180)])
HD = Vector((1.5, 30.0, 1.62))
cam, E = camera()
cam_keys(cam, E, [
    (44.6, (0.7, 26.9, 1.45), HD + Vector((0.4, 0.0, 0.0)), HD, 30, 4.0),
    (46.2, (0.85, 27.3, 1.5), HD + Vector((0.3, 0.0, -0.02)), HD, 32, 3.6),
    (47.6, (0.95, 27.6, 1.52), HD + Vector((0.2, 0.0, -0.04)), HD, 34, 3.4),
])
finalize(cam, E, "P", samples=8, res=(288, 512), exposure=0.25)
