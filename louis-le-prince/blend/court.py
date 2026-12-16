"""Scene C: a New York courtroom, 1898 (42.0-51.8 s). Out of the flash's white: the court from the gallery, push in
past the lawyer to the witness stand. Adolphe Le Prince: "My father filmed it first. Two years before Edison!"; he points
to the evidence board, the camera follows to the frames of the Roundhay film; when it swings back the light has gone cold
and the stand is empty, his hat left on the rail. Push in on the empty chair. (The gunshot and the black are in the edit.)
Run: python court.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib
from blocking_lib import walker

T0, T1 = 42.0, 51.8
s = reset(T0, T1)
R = math.radians
random.seed(1898)
GONE = 49.2          # the stand is empty from here (the camera is on the evidence board)

M = dict(
    panel=tex_mat("panel", "wave", (0.16, 0.08, 0.035), (0.26, 0.14, 0.06), scale=4, rough=0.35, bump=0.04),
    wood=tex_mat("wood", "wave", (0.22, 0.11, 0.05), (0.34, 0.18, 0.08), scale=7, rough=0.3, bump=0.04),
    floor=tex_mat("floor", "wave", (0.14, 0.08, 0.04), (0.22, 0.13, 0.06), scale=2.5, rough=0.4, bump=0.05),
    wall=tex_mat("wall", "noise", (0.34, 0.31, 0.25), (0.42, 0.38, 0.31), scale=3, rough=0.9, bump=0.06, grime=0.5),
    plaster=tex_mat("plaster", "noise", (0.5, 0.47, 0.41), (0.58, 0.55, 0.48), scale=4, rough=0.9, bump=0.06),
    leather=pbr("leather", (0.18, 0.05, 0.04), 0.5), green=pbr("baize", (0.05, 0.14, 0.08), 0.9),
    brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0), iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), black=pbr("black", (0.02, 0.02, 0.02), 0.4),
    paper=pbr("paper", (0.75, 0.7, 0.58), 0.85), sepia=pbr("sepia", (0.55, 0.42, 0.26), 0.7), sepiad=pbr("sepiad", (0.16, 0.11, 0.07), 0.7),
    red=pbr("flagred", (0.45, 0.05, 0.05), 0.8), white=pbr("flagwhite", (0.78, 0.76, 0.7), 0.8), blue=pbr("flagblue", (0.05, 0.07, 0.25), 0.8),
    felt=pbr("hatfelt", (0.04, 0.035, 0.03), 0.7), glow=emit("lampglow", (1, 0.75, 0.45), 6),
)
win_m = emit("window", (0.95, 0.93, 0.85), 2.4)
wes = win_m.node_tree.nodes["Emission"].inputs["Strength"]

# ------------------------------------------------------------------ the light: afternoon sun through tall windows; it goes cold and dim when he is gone
world((0.4, 0.38, 0.35), 0.25)
wn = bpy.context.scene.world.node_tree.nodes["Background"]
sun = light("SUN", (0, 0, 10), 3.0, (1.0, 0.85, 0.65), 1.0)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.75, 0.45, -0.5)).to_track_quat("-Z", "Y")
for t, e, we, wc, ws in ((T0, 3.0, 2.4, (0.4, 0.38, 0.35), 0.25), (GONE, 3.0, 2.4, (0.4, 0.38, 0.35), 0.25),
                          (GONE + 0.3, 0.25, 0.5, (0.12, 0.15, 0.25), 0.18), (T1, 0.2, 0.4, (0.1, 0.13, 0.22), 0.15)):
    sun.data.energy = e; sun.data.keyframe_insert("energy", frame=F(t))
    wes.default_value = we; wes.keyframe_insert("default_value", frame=F(t))
    wn.inputs[0].default_value = (*wc, 1); wn.inputs[0].keyframe_insert("default_value", frame=F(t))
    wn.inputs[1].default_value = ws; wn.inputs[1].keyframe_insert("default_value", frame=F(t))
sun.data.color = (1.0, 0.85, 0.65); sun.data.keyframe_insert("color", frame=F(GONE))
sun.data.color = (0.6, 0.7, 1.0); sun.data.keyframe_insert("color", frame=F(GONE + 0.3))

# ------------------------------------------------------------------ the room: panelled walls, tall windows on the left, coffered ceiling
box("floor", (0, 0, -0.05), (12, 14, 0.1), M["floor"])
box("wallback", (0, 4.2, 3.2), (12, 6.4, 0.3), M["wall"], rot=(R(90), 0, 0))
box("wallright", (4.4, 0, 3.2), (14, 6.4, 0.3), M["wall"], rot=(R(90), 0, R(90)))
box("ceiling", (0, 0, 6.4), (12, 14, 0.1), M["plaster"])
for k in range(-4, 5): box(f"coffer{k}", (0, k * 1.5, 6.25), (12, 0.15, 0.25), M["wood"])
box("wainB", (0, 4.02, 1.1), (12, 0.06, 2.2), M["panel"]); box("wainR", (4.22, 0, 1.1), (0.06, 14, 2.2), M["panel"])
for k in range(-5, 6): box(f"pil{k}", (k * 1.1, 3.98, 1.1), (0.06, 0.04, 2.2), M["wood"])
box("wainrail", (0, 3.98, 2.22), (12, 0.08, 0.06), M["wood"])
# left wall with three tall windows (wall built in strips around them)
WX = -4.4
for k, (y0, y1) in enumerate(((-7, -4.4), (-3.4, -1.4), (-0.4, 1.6), (2.6, 7))):
    box(f"wl{k}", (WX, (y0 + y1) / 2, 3.2), (y1 - y0, 6.4, 0.3), M["wall"], rot=(R(90), 0, R(90)))
for k, yc in enumerate((-3.9, -0.9, 2.1)):
    box(f"wlow{k}", (WX, yc, 0.45), (1.0, 0.9, 0.3), M["panel"], rot=(R(90), 0, R(90)))
    box(f"whigh{k}", (WX, yc, 5.75), (1.0, 1.3, 0.3), M["wall"], rot=(R(90), 0, R(90)))
    box(f"wpane{k}", (WX - 0.12, yc, 3.0), (0.02, 1.0, 4.2), win_m)
    for dz in (1.6, 2.6, 3.6, 4.6): box(f"wbar{k}{dz}", (WX + 0.02, yc, dz), (0.04, 1.02, 0.05), M["wood"])
    box(f"wmul{k}", (WX + 0.02, yc, 3.0), (0.04, 0.05, 4.2), M["wood"])
    godray((WX + 1.6, yc + 0.6, 2.2), (R(-20), R(-62), R(15)), 3.6, 0.8, col=(1, 0.88, 0.68), es=0.12)
light("AREA", (WX + 0.6, -0.9, 3.0), 300, (1.0, 0.9, 0.75), 4.0, rot=(0, R(-90), 0))
# the judge's bench: raised, panelled, a flag and the seal behind it
box("dais", (0, 3.2, 0.3), (4.4, 1.6, 0.6), M["panel"])
box("bench_front", (0, 2.55, 1.15), (3.6, 0.12, 1.1), M["panel"])
box("bench_top", (0, 2.75, 1.72), (3.8, 0.55, 0.06), M["wood"])
for k in range(-3, 4): box(f"bfp{k}", (k * 0.5, 2.48, 1.15), (0.05, 0.03, 1.0), M["wood"])
cyl("gavelblk", (0.6, 2.7, 1.78), 0.07, 0.04, M["wood"], v=16)
box("gavel", (0.4, 2.7, 1.8), (0.2, 0.06, 0.06), M["wood"])
box("bkpanel", (0, 4.0, 2.6), (2.6, 0.05, 2.4), M["panel"])
cyl("seal", (0, 3.96, 3.4), 0.42, 0.03, M["brass"], rot=(R(90), 0, 0), v=48)
FL = Vector((1.75, 3.6, 0.6))
cyl("flagpole", FL + Vector((0, 0, 1.4)), 0.025, 2.8, M["brass"], v=10)
sphere("flagtop", FL + Vector((0, 0, 2.85)), 0.05, M["brass"])
for i in range(7):   # stripes of a hanging flag
    box(f"stripe{i}", FL + Vector((-0.38, 0, 2.6 - i * 0.12)), (0.7, 0.01, 0.12), M["red"] if i % 2 == 0 else M["white"])
box("canton", FL + Vector((-0.55, -0.006, 2.42)), (0.36, 0.01, 0.42), M["blue"])
# the witness stand to the right of the bench
WS = Vector((2.1, 1.7, 0))
box("ws_dais", WS + Vector((0, 0, 0.15)), (1.1, 1.0, 0.3), M["panel"])
box("ws_front", WS + Vector((-0.1, -0.48, 0.75)), (1.1, 0.06, 0.9), M["panel"])
box("ws_side", WS + Vector((-0.63, 0, 0.75)), (0.06, 1.0, 0.9), M["panel"])
box("ws_rail", WS + Vector((-0.1, -0.48, 1.22)), (1.16, 0.12, 0.05), M["wood"])
CH = WS + Vector((0.1, 0.25, 0.3))
box("chair_seat", CH + Vector((0, 0, 0.45)), (0.45, 0.42, 0.06), M["leather"])
box("chair_back", CH + Vector((0, 0.2, 0.85)), (0.45, 0.05, 0.75), M["leather"])
for dx in (-0.2, 0.2):
    for dy in (-0.18, 0.18): box(f"cl{dx}{dy}", CH + Vector((dx, dy, 0.22)), (0.04, 0.04, 0.45), M["wood"])
# his hat, left on the rail when he is gone
hat = [cyl("hat_brim", WS + Vector((-0.35, -0.48, 1.255)), 0.15, 0.012, M["felt"], v=24), cyl("hat_crown", WS + Vector((-0.35, -0.48, 1.33)), 0.085, 0.15, M["felt"], v=24)]
for o in hat: key_vis(o, GONE, None)
# counsel tables, the bar rail, the gallery benches
for x in (-1.6, 1.0):
    box(f"table{x}", (x, 0.2, 0.75), (1.6, 0.8, 0.05), M["green"])
    for dx in (-0.7, 0.7):
        for dy in (-0.3, 0.3): box(f"tl{x}{dx}{dy}", (x + dx, 0.2 + dy, 0.37), (0.05, 0.05, 0.74), M["wood"])
    for k in range(3): box(f"paper{x}{k}", (x + random.uniform(-0.5, 0.5), 0.2 + random.uniform(-0.2, 0.2), 0.78), (0.22, 0.3, 0.004), M["paper"], rot=(0, 0, random.uniform(-0.3, 0.3)))
box("barrail", (0, -1.3, 0.85), (8, 0.08, 0.06), M["wood"])
for k in range(-20, 21): cyl(f"baluster{k}", (k * 0.2, -1.3, 0.42), 0.02, 0.84, M["wood"], v=8)
for row in range(4):
    y = -2.3 - row * 1.0
    for x0 in (-2.2, 2.2):
        box(f"pew{row}{x0}", (x0, y, 0.45), (3.0, 0.42, 0.06), M["wood"]); box(f"pewb{row}{x0}", (x0, y - 0.22, 0.8), (3.0, 0.05, 0.75), M["wood"])
for k, p in enumerate(((-2.8, -2.3), (1.5, -3.3), (2.9, -2.3), (-1.3, -4.3))):   # hats and coats left on the pews
    cyl(f"ghat{k}", (p[0], p[1], 0.49), 0.13, 0.01, M["felt"], v=20); cyl(f"ghatc{k}", (p[0], p[1], 0.56), 0.08, 0.12, M["felt"], v=20)
# hanging lamps
for k, p in enumerate(((-1.5, 1.0), (1.5, 1.0), (0, -2.5))):
    cyl(f"lcord{k}", (p[0], p[1], 5.4), 0.008, 2.0, M["black"], v=6)
    sphere(f"lglobe{k}", (p[0], p[1], 4.35), 0.18, M["glow"], sub=2).visible_shadow = False
    L = light("POINT", (p[0], p[1], 4.35), 60, (1, 0.75, 0.45), 0.15)
    key_light(L, [(T0, 60), (GONE, 60), (GONE + 0.3, 12), (T1, 10)])
# the evidence board: frames from the Roundhay film, 1888
EV = Vector((-1.4, 1.3, 0))
for a in (-0.25, 0.25):
    box(f"easel{a}", EV + Vector((a, 0.12, 0.85)), (0.04, 0.04, 1.75), M["wood"], rot=(R(-8), 0, 0))
box("easelbk", EV + Vector((0, 0.3, 0.8)), (0.04, 0.04, 1.65), M["wood"], rot=(R(18), 0, 0))
box("board", EV + Vector((0, 0.06, 1.4)), (0.95, 0.03, 0.8), M["black"], rot=(R(-8), 0, 0))
for i in range(3):    # three frames down a strip, little figures walking in a garden
    fc = EV + Vector((0, 0.04, 1.65 - i * 0.25))
    box(f"frame{i}", fc, (0.32, 0.01, 0.2), M["sepia"], rot=(R(-8), 0, 0))
    for j in range(4):
        x = -0.11 + j * 0.07 + i * 0.012
        box(f"fig{i}{j}", fc + Vector((x, -0.008, -0.02)), (0.012, 0.004, 0.08), M["sepiad"], rot=(R(-8), 0, 0))
    for sgn in (1, -1):
        for h in range(4): box(f"sp{i}{sgn}{h}", fc + Vector((sgn * 0.2, -0.006, -0.075 + h * 0.05)), (0.025, 0.004, 0.025), M["paper"], rot=(R(-8), 0, 0))
motes((0, 0, 2.6), (3.5, 3.5, 1.8), n=70, t0=T0, t1=T1, col=(1, 0.9, 0.75), es=1.6)

# ------------------------------------------------------------------ the people
JUDGE = walker((0.0, 3.25), [])
ADOLPHE = walker((2.05, 1.75), [])
LAWYER = walker((0.15, -0.55), [(42.6, 44.3, [(0.5, -0.1), (0.35, 0.9)])])
card("judge_C", path=JUDGE, scale=1.0, t0=T0, t1=GONE, emis=0.4, z_lift=0.6)
card("adolphe_C", path=ADOLPHE, scale=1.0, t0=T0, t1=GONE, emis=0.4, z_lift=0.3)
card("lawyer_C", path=LAWYER, scale=1.0, t0=T0, t1=GONE, emis=0.4)

# ------------------------------------------------------------------ camera
cam, E = camera()
AD = Vector((2.05, 1.75, 1.92))
BOARD = EV + Vector((0, 0.04, 1.42))
cam_keys(cam, E, [
    (42.0, (0.4, -6.2, 3.1), Vector((0.3, 2.5, 1.7)), Vector((0, 2.8, 1.9)), 20, 6.0),               # out of the white: the court from the gallery
    (43.6, (0.6, -3.0, 2.3), Vector((0.9, 2.0, 1.6)), Vector((0.9, 1.0, 1.6)), 22, 5.0),              # push in over the bar
    (45.0, (1.25, -1.0, 1.85), AD + Vector((-0.05, 0, -0.1)), AD, 26, 3.5),                           # the son in the witness stand
    (46.6, (1.6, -0.35, 1.9), AD + Vector((-0.02, 0, -0.04)), AD, 32, 3.0),                           # "My father filmed it first."
    (47.6, (1.2, -0.2, 1.8), AD + Vector((-0.4, 0, -0.1)), AD, 30, 3.0),                              # he points
    (48.35, (-0.6, -0.45, 1.6), BOARD, BOARD, 30, 3.0),                                               # the frames of the Roundhay film
    (48.95, (-1.15, 0.2, 1.48), BOARD, BOARD, 34, 3.0),                                               # "Two years before Edison!"
    (49.55, (-0.85, 0.05, 1.5), BOARD + Vector((0.4, 0, 0)), BOARD, 34, 3.0),
    (50.4, (1.15, -0.6, 1.7), CH + Vector((0, 0, 0.75)), CH + Vector((0, 0, 0.7)), 28, 3.0),          # swing back: the stand is empty, his hat on the rail
    (51.8, (1.55, 0.35, 1.55), CH + Vector((0, 0, 0.7)), CH + Vector((0, 0, 0.7)), 34, 3.0),          # push in on the empty chair
])
veil(cam, [(T0, 1.0), (T0 + 0.1, 1.0), (T0 + 0.55, 0.0)], col=(1.0, 0.99, 0.96))
finalize(cam, E, "C", samples=8, res=(432, 768), exposure=-0.1, glare=1.0)
