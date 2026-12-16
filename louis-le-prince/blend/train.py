"""Scene T: in the compartment of the Dijon-Paris train, 16 September 1890, evening. From inside the leather case:
the lid opens on Louis smiling down at his camera ("Next stop, Paris. Then America."), we rise out of the case, turn to
the window, the countryside rushes by at dusk, and the train runs into a tunnel: darkness. Run: python train.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib, coachlib
from blocking_lib import walker

T0, T1 = 21.6, 28.0
s = reset(T0, T1)
R = math.radians
random.seed(1890)

M = dict(
    green=pbr("coachgreen", (0.035, 0.09, 0.06), 0.32, **{"Coat Weight": 0.5}), maroon=pbr("coachred", (0.2, 0.035, 0.03), 0.35, **{"Coat Weight": 0.5}),
    gold=pbr("gold", (0.85, 0.62, 0.25), 0.28, 1.0), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0),
    roof=pbr("coachroof", (0.18, 0.17, 0.16), 0.7), under=pbr("under", (0.05, 0.045, 0.04), 0.6, 0.3),
    iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), glass=pbr("glass", (0.85, 0.9, 0.95), 0.03, **{"Transmission Weight": 1.0, "IOR": 1.45}),
    cloth=tex_mat("cloth", "noise", (0.25, 0.05, 0.06), (0.34, 0.08, 0.09), scale=60, rough=0.9, bump=0.3),
    cloth2=tex_mat("cloth2", "noise", (0.25, 0.05, 0.06), (0.34, 0.08, 0.09), scale=60, rough=0.9, bump=0.3),
    wood=tex_mat("panel", "wave", (0.22, 0.11, 0.05), (0.36, 0.19, 0.09), scale=6, rough=0.35, bump=0.05),
    coachlamp=emit("coachlamp", (1, 0.75, 0.45), 6),
    leather=tex_mat("leather", "noise", (0.25, 0.12, 0.05), (0.36, 0.19, 0.09), scale=25, rough=0.55, bump=0.15),
    lining=tex_mat("lining", "noise", (0.25, 0.04, 0.05), (0.35, 0.07, 0.08), scale=40, rough=0.9, bump=0.2),
    darkwood=pbr("darkwood", (0.12, 0.07, 0.04), 0.5), camwood=tex_mat("camwood", "wave", (0.32, 0.16, 0.06), (0.5, 0.28, 0.12), scale=9, rough=0.35, bump=0.05),
    lensglass=pbr("lensglass", (0.02, 0.03, 0.04), 0.02, 0.0, **{"Coat Weight": 1.0}),
    field=tex_mat("field", "wave", (0.32, 0.26, 0.1), (0.45, 0.36, 0.14), scale=1.2, rough=0.9, bump=0.3),
    grass=tex_mat("grass", "noise", (0.1, 0.14, 0.04), (0.2, 0.22, 0.07), scale=3, rough=0.9, bump=0.3),
    tree=tex_mat("treeleaf", "voronoi", (0.06, 0.1, 0.03), (0.16, 0.2, 0.05), scale=8, rough=0.8, bump=0.8),
    bark=pbr("bark", (0.1, 0.08, 0.06), 0.9), pole=pbr("pole", (0.16, 0.11, 0.07), 0.8),
    stone=tex_mat("tunstone", "brick", (0.32, 0.29, 0.25), (0.26, 0.24, 0.2), scale=3, rough=0.85, bump=0.3, grime=0.6),
    hills=pbr("hills", (0.22, 0.2, 0.3), 0.9), smoke=None,
)
coachlib.M = M

# ------------------------------------------------------------------ dusk: low orange sun, violet sky
world((0.5, 0.42, 0.5), 0.55, sky=((1.0, 0.55, 0.3), (0.3, 0.3, 0.55)))
sun = light("SUN", (0, 0, 10), 3.0, (1.0, 0.62, 0.35), 1.0)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.9, 0.25, -0.2)).to_track_quat("-Z", "Y")   # streams in through the window

# ------------------------------------------------------------------ the coach (we ride in the compartment at y = 0)
coachlib.coach(-7.0, 7.0)
for o in list(bpy.data.objects):          # the far-side windows: real glass instead of the glowing panes of the station scene
    if o.name.startswith("fw"): o.data.materials[0] = M["glass"]
light("POINT", (2.45, 0.0, 2.55), 30, (1, 0.72, 0.42), 0.15)       # the oil lamp in the roof
light("POINT", (2.45, -0.6, 1.6), 6, (1, 0.75, 0.5), 0.3)

# ------------------------------------------------------------------ outside: the countryside slides past (+y) at 20 m/s, then a tunnel
land = bpy.data.objects.new("land", None); s.collection.objects.link(land)
def L(o): o.parent = land; return o
L(box("ground", (-60, -150, -0.7), (120, 420, 0.2), M["grass"]))
L(box("fields", (-60, -150, -0.58), (80, 420, 0.05), M["field"])).location.x = -55
L(box("ballast", (-1.0, -150, -0.62), (2.5, 420, 0.1), M["under"]))
for k in range(-40, 12):                       # telegraph poles every 30 m, wires
    y = k * 30.0 + 7
    L(cyl(f"pole{k}", (-2.6, y, 2.6), 0.09, 6.4, M["pole"], v=8)); L(box(f"arm{k}", (-2.6, y, 5.4), (0.9, 0.08, 0.08), M["pole"]))
for z in (5.3, 5.5):
    for x in (-2.95, -2.25): L(cyl(f"wire{x}{z}", (x, -150, z), 0.006, 420, M["iron"], rot=(R(90), 0, 0), v=4))
rr = random.Random(5)
for k in range(140):                           # trees and hedgerows at different distances (parallax)
    x = -rr.uniform(6, 60); y = rr.uniform(-340, 60); h = rr.uniform(3, 9) * (1 + abs(x) / 60)
    L(cyl(f"tt{k}", (x, y, h * 0.3), 0.15, h * 0.6, M["bark"], v=6))
    L(sphere(f"tc{k}", (x, y, h * 0.7), h * 0.35, M["tree"], sub=1))
for k in range(12):                            # violet hills far off move slowly: not parented, they barely shift
    sphere(f"hill{k}", (-160 - rr.uniform(0, 40), -260 + k * 50, -20), rr.uniform(45, 70), M["hills"], sub=2).scale = (1, 1.4, 0.55)
TUN = -(26.95 - T0) * 20.0                     # the tunnel mouth reaches our window at 26.95 s
L(box("portal", (-1.0, TUN, 3.5), (12, 1.2, 9), M["stone"]))
L(box("hillside", (-14, TUN - 60, 4), (30, 120, 14), M["grass"]))
L(box("tunL", (-1.3, TUN - 60, 2.5), (0.6, 120, 7), M["stone"]))
L(box("tunR", (6.0, TUN - 60, 2.5), (0.6, 120, 7), M["stone"]))
L(box("tunTop", (2.4, TUN - 60, 6.2), (8, 120, 0.6), M["stone"]))
for t in (T0 - 0.1, T1 + 0.1):
    land.location = (0, (t - T0) * 20.0, 0); land.keyframe_insert("location", frame=F(t))
for fc in land.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
for k in range(6):                             # engine smoke streaming past the window
    o = smoke((random.uniform(-1.5, -0.4), random.uniform(-3, 3), random.uniform(2.6, 3.6)), random.uniform(1.2, 2.0), (0.75, 0.7, 0.68), 0.35, drift=(-0.3, 9.0, 0.3), grow=0.15)
# the rocking of the coach: a gentle sway of everything inside, done on the camera instead (shake below)

# ------------------------------------------------------------------ the case on the seat, the camera inside; the lid opens toward him
CC = Vector((2.05, -0.62, 0.92)); CW, CL, CH = 0.62, 0.5, 0.34
box("case_floor", CC + Vector((0, 0, 0.02)), (CW, CL, 0.04), M["leather"])
for sgn in (1, -1):
    box(f"case_x{sgn}", CC + Vector((sgn * CW / 2, 0, CH / 2)), (0.03, CL, CH), M["leather"])
    box(f"case_y{sgn}", CC + Vector((0, sgn * CL / 2, CH / 2)), (CW, 0.03, CH), M["leather"])
    box(f"case_rimx{sgn}", CC + Vector((sgn * CW / 2, 0, CH)), (0.045, CL + 0.03, 0.02), M["darkwood"])
    box(f"case_rimy{sgn}", CC + Vector((0, sgn * CL / 2, CH)), (CW + 0.03, 0.045, 0.02), M["darkwood"])
box("case_lin", CC + Vector((0, 0, 0.045)), (CW - 0.04, CL - 0.04, 0.01), M["lining"])
pc = CC + Vector((-0.04, 0.1, 0.13))
box("pcam", pc, (0.34, 0.27, 0.2), M["camwood"], bevel=0.012)
cyl("plens", pc + Vector((0, 0.02, 0.13)), 0.07, 0.06, M["brass"], v=32)
cyl("plensg", pc + Vector((0, 0.02, 0.161)), 0.055, 0.005, M["lensglass"], v=32)
lid = bpy.data.objects.new("lidhinge", None); s.collection.objects.link(lid); lid.location = CC + Vector((0, -CL / 2, CH))
lp = [box("lid_top", (0, CL / 2, 0.02), (CW + 0.01, CL + 0.01, 0.03), M["leather"]),
      box("lid_lin", (0, CL / 2, 0.0), (CW - 0.04, CL - 0.04, 0.01), M["lining"]),
      box("lid_handle", (0, CL / 2, 0.06), (0.16, 0.03, 0.04), M["darkwood"])]
for sgn in (1, -1): lp.append(box(f"lid_side{sgn}", (sgn * CW / 2, CL / 2, -0.04), (0.03, CL, 0.08), M["leather"]))
for o in lp: o.parent = lid
OPEN = 21.75
for t, a in ((T0, 0), (OPEN, 0), (OPEN + 0.12, 8), (OPEN + 0.5, 100), (OPEN + 0.62, 93), (OPEN + 0.72, 95)):
    lid.rotation_euler = (R(a), 0, 0); lid.keyframe_insert("rotation_euler", frame=F(t))
key_vis(lid, None, None)

# ------------------------------------------------------------------ Louis, standing in the compartment over the case
LOUIS = walker((2.3, 0.55), [(24.6, 25.4, [(2.75, 0.5)])])
card("louis_T", path=LOUIS, scale=1.06, t0=T0, t1=T1, emis=0.4, z_lift=coachlib.ZF)

# ------------------------------------------------------------------ camera
cam, E = camera()
LP = lambda t: LOUIS(t) + Vector((0, 0, coachlib.ZF + 1.55))
cam_keys(cam, E, [
    (21.6, (2.03, -0.66, 1.13), Vector((2.25, 0.55, 1.85)), LP(22.0), 16, 3.0),
    (22.5, (2.03, -0.66, 1.14), Vector((2.27, 0.55, 1.88)), LP(22.5), 16, 3.0),
    (23.4, (2.1, -0.75, 1.32), Vector((2.25, 0.55, 1.9)), LP(23.4), 16, 3.0),
    (24.5, (3.15, -0.8, 1.68), Vector((2.3, 0.55, 1.72)), LP(24.5), 20, 2.8),               # up out of the case to his eye level
    (25.35, (1.75, -0.38, 1.85), Vector((1.0, 0.05, 1.8)), Vector((1.15, 0.0, 1.85)), 24, 3.0),   # turn to the window
    (26.4, (1.45, -0.12, 1.84), Vector((-0.5, 0.45, 1.65)), Vector((-2.0, 0.0, 1.5)), 26, 4.0),
    (28.0, (1.3, -0.05, 1.83), Vector((-0.6, 0.35, 1.62)), Vector((-2.0, 0.0, 1.5)), 28, 4.0),
])
shake(E, T0, T1, 0.012, scale=3.0)              # the coach rocks and rattles
shake(E, 26.9, 27.2, 0.03, scale=0.8)          # the bang of the tunnel mouth
finalize(cam, E, "T", samples=8, res=(432, 768), exposure=0.4, glare=1.0)
