"""Scene H: a grand hotel salon, Paris (13.9-29.3 s).
A forged letter from the ministry. The finest hotel in town. Five scrap dealers seated round a long table, the con man standing at its head:
'Gentlemen. The city is selling the tower, for scrap. Not a word to anyone.' One dealer wants it badly, but: 'Why all the secrecy?'"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from eset import *
T0, T1 = 13.9, 29.3
s = reset(T0, T1); R = math.radians
SEATS = salon()
WHO = {"dealer_H": (-1, 0), "d2_H": (1, 0), "d3_H": (-1, 1), "d4_H": (1, 1), "d5_H": (-1, 2)}
for n_, k in WHO.items():
    x, y, face = SEATS[k]
    card(n_, loc=(x, y, 0), scale=0.96, t0=T0, t1=T1, emis=0.4, face=[(T0, face)], fwd=0.2)
card("con_H", loc=(0.0, 2.3, 0), scale=0.97, t0=T0, t1=T1, emis=0.4, face=[(T0, -90)])
CON = Vector((0.0, 2.3, 1.66)); DL = Vector((-0.86, -1.05, 1.2)); LET = Vector((-0.24, -1.42, 0.8))
cam, E = camera()
cam_keys(cam, E, [
    (13.9, (0.12, -1.88, 1.36), LET + Vector((0, 0.0, 0)), LET, 34, 3.0),       # the forged letter: ministry heading, CONFIDENTIEL
    (15.4, (0.1, -2.25, 1.5), LET + Vector((0.05, 0.3, 0.05)), LET, 28, 3.5),
    (16.6, (0.0, -4.6, 2.7), Vector((0.0, 0.8, 1.1)), Vector((0, 0.3, 1.0)), 20, 8.0),   # the finest hotel in Paris: the whole salon
    (18.4, (0.0, -3.9, 2.45), Vector((0.0, 1.0, 1.25)), CON, 22, 6.0),           # the dealers round the table, the man at its head
    (19.9, (0.0, -3.2, 2.2), CON + Vector((0, 0, -0.25)), CON, 24, 5.0),
    (21.6, (0.25, -1.9, 2.05), CON + Vector((0, 0, -0.1)), CON, 44, 3.5),       # 'The city is selling the tower...'
    (24.6, (0.3, -1.4, 1.95), CON + Vector((0, 0, -0.08)), CON, 50, 3.2),          # '...not a word to anyone'
    (25.6, (0.15, -2.75, 1.55), DL + Vector((0.15, 0.0, -0.08)), DL, 28, 3.2),     # one dealer wants it badly
    (27.6, (0.05, -2.5, 1.45), DL + Vector((0.08, 0.0, -0.05)), DL, 30, 3.0),     # 'Why all the secrecy?'
    (29.3, (0.02, -2.42, 1.43), DL + Vector((0.06, 0.0, -0.05)), DL, 31, 3.0),
])
planned(13.9, 16.0)      # the letter insert
finalize(cam, E, "H", samples=8, res=(288, 512), exposure=0.3)
