"""Scene Z: the Champ de Mars, a month later, evening (47.6 s to the end).
The con man strolls back toward us under the tower, holds up a fresh letter, winks: to sell it again. The camera rises up the tower for the title."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
from blocking_lib import walker
sys.path.insert(0, os.environ.get('CJ', '/home/user/cj') + '/audio')
from timeline import END
T0, T1 = 47.6, END
s = reset(T0, T1); R = math.radians
champ(evening=True)
CON = walker((1.2, 27.0), [(47.75, 50.6, [(0.4, 20.5)])])
card("con_Z", path=CON, scale=0.97, t0=T0, t1=T1, emis=0.4, face=[(T0, -97), (50.7, -88)])
HD = lambda t: CON(t) + Vector((0, 0, 1.62))
cam, E = camera()
K = []
for t in (47.6, 48.3, 49.0, 49.7, 50.4, 51.0):
    h = HD(t); K.append((t, h + Vector((-0.55, -3.4, -0.25)), h + Vector((0.05, 0, -0.1)), h, 30, 3.5))   # he walks toward us, the tower behind
h = HD(51.0)
K += [(51.9, h + Vector((-0.4, -1.7, -0.15)), h + Vector((0.0, 0, -0.08)), h, 32, 3.0),          # holds up the letter: again
      (52.6, h + Vector((-0.6, -2.4, 0.2)), h + Vector((0.0, 2.0, 0.6)), h, 26, 4.0),
      (END, h + Vector((-1.4, -6.0, 3.5)), TW + Vector((0, 0, 210)), TW + Vector((0, 0, 120)), 20, 11.0)]   # up the tower: the title
cam_keys(cam, E, K)
planned(53.4, END)        # the tower under the title
finalize(cam, E, "Z", samples=8, res=(288, 512), exposure=0.15)
