"""Scene P: Paris, Gare de Lyon, the night of 16 September 1890 (28.0-35.4 s), and the ending (53.0-58.5 s).
Out of the tunnel's black onto the steam and gaslight of the platform: the PARIS board, whip down to a porter
walking the train calling "Monsieur? Monsieur Le Prince?", he opens the compartment door, we go in over his shoulder:
the seat is empty, the rack is empty, the lamp still swings. Ending: the same empty compartment, the lamp gutters out.
Run: python paris.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib, coachlib
from blocking_lib import walker

T0, T1 = 28.0, 58.5
s = reset(T0, T1)
R = math.radians
random.seed(1890)

M = dict(
    stone=tex_mat("stone", "noise", (0.42, 0.38, 0.32), (0.58, 0.53, 0.45), scale=3, rough=0.8, bump=0.15),
    coping=tex_mat("coping", "noise", (0.55, 0.52, 0.47), (0.7, 0.67, 0.6), scale=6, rough=0.7, bump=0.2),
    paving=wet_mat("paving", (0.08, 0.075, 0.07), puddle=0.45),
    ashlar=tex_mat("ashlar", "brick", (0.7, 0.64, 0.53), (0.64, 0.58, 0.48), scale=0.9, rough=0.8, bump=0.2, grime=0.35),
    ballast=tex_mat("ballast", "voronoi", (0.12, 0.11, 0.1), (0.3, 0.28, 0.25), scale=40, rough=0.9, bump=0.6),
    green=pbr("coachgreen", (0.035, 0.09, 0.06), 0.32, **{"Coat Weight": 0.5}), maroon=pbr("coachred", (0.2, 0.035, 0.03), 0.35, **{"Coat Weight": 0.5}),
    gold=pbr("gold", (0.85, 0.62, 0.25), 0.28, 1.0), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0),
    roof=pbr("coachroof", (0.18, 0.17, 0.16), 0.7), under=pbr("under", (0.05, 0.045, 0.04), 0.6, 0.3),
    iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), ironp=pbr("ironpaint", (0.1, 0.17, 0.15), 0.45, 0.2),
    glass=pbr("glass", (0.85, 0.9, 0.95), 0.03, **{"Transmission Weight": 1.0, "IOR": 1.45}),
    cloth=tex_mat("cloth", "noise", (0.25, 0.05, 0.06), (0.34, 0.08, 0.09), scale=60, rough=0.9, bump=0.3),
    cloth2=tex_mat("cloth2", "noise", (0.25, 0.05, 0.06), (0.34, 0.08, 0.09), scale=60, rough=0.9, bump=0.3),
    wood=tex_mat("panel", "wave", (0.22, 0.11, 0.05), (0.36, 0.19, 0.09), scale=6, rough=0.35, bump=0.05),
    coachlamp=emit("coachlamp", (1, 0.75, 0.45), 6),
    enamel=pbr("enamel", (0.06, 0.12, 0.32), 0.25), white=pbr("whiteenamel", (0.9, 0.88, 0.82), 0.3), black=pbr("black", (0.02, 0.02, 0.02), 0.4),
    poster1=pbr("poster1", (0.75, 0.55, 0.2), 0.8), poster2=pbr("poster2", (0.55, 0.15, 0.1), 0.8),
    lampglow=emit("lampglow", (1, 0.72, 0.4), 8), winglow=emit("winglow", (1.0, 0.68, 0.38), 1.2),
    roofglass=pbr("roofglass", (0.03, 0.04, 0.07), 0.2),
)
coachlib.M = M

# ------------------------------------------------------------------ night: deep blue sky through the glass roof, gaslight on wet stone
world((0.02, 0.025, 0.05), 0.35, sky=((0.06, 0.07, 0.14), (0.01, 0.015, 0.04)))
moon = light("SUN", (0, 0, 10), 0.35, (0.55, 0.65, 1.0), 2.0)
moon.rotation_mode = "QUATERNION"; moon.rotation_quaternion = Vector((-0.4, 0.3, -0.85)).to_track_quat("-Z", "Y")

# ------------------------------------------------------------------ platform, tracks, the station building with lit windows
box("platform", (-2.05, -12, -0.5), (6.0, 60, 1.0), M["stone"])
box("paving", (-2.15, -12, 0.0), (5.8, 60, 0.02), M["paving"])
box("coping", (0.82, -12, 0.0), (0.26, 60, 0.05), M["coping"], bevel=0.01)
box("ballast", (3.0, -12, -1.0), (5.0, 60, 0.3), M["ballast"])
box("farwall", (6.2, -12, -0.2), (0.5, 60, 1.6), M["ashlar"])
box("farplat", (9.0, -12, 0.3), (5, 60, 0.6), M["stone"])
box("building", (-5.4, -12, 3.5), (0.6, 60, 7.0), M["ashlar"])
for k in range(-6, 3):
    y = k * 5.0 + 1.0
    box(f"win{k}", (-5.09, y, 2.3), (0.04, 1.5, 2.8), M["winglow"])
    for dz in (1.3, 2.3, 3.3): box(f"wb{k}{dz}", (-5.06, y, dz), (0.04, 1.56, 0.05), M["iron"])
    box(f"wm{k}", (-5.06, y, 2.3), (0.04, 0.05, 2.8), M["iron"])
    box(f"arch{k}", (-5.04, y, 3.85), (0.1, 1.8, 0.3), M["stone"])
    if k % 2 == 0: box(f"post{k}", (-5.07, y + 2.5, 1.7), (0.02, 0.8, 1.15), M["poster1"] if k % 4 else M["poster2"])
for y in (-7.5, -2.5, 4.0):
    box(f"bench{y}", (-4.55, y, 0.45), (0.45, 1.8, 0.06), M["wood"]); box(f"benchb{y}", (-4.78, y, 0.75), (0.05, 1.8, 0.45), M["wood"])
# the great iron shed: columns, trusses, dark glass roof high above
for k in range(-8, 4):
    y = k * 6.0
    cyl(f"col{k}", (-2.6, y, 3.6), 0.13, 7.2, M["ironp"], v=16)
    cyl(f"colb{k}", (-2.6, y, 0.25), 0.2, 0.5, M["ironp"], v=16)
    box(f"truss{k}", (2.0, y, 7.3), (16, 0.14, 0.3), M["ironp"])
    for dx in (-4, 0, 4, 8): box(f"tie{k}{dx}", (dx, y, 7.9), (0.08, 0.1, 1.2), M["ironp"])
box("roofglass", (2.0, -12, 8.5), (16, 60, 0.02), M["roofglass"])
for j in range(-40, 14): box(f"gb{j}", (2.0, j * 1.2, 8.45), (16, 0.04, 0.06), M["iron"])
# the enamel name board, both faces: PARIS
SIGN = Vector((-1.2, -3.0, 4.6))
box("signboard", SIGN, (2.4, 0.06, 0.55), M["enamel"], bevel=0.01)
text3d("PARIS", SIGN + Vector((0, -0.035, -0.11)), 0.36, M["white"], rot=(R(90), 0, 0), extrude=0.006)
text3d("PARIS", SIGN + Vector((0, 0.035, -0.11)), 0.36, M["white"], rot=(R(90), 0, R(180)), extrude=0.006)
for dx in (-1.0, 1.0): box(f"sigrod{dx}", (SIGN.x + dx, SIGN.y, SIGN.z + 0.9), (0.03, 0.03, 1.3), M["iron"])
# gas lanterns on the columns, pools of warm light on the wet paving
for k in range(-8, 4):
    y = k * 6.0
    p = Vector((-2.35, y, 3.4)); box(f"lbr{k}", (-2.47, y, 3.65), (0.25, 0.04, 0.04), M["ironp"])
    sphere(f"lglass{k}", p, 0.11, M["lampglow"], sub=2).visible_shadow = False
    cyl(f"lcap{k}", p + Vector((0, 0, 0.14)), 0.13, 0.06, M["ironp"])
    light("POINT", p, 45, (1, 0.68, 0.38), 0.1)
# a luggage trolley and two trunks further up the platform (other people's luggage)
box("trolley", (-1.6, 3.2, 0.35), (1.0, 1.6, 0.06), M["wood"])
for dy in (-0.6, 0.6): cyl(f"tw{dy}", (-1.6, 3.2 + dy, 0.18), 0.16, 1.05, M["iron"], rot=(0, R(90), 0), v=16)
box("trunk1", (-1.6, 2.9, 0.58), (0.8, 0.6, 0.42), M["maroon"], bevel=0.02); box("trunk2", (-1.55, 3.55, 0.52), (0.6, 0.5, 0.3), M["stone"], bevel=0.02)

# ------------------------------------------------------------------ the train, standing at the platform; his compartment door at y = 0 opens
coachlib.coach(-7.0, 7.0, door_open=0.0)
coachlib.coach(-21.2, -7.2)
bpy.data.objects['clamp-7.03'].hide_render = True      # our lamp hangs there instead
for o in list(bpy.data.objects):          # far side windows: the dark far platform, not daylight
    if o.name.startswith("fw"): o.data.materials[0] = M["glass"]
XS, ZF = coachlib.XS, coachlib.ZF
hinge = bpy.data.objects.new("doorhinge", None); s.collection.objects.link(hinge); hinge.location = (XS - 0.02, 0.4, 0)
dp = [box("door_pan", (0, -0.4, (ZF + 0.05 + 1.45) / 2), (0.04, 0.8, 1.45 - ZF - 0.05), M["maroon"]),
      box("door_top", (0, -0.4, 2.42), (0.04, 0.8, 0.36), M["maroon"]),
      box("door_glass", (0.0, -0.4, 1.85), (0.01, 0.6, 0.7), M["glass"])]
for yy in (-0.78, -0.02): dp.append(box(f"door_post{yy}", (0, yy, 1.5), (0.045, 0.04, 2.15), M["maroon"]))
for zz in (ZF + 0.08, 1.47, 2.24, 2.55): dp.append(box(f"door_l{zz}", (-0.025, -0.4, zz), (0.012, 0.8, 0.018), M["gold"]))
dp.append(cyl("door_handle", (-0.05, -0.7, 1.35), 0.018, 0.12, M["brass"], rot=(R(90), 0, 0), v=10))
for o in dp: o.parent = hinge
OPEN = 30.15
for t, a in ((T0, 0), (OPEN, 0), (OPEN + 0.12, -6), (OPEN + 0.55, -92), (OPEN + 0.7, -86), (OPEN + 0.8, -88), (52.5, -88), (52.8, 0), (T1, 0)):
    hinge.rotation_euler = (0, 0, R(a)); hinge.keyframe_insert("rotation_euler", frame=F(t))
# the compartment lamp: an oil lamp on a short chain, still swinging from the jolt of the stop
piv = bpy.data.objects.new("lamppivot", None); s.collection.objects.link(piv); piv.location = (2.45, 0.0, 2.72)
lp = [cyl("lampchain", (0, 0, -0.1), 0.008, 0.2, M["brass"], v=6), cyl("lampbody", (0, 0, -0.26), 0.07, 0.14, M["brass"], v=16),
      sphere("lampglobe", (0, 0, -0.36), 0.075, M["coachlamp"], sub=2)]
lp[2].visible_shadow = False
lamp = light("POINT", (0, 0, -0.36), 35, (1, 0.72, 0.42), 0.06); lp.append(lamp)
for o in lp: o.parent = piv
t = T0
while t <= 35.6:      # dying swing, about 1.1 s period
    a = 9.0 * math.exp(-(t - T0) / 9.0) * math.sin((t - T0) * 5.7 + 0.6)
    piv.rotation_euler = (R(a), R(a * 0.35), 0); piv.keyframe_insert("rotation_euler", frame=F(t)); t += 0.08
t = 52.9
while t <= T1:        # the ending: a faint sway, and the lamp gutters out
    a = 2.0 * math.sin((t - 52.9) * 5.7)
    piv.rotation_euler = (R(a), 0, 0); piv.keyframe_insert("rotation_euler", frame=F(t)); t += 0.1
fl = [(T0, 35), (52.9, 28), (56.6, 26), (56.75, 8), (56.85, 24), (57.05, 5), (57.15, 18), (57.35, 2), (57.45, 10), (57.6, 0), (T1, 0)]
key_light(lamp, fl)
gm = lp[2].data.materials[0]; es = gm.node_tree.nodes["Emission"].inputs["Strength"]
for tt, e in fl: es.default_value = 6 * e / 35; es.keyframe_insert("default_value", frame=F(tt))
box("case_mark", (2.05, -0.64, 0.921), (0.6, 0.47, 0.002), tex_mat("clothmark", "noise", (0.38, 0.1, 0.1), (0.46, 0.14, 0.13), scale=60, rough=0.95, bump=0.1))   # where his case sat
light("POINT", (2.45, -0.5, 1.4), 4, (1, 0.75, 0.5), 0.3)
# steam drifting along the platform
for k in range(14):
    smoke((random.uniform(-1.6, 0.9), random.uniform(-8, 1.5), random.uniform(0.4, 2.8)), random.uniform(1.4, 2.6), (0.55, 0.55, 0.6), 0.3,
          drift=(random.uniform(-0.1, 0.15), random.uniform(0.15, 0.4), 0.2), grow=0.12, emitc=(1, 0.75, 0.5), es=0.05)

# ------------------------------------------------------------------ the porter
PORTER = walker((0.3, -4.5), [(28.0, 30.05, [(0.4, -1.4), (0.5, -0.85)])])
card("porter_P", path=PORTER, scale=1.0, t0=28.0, t1=35.4, emis=0.4)

# ------------------------------------------------------------------ camera
cam, E = camera()
PH = lambda t: PORTER(t) + Vector((0, 0, 1.5))
cam_keys(cam, E, [
    (28.0, (-1.4, -6.4, 4.4), SIGN + Vector((0.1, 0, -0.05)), SIGN, 32, 4.0),                     # out of the tunnel's black: the PARIS board
    (28.45, (-1.3, -6.3, 4.2), SIGN + Vector((0.3, 0, -0.2)), SIGN, 32, 4.0),
    (28.95, (-1.0, -6.6, 1.75), PH(28.95), PH(28.95), 24, 3.2),                                 # whip down to the porter walking the train
    (29.7, (-0.75, -4.3, 1.7), PH(29.7) + Vector((0, 0.6, 0)), PH(29.7), 24, 3.2),
    (30.35, (-0.5, -2.8, 1.7), Vector((0.9, -0.4, 1.4)), Vector((0.9, -0.4, 1.4)), 24, 3.2),        # he opens the door
    (31.05, (0.0, -0.05, 1.78), Vector((2.4, -0.1, 1.3)), Vector((2.2, -0.5, 1.1)), 20, 3.5),         # past his shoulder, into the doorway
    (31.95, (1.0, -0.05, 1.7), Vector((2.4, -0.6, 1.1)), Vector((2.35, -0.72, 1.0)), 18, 3.5),      # his seat was empty
    (32.95, (1.45, 0.4, 1.55), Vector((2.45, -0.7, 1.05)), Vector((2.4, -0.72, 0.95)), 18, 3.2),     # no body
    (33.95, (1.6, 0.45, 1.45), Vector((2.5, -0.8, 2.0)), Vector((2.5, -0.8, 2.1)), 18, 3.2),         # no luggage: the empty rack
    (35.4, (1.75, 0.45, 1.4), Vector((2.45, 0.0, 2.3)), Vector((2.45, 0.0, 2.36)), 22, 3.5),         # never found: the lamp still swings
    (53.0, (1.35, 0.6, 1.6), Vector((2.5, -0.7, 1.05)), Vector((2.45, -0.72, 1.0)), 17, 3.5),        # the ending: the empty compartment at night
    (55.6, (1.55, 0.4, 1.45), Vector((2.48, -0.72, 1.02)), Vector((2.45, -0.74, 0.98)), 19, 3.5),
    (58.5, (1.7, 0.2, 1.35), Vector((2.45, -0.75, 1.0)), Vector((2.45, -0.76, 0.97)), 21, 3.5),
])
shake(E, 28.0, 31.5, 0.006, scale=1.5)
veil(cam, [(28.0, 0.85), (28.08, 0.85), (28.35, 0.0)], col=(0.5, 0.5, 0.55))      # through a cloud of steam out of the black
finalize(cam, E, "P", samples=8, res=(432, 768), exposure=0.6, glare=1.0)
