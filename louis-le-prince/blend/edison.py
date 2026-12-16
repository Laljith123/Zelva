"""Scene E: Edison's laboratory, West Orange, May 1891 (35.4-42.0 s). Match cut from the swinging oil lamp to a bright
electric bulb; pull back down to the Kinetoscope cabinet: a lady bends to its peephole, Edison stands by it beaming,
a gentleman waits his turn, a reporter's flash powder goes off, applause, a second flash fills the frame with white.
Run: python edison.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib
from blocking_lib import walker

T0, T1 = 35.4, 42.0
s = reset(T0, T1)
R = math.radians
random.seed(1891)

M = dict(
    brick=tex_mat("brick", "brick", (0.3, 0.12, 0.07), (0.22, 0.09, 0.06), scale=3.5, rough=0.8, bump=0.3, grime=0.5),
    wall=tex_mat("wall", "noise", (0.26, 0.28, 0.2), (0.33, 0.35, 0.26), scale=3, rough=0.85, bump=0.08, grime=0.5),
    floor=tex_mat("floor", "wave", (0.24, 0.14, 0.07), (0.34, 0.2, 0.1), scale=3, rough=0.45, bump=0.05),
    wood=tex_mat("wood", "wave", (0.28, 0.14, 0.06), (0.45, 0.24, 0.1), scale=7, rough=0.35, bump=0.05),
    darkwood=pbr("darkwood", (0.1, 0.06, 0.03), 0.45), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0),
    iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), black=pbr("black", (0.02, 0.02, 0.02), 0.4),
    plaster=tex_mat("plaster", "noise", (0.42, 0.4, 0.35), (0.5, 0.47, 0.42), scale=4, rough=0.9, bump=0.1),
    glassb=pbr("bottle", (0.02, 0.07, 0.04), 0.25),
    glassa=pbr("bottle2", (0.12, 0.05, 0.015), 0.25),
    paper=pbr("paper", (0.42, 0.38, 0.3), 0.8), banner=pbr("banner", (0.45, 0.06, 0.06), 0.7), gold=pbr("gold", (0.85, 0.62, 0.25), 0.28, 1.0),
    copper=pbr("copper", (0.8, 0.4, 0.25), 0.3, 1.0), green=pbr("dynamo", (0.08, 0.16, 0.1), 0.4, 0.3),
    bulb=emit("bulb", (1.0, 0.78, 0.45), 14), window=emit("daylight", (0.95, 0.95, 1.0), 2.2), peep=emit("peep", (1.0, 0.85, 0.6), 4),
)

# ------------------------------------------------------------------ a bright May afternoon outside, the lab lit by tall windows and new electric bulbs
world((0.55, 0.55, 0.6), 0.2)
sun = light("SUN", (0, 0, 10), 3.2, (1.0, 0.9, 0.78), 1.0)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((-0.6, 0.55, -0.5)).to_track_quat("-Z", "Y")

box("floor", (0, 0, -0.05), (14, 14, 0.1), M["floor"])
box("wallback", (0, 3.2, 2.6), (14, 5.2, 0.3), M["wall"], rot=(R(90), 0, 0))
box("wallleft", (-4.2, 0, 2.6), (14, 5.2, 0.3), M["wall"], rot=(R(90), 0, R(90)))
box("ceiling", (0, 0, 5.2), (14, 14, 0.1), M["plaster"])
box("wainscot", (0, 3.02, 0.6), (14, 0.06, 1.2), M["darkwood"])
box("wainscotL", (-4.02, 0, 0.6), (0.06, 14, 1.2), M["darkwood"])
box("wainrail", (0, 2.98, 1.22), (14, 0.08, 0.06), M["darkwood"])
for k in range(-3, 4): box(f"beam{k}", (0, k * 1.6, 5.05), (14, 0.18, 0.22), M["darkwood"])
# tall windows in the back wall: holes cut by building the wall in strips is overkill; bright panes sit just in front of the brick
for k, x in enumerate((-2.8, 2.6)):
    box(f"win{k}", (x, 3.03, 2.6), (1.3, 0.02, 2.6), M["window"])
    for dz in (1.6, 2.6, 3.6): box(f"wbar{k}{dz}", (x, 3.0, dz), (1.36, 0.04, 0.05), M["darkwood"])
    for dx in (-0.33, 0.33): box(f"wmul{k}{dx}", (x + dx, 3.0, 2.6), (0.05, 0.04, 2.6), M["darkwood"])
    box(f"wsill{k}", (x, 2.95, 1.25), (1.5, 0.15, 0.08), M["wood"])
    godray((x - 0.5, 1.8, 2.2), (R(65), 0, R(18)), 3.2, 0.7, col=(1, 0.92, 0.8), es=0.1)
for k in range(3):
    box(f"lwin{k}", (-4.03, -1.6 + k * 2.2, 2.6), (0.02, 1.1, 2.4), M["window"])
light("AREA", (0, 2.6, 2.8), 260, (0.95, 0.95, 1.0), 4.0, rot=(R(90), 0, 0))
light("AREA", (-3.6, 0, 2.8), 160, (0.95, 0.95, 1.0), 3.0, rot=(0, R(-90), 0))

# shelves of bottles and jars on the back wall, a workbench with tools, a dynamo, Edison's phonograph
for row in range(4):
    z = 1.0 + row * 0.55
    box(f"shelf{row}", (0.0, 2.85, z), (3.4, 0.35, 0.04), M["wood"])
    for k in range(14):
        x = -1.6 + k * 0.24 + random.uniform(-0.04, 0.04); h = random.uniform(0.12, 0.3)
        o = cyl(f"btl{row}{k}", (x, 2.85, z + h / 2 + 0.02), random.uniform(0.04, 0.07), h, random.choice((M["glassb"], M["glassa"], M["paper"])), v=12)
box("bench", (-3.3, 1.2, 0.9), (1.4, 2.6, 0.08), M["wood"])
for dy in (-1.1, 1.1):
    for dx in (-0.6, 0.6): box(f"bl{dy}{dx}", (-3.3 + dx, 1.2 + dy, 0.45), (0.07, 0.07, 0.9), M["darkwood"])
for k in range(7): box(f"tool{k}", (-3.2 + random.uniform(-0.4, 0.4), 0.3 + k * 0.32, 0.96), (random.uniform(0.1, 0.3), 0.05, 0.04), random.choice((M["iron"], M["brass"], M["copper"])))
cyl("dynamo", (2.9, 1.6, 0.55), 0.45, 0.9, M["green"], rot=(0, R(90), 0), v=32)
cyl("dynwheel", (3.45, 1.6, 0.55), 0.35, 0.08, M["iron"], rot=(0, R(90), 0), v=32)
box("dynbase", (2.9, 1.6, 0.1), (1.3, 0.8, 0.2), M["darkwood"])
box("phtable", (1.9, -0.4, 0.4), (0.7, 0.6, 0.8), M["darkwood"])
cyl("phcyl", (1.9, -0.4, 0.92), 0.07, 0.3, M["brass"], rot=(0, R(90), 0), v=24)
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.24, radius2=0.03, depth=0.7, location=(2.15, -0.25, 1.25), rotation=(R(70), 0, R(-140)))
bpy.context.active_object.data.materials.append(M["brass"])
# the banner over the cabinet
box("banner", (0.0, 3.0, 4.1), (3.6, 0.04, 0.6), M["banner"])
text3d("KINETOSCOPE", (0.0, 2.96, 4.0), 0.32, M["gold"], rot=(R(90), 0, 0), extrude=0.008)

# ------------------------------------------------------------------ the Kinetoscope: a waist-high wooden cabinet with a peephole viewer on top
K = Vector((0.0, 0.0, 0.0))
box("kcab", K + Vector((0, 0, 0.62)), (0.62, 0.48, 1.24), M["wood"], bevel=0.015)
for dz in (0.1, 1.2): box(f"ktrim{dz}", K + Vector((0, 0, dz)), (0.66, 0.52, 0.05), M["darkwood"])
for sgn in (1, -1): box(f"kpanel{sgn}", K + Vector((sgn * 0.315, 0, 0.66)), (0.01, 0.36, 0.8), M["darkwood"])
box("kview", K + Vector((0, -0.05, 1.32)), (0.22, 0.18, 0.12), M["darkwood"], bevel=0.01)
cyl("kpeep", K + Vector((0, -0.05, 1.39)), 0.055, 0.03, M["brass"], v=24)
cyl("kpeepglow", K + Vector((0, -0.05, 1.405)), 0.045, 0.004, M["peep"], v=24)
box("kslot", K + Vector((0.2, -0.245, 1.05)), (0.08, 0.01, 0.015), M["brass"])        # the coin slot
box("kplate", K + Vector((0, -0.245, 0.78)), (0.3, 0.01, 0.12), M["brass"])
lk = light("POINT", K + Vector((0, -0.05, 1.5)), 6, (1, 0.85, 0.6), 0.03)          # the peephole glows on the lady's face, flickering
key_light(lk, [(T0 + i * 0.04, 6 + 4 * ((i * 7) % 3 == 0)) for i in range(int((T1 - T0) / 0.04) + 1)])
# Edison's bulbs on cords over the room; the one over the cabinet opens the scene (match with the swinging oil lamp)
BULB = Vector((0.15, -0.1, 2.35))
for k, p in enumerate([BULB, Vector((-1.8, 0.8, 2.9)), Vector((1.8, 0.9, 2.8)), Vector((-0.3, 2.0, 3.0)), Vector((2.6, -1.6, 3.0))]):
    cyl(f"cord{k}", p + Vector((0, 0, (5.0 - p.z) / 2 + 0.05)), 0.006, 5.0 - p.z, M["black"], v=6)
    cyl(f"sock{k}", p + Vector((0, 0, 0.09)), 0.025, 0.06, M["brass"], v=12)
    b = sphere(f"bulb{k}", p, 0.05, M["bulb"], sub=2); b.scale = (1, 1, 1.3); b.visible_shadow = False
    light("POINT", p, 20 if k else 40, (1, 0.78, 0.45), 0.05)
piv = bpy.data.objects.new("bulbpiv", None); s.collection.objects.link(piv); piv.location = (BULB.x, BULB.y, 5.0)
for nm in ("cord0", "sock0", "bulb0"): bpy.data.objects[nm].parent = piv; bpy.data.objects[nm].location -= piv.location
t = T0
while t <= T1:     # a little sway left over from the match cut
    a = 2.2 * math.exp(-(t - T0) / 2.0) * math.sin((t - T0) * 3.0 + 0.6)
    piv.rotation_euler = (R(a), 0, 0); piv.keyframe_insert("rotation_euler", frame=F(t)); t += 0.08
motes((0, 1.0, 2.2), (3, 1.8, 1.6), n=80, t0=T0, t1=T1, col=(1, 0.92, 0.8), es=2.0)

# ------------------------------------------------------------------ the reporter's flash-powder camera
RP = Vector((-1.7, -1.35, 0))
for a in (0, 120, 240):
    box(f"rleg{a}", RP + Vector((0.25 * math.sin(R(a)), 0.25 * math.cos(R(a)), 0.7)), (0.03, 0.03, 1.45), M["darkwood"], rot=(R(10) * math.cos(R(a)), -R(10) * math.sin(R(a)), 0))
box("rcam", RP + Vector((0.0, 0.05, 1.5)), (0.3, 0.36, 0.28), M["darkwood"], bevel=0.01)
cyl("rlens", RP + Vector((0.0, 0.27, 1.5)), 0.07, 0.1, M["brass"], rot=(R(90), 0, 0), v=24)
TRAY = RP + Vector((0.35, 0.15, 2.15))
box("tray", TRAY, (0.3, 0.06, 0.03), M["iron"])
FL1, FL2 = 40.25, 41.82
for tf in (FL1, FL2):
    flash(TRAY + Vector((0, 0, 0.1)), tf, energy=9000, dur=0.3, size=0.3)
    for k in range(5):
        smoke(TRAY + Vector((random.uniform(-0.2, 0.2), random.uniform(-0.2, 0.2), 0.2)), 0.6, (0.85, 0.85, 0.85), 0.55, drift=(0.05, 0.1, 0.45), grow=0.4, t_on=tf, life=3.0)

# ------------------------------------------------------------------ the people
EDISON = walker((-0.78, 0.2), [])
LADY = walker((0.5, -0.12), [])
GENT = walker((1.05, 0.6), [])
REPORTER = walker((-1.95, -1.75), [])
card("edison_E", path=EDISON, scale=1.0, t0=T0, t1=T1, emis=0.4)
card("visitor2_E", path=LADY, scale=0.93, t0=T0, t1=T1, emis=0.4)
card("visitor1_E", path=GENT, scale=0.98, t0=T0, t1=T1, emis=0.4)
card("reporter_E", path=REPORTER, scale=0.97, t0=T0, t1=T1, emis=0.4)

# ------------------------------------------------------------------ camera
cam, E = camera()
ED = Vector((-0.78, 0.2, 1.62))
cam_keys(cam, E, [
    (35.4, (0.45, -0.55, 2.05), BULB + Vector((0, 0, -0.02)), BULB, 30, 3.5),                # a bright bulb, where the oil lamp was
    (36.3, (0.5, -1.4, 1.95), BULB + Vector((-0.05, 0.2, -0.75)), BULB, 26, 3.5),
    (37.3, (0.35, -2.9, 1.65), Vector((-0.1, 0.1, 1.15)), Vector((0, 0, 1.2)), 22, 4.0),          # down to the cabinet: the lady at the peephole, Edison beside it
    (38.4, (-1.05, -2.35, 1.62), ED + Vector((0.15, 0, -0.1)), ED, 26, 3.5),                   # "Thomas Edison"
    (39.35, (0.95, -1.25, 1.45), Vector((0.35, -0.05, 1.3)), Vector((0.45, -0.1, 1.35)), 26, 3.0),   # her face at the peephole: moving pictures
    (40.1, (0.25, -3.6, 1.75), Vector((-0.2, 0.3, 1.25)), Vector((-0.4, 0.2, 1.3)), 20, 4.5),     # wide: the flash, the applause
    (41.1, (-0.4, -2.3, 1.68), ED + Vector((0.05, 0, -0.05)), ED, 28, 3.5),                    # the world gives him the credit
    (42.0, (-0.6, -1.75, 1.66), ED + Vector((0.0, 0, 0.0)), ED, 34, 3.5),
])
shake(E, FL1 - 0.02, FL1 + 0.3, 0.01, scale=1.0)
veil(cam, [(FL2 - 0.02, 0.0), (FL2 + 0.08, 1.0), (T1 + 0.1, 1.0)], col=(1.0, 0.99, 0.96))     # the second flash fills the frame: into the courtroom
finalize(cam, E, "E", samples=8, res=(432, 768), exposure=-0.5, glare=1.0)
