"""Part 1, scene M: the British embassy in Madrid, 1941 (0-13.9 s).
Sun through the window, the clerk stamping papers. Juan Pujol walks in, hat on, offers to spy for Britain.
'We are not interested. Good day.' He tries three times: three stamps, three no's, and he walks out."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from sets import *
from blocking_lib import walker
T0, T1 = 0.0, 13.9
s = reset(T0, T1); R = math.radians
P = office('embassy')
D = P['desk']
# the rubber stamp comes down three times, a stamped paper slides onto a pile each time
st = bpy.data.objects['stamp']; base = st.location.copy()
for t, z in ((T0, 0), (10.7, 0), (10.95, 0.25), (11.05, 0), (11.55, 0.25), (11.65, 0), (12.15, 0.25), (12.25, 0), (T1, 0)):
    st.location = base + Vector((0, -0.25 if T0 < t < T1 else 0, z)); st.keyframe_insert("location", frame=F(t))
# Juan: in through the door, to the desk; at the end, back out
JUAN = walker((3.1, -2.6), [(1.4, 4.6, [(2.2, -1.0), (0.55, 0.7)]), (10.65, 13.6, [(1.6, -0.6), (3.0, -2.3)])])
card("juan_M", path=JUAN, scale=1.0, t0=T0, t1=T1, emis=0.45)
card("clerk_M", loc=(0.35, 2.3, 0), scale=1.0, t0=T0, t1=T1, emis=0.45)
JH = lambda t: JUAN(t) + Vector((0, 0, 1.55)); CH = Vector((0.35, 2.3, 1.55))
cam, E = camera()
cam_keys(cam, E, [
    (0.0, (-2.6, -3.6, 2.4), Vector((-1.2, 2.2, 2.2)), Vector((-1.2, 2.6, 2.2)), 24, 5.0),                    # sun through the window, the flag
    (1.6, (-1.9, -3.4, 2.1), Vector((0.2, 2.0, 1.5)), CH, 24, 4.5),                                       # the clerk at his stamps
    (3.4, (-0.6, -2.6, 1.75), JH(3.4) + Vector((0, 0.8, -0.1)), JH(3.4), 26, 3.5),                          # a farmer in a good hat walks in
    (5.4, (1.6, -0.6, 1.75), Vector((0.45, 1.55, 1.5)), JH(5.4), 26, 3.0),                                  # over his shoulder: the offer, both faces in                                   # side on: the offer
    (7.3, (2.15, 0.95, 1.6), Vector((0.4, 1.7, 1.5)), CH, 28, 3.0),
    (8.4, (1.6, 0.55, 1.62), CH + Vector((0, 0, -0.05)), CH, 34, 2.8),                                     # 'We are not interested'
    (10.3, (1.7, 0.4, 1.6), CH + Vector((0.1, -0.3, -0.15)), CH, 32, 2.8),
    (10.75, (1.4, 1.3, 2.1), Vector((-0.1, 1.8, 1.0)), Vector((-0.25, 1.75, 0.86)), 30, 2.6),           # away from Juan's way out, round to the stamp
    (11.2, (0.7, 1.4, 2.0), Vector((-0.25, 1.75, 0.86)), Vector((-0.25, 1.75, 0.86)), 40, 2.0),                 # the stamp, three times
    (12.0, (0.6, 0.85, 1.75), JH(12.0) + Vector((-0.2, 0, -0.1)), JH(12.0), 30, 3.0),                   # back to Juan as he goes
    (12.6, (0.2, -1.6, 1.7), JH(12.6), JH(12.6), 26, 3.5),                                                  # he walks out
    (13.9, (-0.4, -1.8, 1.75), JH(13.9) + Vector((0.2, 0, 0)), JH(13.9), 24, 4.0),
])
planned(10.9, 11.9)          # the stamp, three times: a planned prop shot
finalize(cam, E, "M", samples=8, res=(432, 768), exposure=0.3)
