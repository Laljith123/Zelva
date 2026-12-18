"""Part 2, scene R: the radio room at night (38.5-61.6 s, and 68.6 s to the end).
Juan at the set with headphones, tapping out messages about an army in Kent that does not exist. The clock: 3 a.m. on D-Day.
No answer until 8. 'I warned you! Why does no one listen?' Then the masterpiece: Calais. Ending: a message arrives from Berlin, about Juan."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
sys.path.insert(0, CJ + '/audio'); from timeline import END
T0, T1 = 38.5, END
s = reset(T0, T1); R = math.radians
P = office('safehouse', night=True)
for o in [o for o in bpy.data.objects if o.name.startswith('rchair')]: bpy.data.objects.remove(o, do_unlink=True)   # Juan stands at the set
# the wall clock gets hands: 3 o'clock, then the hours crawl to 8
cpos = Vector((-1.9, 2.93, 2.65))
cface = cyl("clockface2", cpos, 0.2, 0.03, emit("clockglow", (0.9, 0.86, 0.75), 0.25), rot=(R(90), 0, 0), v=32)
for nm, ln, w in (("hour", 0.11, 0.022), ("minute", 0.16, 0.014)):
    piv = bpy.data.objects.new(nm + "piv", None); s.collection.objects.link(piv); piv.location = cpos + Vector((0, -0.03, 0))
    hnd = box(nm + "hand", (0, 0, ln / 2), (w, 0.006, ln), pbr("clockhand", (0.02, 0.02, 0.02), 0.4)); hnd.parent = piv
    for t, hrs in ((T0, 2.6), (45.6, 3.0), (47.2, 3.0), (51.2, 8.0), (T1, 8.3)):
        a = hrs * 30 if nm == "hour" else hrs * 360
        piv.rotation_euler = (0, R(a), 0); piv.keyframe_insert("rotation_euler", frame=F(t))
# the radio dial pulses while he sends
rl = P['radiolight']; key_light(rl, [(t, 6 + 10 * ((k % 2) == 0)) for k, t in enumerate([38.5 + i * 0.18 for i in range(40)])] + [(46, 5), (51.0, 5), (51.2, 18), (51.6, 6), (69.2, 6), (69.4, 22), (69.8, 7), (T1, 7)])
papers("msgs", Vector((2.6, -0.1, 0.785)), 7, 0.25, seed=9)
card("juan_R", loc=(2.0, 0.15, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
card("harris_R", loc=(0.75, 1.55, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
JH = Vector((2.0, 0.15, 1.58)); HH = Vector((0.75, 1.55, 1.6)); RAD = Vector((2.6, 0.35, 0.95))
cam, E = camera()
cam_keys(cam, E, [
    (38.5, (2.9, -0.45, 1.25), RAD + Vector((0, 0, -0.05)), RAD, 30, 2.2),                                  # the glowing dial, the morse key
    (40.1, (2.8, -1.5, 1.5), (RAD + JH) / 2, (RAD + JH) / 2, 28, 3.0),                                 # pull back off the dial, never across Juan
    (41.4, (1.4, -1.3, 1.6), JH + Vector((0.3, 0, -0.2)), JH, 28, 2.8),                                   # five hundred messages
    (44.6, (0.6, -1.8, 1.8), Vector((0.8, 1.2, 1.5)), JH, 24, 3.5),
    (45.9, (-1.5, 1.6, 2.45), cpos, cpos, 34, 3.0),                                                       # 3 a.m.
    (50.6, (-1.5, 1.6, 2.45), cpos, cpos, 34, 3.0),                                                       # ...8
    (51.8, (1.05, -0.95, 1.6), JH, JH, 26, 2.6),                                                           # 'I warned you!'
    (54.0, (1.0, -1.1, 1.62), JH + Vector((-0.15, 0.2, -0.05)), JH, 26, 3.0),
    (57.5, (0.2, -1.9, 1.7), Vector((1.27, 0.4, 1.45)), HH, 22, 3.2),                                      # the masterpiece
    (61.6, (1.05, -1.0, 1.6), JH, JH, 26, 2.8),
    (68.6, (2.9, -0.45, 1.3), RAD, RAD, 30, 2.2),                                                         # a message from Berlin
    (69.6, (2.8, -1.5, 1.5), (RAD + JH) / 2, (RAD + JH) / 2, 28, 3.0),                                 # pull back off the dial, never across Juan
    (70.6, (1.1, -1.05, 1.58), JH, JH, 26, 2.6),
    (T1, (1.25, -0.85, 1.58), JH, JH, 24, 2.4),                                                           # about Juan
])
planned(45.3, 51.3)          # the clock, 3 a.m. to 8: a planned set shot
finalize(cam, E, "R", samples=8, res=(432, 768), exposure=0.5)
