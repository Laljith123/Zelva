"""Scene B: the 1893 World's Columbian Exposition. The camera comes out of the steam of Josephine's big machine,
rises past the gold PATENT 1886, sweeps over the hall, then settles on her, the ribbon, the chef and her last line."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
from props import *
from blocking import JO_B, JUDGE_B, CHEF_B, MACHINE_B, CROWD_B

T0, T1 = 41.8, 58.08
s = reset(T0, T1); s.render.resolution_x, s.render.resolution_y = 432, 768
R = math.radians
random.seed(1893)

M = dict(
    floor=plank("fairfloor", (0.42, 0.3, 0.18), (0.36, 0.25, 0.15), w=0.12, length=2.4),
    iron=pbr("iron", (0.12, 0.2, 0.18), 0.4, 0.7), darkiron=pbr("darkiron", (0.03, 0.035, 0.04), 0.35, 0.8),
    glass=pbr("roofglass", (0.85, 0.92, 0.95), 0.05, **{"Transmission Weight": 1.0, "IOR": 1.2}),
    plaster=tex_mat("plaster", "noise", (0.88, 0.84, 0.74), (0.8, 0.76, 0.66), scale=3, rough=0.8, bump=0.1),
    copper=pbr("copper", (0.95, 0.5, 0.3), 0.2, 1.0), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0), gold=pbr("gold", (1.0, 0.76, 0.3), 0.18, 1.0),
    wood=plank("wood", (0.4, 0.22, 0.1), (0.35, 0.19, 0.09), w=0.2), darkwood=plank("darkwood", (0.16, 0.08, 0.04), (0.13, 0.06, 0.03), w=0.2),
    tin=pbr("tin", (0.78, 0.79, 0.8), 0.28, 1.0), wire=pbr("wire", (0.62, 0.64, 0.66), 0.35, 1.0),
    red=pbr("bunting_r", (0.62, 0.05, 0.06), 0.75), white=pbr("bunting_w", (0.9, 0.88, 0.82), 0.75), blue=pbr("bunting_b", (0.06, 0.12, 0.4), 0.75),
    banner=pbr("banner", (0.55, 0.06, 0.08), 0.8), velvet=tex_mat("velvet", "noise", (0.42, 0.04, 0.06), (0.3, 0.02, 0.04), scale=8, rough=0.9, bump=0.05),
    green=pbr("felt", (0.08, 0.22, 0.12), 0.85), black=pbr("black", (0.02, 0.02, 0.025), 0.5),
    arc=emit("arclamp", (1.0, 0.96, 0.9), 30), leaf=tex_mat("palm", "voronoi", (0.12, 0.3, 0.1), (0.05, 0.16, 0.05), scale=5, rough=0.6, bump=0.4),
    pot=tex_mat("pot", "noise", (0.5, 0.22, 0.12), (0.4, 0.17, 0.1), scale=4, rough=0.8, bump=0.2),
    rope=pbr("rope", (0.6, 0.06, 0.08), 0.7), ribbon=pbr("ribbon", (0.08, 0.2, 0.75), 0.5), suds=pbr("suds", (0.95, 0.95, 0.97), 0.3, **{"Subsurface Weight": 0.4}),
    sign=pbr("signboard", (0.08, 0.14, 0.1), 0.5),
)

# ------------------------------------------------------------------ light: daylight through the glass roof
w = world((0.75, 0.78, 0.85), 0.8, sky=((0.95, 0.88, 0.78), (0.45, 0.6, 0.9)))
sun = light("SUN", (0, 0, 20), 5.0, (1.0, 0.9, 0.75), 1.0)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.4, -0.35, -0.85)).to_track_quat("-Z", "Y")
light("AREA", (0, 3, 11), 2500, (1.0, 0.95, 0.88), 14, rot=(0, 0, 0))
light("AREA", (0, -3, 3.5), 280, (1.0, 0.85, 0.7), 5, rot=(R(-70), 0, 0))     # soft warm fill on the faces

# ------------------------------------------------------------------ the hall: floor, iron arches, glass roof, galleries
box("floor", (0, 12, -0.02), (40, 60, 0.04), M["floor"])
HW, HH = 9.0, 13.0
def arch(y):
    n = 24
    for k in range(n):
        a0, a1 = math.pi * k / n, math.pi * (k + 1) / n
        p0 = Vector((-HW * math.cos(a0), y, 7 + (HH - 7) * math.sin(a0))); p1 = Vector((-HW * math.cos(a1), y, 7 + (HH - 7) * math.sin(a1)))
        c = (p0 + p1) / 2; d = p1 - p0
        box("arch", c, (d.length + 0.05, 0.25, 0.45), M["iron"], rot=(0, -math.atan2(d.z, d.x), 0))
        if k % 2 == 0:
            q = c - Vector((0, 0, 0.6)); box("archweb", q, (0.06, 0.12, 0.9), M["iron"], rot=(0, -math.atan2(d.z, d.x) + R(30), 0))
    for x in (-HW, HW):
        box("column", (x, y, 3.5), (0.35, 0.35, 7.0), M["iron"]); box("capital", (x, y, 7.05), (0.6, 0.5, 0.2), M["gold"])
        box("base", (x, y, 0.15), (0.6, 0.6, 0.3), M["darkiron"])
for y in range(-6, 46, 4): arch(float(y))
for k in range(24):            # glass roof panels between the arches
    a0, a1 = math.pi * k / 24, math.pi * (k + 1) / 24
    p0 = Vector((-HW * math.cos(a0), 0, 7 + (HH - 7) * math.sin(a0))); p1 = Vector((-HW * math.cos(a1), 0, 7 + (HH - 7) * math.sin(a1)))
    c = (p0 + p1) / 2; d = p1 - p0
    box("roofglass", (c.x, 20, c.z + 0.18), (d.length, 52, 0.02), M["glass"], rot=(0, -math.atan2(d.z, d.x), 0)).visible_shadow = False
    box("purlin", (c.x, 20, c.z + 0.12), (0.06, 52, 0.08), M["darkiron"], rot=(0, -math.atan2(d.z, d.x), 0))
for x in (-HW, HW):            # side galleries with railings and more visitors' shapes
    box("gallery", (x * 0.85, 20, 4.0), (2.6, 52, 0.2), M["plaster"])
    for y in range(-6, 46): box("baluster", (x * 0.85 - math.copysign(1.25, x) * -1 * 0, y, 4.45), (0.04, 0.04, 0.7), M["darkiron"])
    box("handrail", (x * 0.85 - math.copysign(1.3, x), 20, 4.8), (0.08, 52, 0.08), M["brass"])
box("endwall", (0, 46, 7), (20, 0.4, 14), M["plaster"])
for k in range(7):             # tall arched windows in the end wall, glowing
    x = -7.5 + k * 2.5; box("endwin", (x, 45.78, 5.5), (1.4, 0.02, 6.5), emit(f"endwin{k}", (1.0, 0.93, 0.8), 3.2))
# the great banner across the nave
box("bannercloth", (0, 18, 8.4), (11, 0.08, 1.7), M["banner"])
for x in (-5.4, 5.4): box("bannerrope", (x * 1.18, 18, 9.8), (0.03, 0.03, 3.0), M["rope"], rot=(0, R(-25 if x < 0 else 25), 0))
text3d("WORLD'S COLUMBIAN EXPOSITION", (0, 17.94, 8.65), 0.62, M["gold"])
text3d("CHICAGO  ·  1893", (0, 17.94, 7.85), 0.5, M["gold"])
# bunting along the galleries: red, white and blue swags
import bmesh
for k, mm in enumerate((M["red"], M["white"], M["blue"])):
    me = bpy.data.meshes.new("swag%d" % k); bm = bmesh.new()
    for x in (-HW * 0.85 + 1.3, HW * 0.85 - 1.3):
        for y in range(-5, 44, 2):
            vs = []
            for i in range(13):
                u = i / 12; z = 3.75 - k * 0.12 - 0.32 * math.sin(math.pi * u)
                vs.append((bm.verts.new((x, y + 0.05 + 1.9 * u, z + 0.06)), bm.verts.new((x, y + 0.05 + 1.9 * u, z - 0.06))))
            for i in range(12): bm.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("swag%d" % k, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(mm); o.modifiers.new("t", "SOLIDIFY").thickness = 0.015
# flags hanging from the arches
for y in range(-2, 40, 4):
    for x in (-5.5, -2.5, 2.5, 5.5):
        f = box("flag", (x, y + 0.5, 9.0 - abs(x) * 0.25), (0.02, 1.0, 1.4), random.choice([M["red"], M["blue"], M["white"]]))
        f.modifiers.new("w", "WAVE").height = 0.06
# arc lamps (the fair was famous for electric light)
for y in range(2, 42, 8):
    for x in (-4.5, 4.5):
        cyl("lamppole", (x, y, 3.0), 0.06, 6.0, M["darkiron"]); box("lamparm", (x, y, 5.9), (0.9, 0.06, 0.06), M["darkiron"])
        sphere("arcglobe", (x + math.copysign(0.4, -x), y, 5.6), 0.22, M["arc"], sub=3).visible_shadow = False
        light("POINT", (x + math.copysign(0.4, -x), y, 5.5), 300, (1.0, 0.95, 0.88), 0.2)
godray((-3, 6, 9), (R(25), R(-25), 0), 12, 1.6, (1, 0.93, 0.8), 0.35)
godray((3.5, 14, 10), (R(20), R(-25), 0), 13, 1.9, (1, 0.93, 0.8), 0.3)
motes((0, 4, 3), (8, 6, 3), n=120, col=(1, 0.92, 0.75), es=4, r=0.007)

# ------------------------------------------------------------------ other exhibits down the hall (detail in the background)
def flywheel(loc, r, spin):
    g = bpy.data.objects.new("flywheel", None); bpy.context.scene.collection.objects.link(g); g.location = loc
    parts = []
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, 0), major_radius=r, minor_radius=r * 0.06, rotation=(0, R(90), 0), major_segments=64)
    parts.append(bpy.context.active_object); parts[-1].data.materials.append(M["darkiron"])
    for k in range(8):
        a = k / 8 * 6.283; parts.append(box("fspoke", (0, math.cos(a) * r / 2, math.sin(a) * r / 2), (0.08, r, 0.1), M["darkiron"], rot=(a + R(90), 0, 0)))
    parts.append(cyl("fhub", (0, 0, 0), r * 0.12, 0.3, M["brass"], rot=(0, R(90), 0)))
    for p in parts: p.parent = g
    g.rotation_mode = "XYZ"; g.rotation_euler.x = 0; g.keyframe_insert("rotation_euler", frame=F(T0)); g.rotation_euler.x = spin * (T1 - T0); g.keyframe_insert("rotation_euler", frame=F(T1))
    for fc in g.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    box("fbed", (loc[0], loc[1], 0.4), (1.2, r * 1.6, 0.8), M["iron"]); box("fframe", (loc[0] - 0.4, loc[1], loc[2] * 0.5 + 0.4), (0.2, 0.3, loc[2]), M["iron"])
flywheel((-4.8, 14, 3.2), 2.8, 1.2)
cyl("engine_cyl", (-4.0, 11.0, 1.2), 0.6, 2.4, M["iron"], rot=(R(90), 0, 0)); cyl("engine_stack", (-3.4, 10.0, 3.5), 0.25, 5.0, M["darkiron"])
for k in range(6):             # display booths with dark signboards
    x = random.choice((-6.0, 6.0)) if k % 2 else (6.0 if k % 4 else -6.0); y = 6 + k * 5.5
    box("booth", (x, y, 1.0), (2.6, 1.6, 2.0), M["darkwood"], bevel=0.02); box("boothsign", (x, y - 0.82, 2.4), (2.4, 0.06, 0.5), M["sign"])
    text3d(random.choice(["TYPEWRITERS", "SEWING MACHINES", "ELECTRIC LIGHT", "PHONOGRAPH", "TELEPHONE", "STEAM PUMPS"]), (x, y - 0.86, 2.33), 0.2, M["gold"])
    for j in range(3): cyl("exhibit", (x - 0.8 + j * 0.8, y - 0.9, 0.5), 0.25, 1.0, random.choice([M["brass"], M["iron"], M["copper"]]))
for x, y in ((-2.6, 0.2), (2.9, -0.1), (-3.8, 6.5), (3.8, 7.5), (-5.0, 3.5), (5.2, 4.5)):   # potted palms
    cyl("palmpot", (x, y, 0.35), 0.35, 0.7, M["pot"])
    for k in range(9):
        a = k / 9 * 6.283; fr = box("frond", (x + math.cos(a) * 0.55, y + math.sin(a) * 0.55, 1.35), (1.1, 0.22, 0.02), M["leaf"], rot=(0, R(-30), a))
        fr.modifiers.new("b", "SIMPLE_DEFORM").angle = R(50)
# crowd silhouettes far down the hall (cheap, out of focus)
for k in range(60):
    x = random.uniform(-7, 7); y = random.uniform(8, 38)
    if abs(x) < 1.6 and y < 12: continue
    h = random.uniform(1.55, 1.8); col = random.choice([(0.08, 0.08, 0.1), (0.15, 0.1, 0.08), (0.3, 0.12, 0.12), (0.12, 0.14, 0.22)])
    m = pbr(f"far{k}", col, 0.8)
    cyl("farbody", (x, y, h * 0.4), 0.2, h * 0.8, m, v=10); sphere("farhead", (x, y, h * 0.88), 0.13, pbr(f"farhead{k}", (0.92, 0.92, 0.9), 0.6), sub=1)
    if random.random() < 0.6: cyl("farhat", (x, y, h + 0.02), 0.15, 0.08 if random.random() < 0.5 else 0.2, M["black"], v=12)

# ------------------------------------------------------------------ the stage and Josephine's big commercial machine
MX, MY, MZ = MACHINE_B
box("stage", (MX, MY + 0.3, 0.15), (2.2, 1.6, 0.3), M["darkwood"], bevel=0.02)
box("stagecloth", (MX, MY - 0.49, 0.15), (2.22, 0.02, 0.3), M["velvet"])
for x in (-1.1, 1.1): cyl("ropepost", (MX + x * 1.25, MY - 0.95, 0.45), 0.04, 0.9, M["brass"]); sphere("postball", (MX + x * 1.25, MY - 0.95, 0.92), 0.06, M["brass"], sub=2)
bpy.ops.curve.primitive_bezier_curve_add(); rp = bpy.context.active_object
P = rp.data.splines[0].bezier_points; P[0].co = (MX - 1.38, MY - 0.95, 0.85); P[1].co = (MX + 1.38, MY - 0.95, 0.85)
P[0].handle_right = (MX - 0.6, MY - 0.95, 0.5); P[1].handle_left = (MX + 0.6, MY - 0.95, 0.5); P[0].handle_left = P[0].co; P[1].handle_right = P[1].co
rp.data.bevel_depth = 0.018; rp.data.materials.append(M["velvet"])
# cabinet: wooden case with copper bands, glass front so the racks show, steam dome and stack
box("mcase", (MX, MY + 0.1, MZ + 0.55), (1.3, 0.9, 1.1), M["wood"], bevel=0.02)
for z in (MZ + 0.08, MZ + 0.55, MZ + 1.02): box("mband", (MX, MY + 0.1, z), (1.33, 0.93, 0.05), M["copper"])
box("mwindow", (MX, MY - 0.36, MZ + 0.62), (0.9, 0.02, 0.55), pbr("mglass", (0.8, 0.9, 0.95), 0.05, **{"Transmission Weight": 0.9}))
box("mdomebase", (MX, MY + 0.1, MZ + 1.15), (1.1, 0.75, 0.1), M["copper"])
dome = sphere("mdome", (MX, MY + 0.1, MZ + 1.2), 0.45, M["copper"], sub=3); dome.scale = (1.3, 0.9, 0.55)
cyl("mstack", (MX + 0.35, MY + 0.35, MZ + 1.75), 0.07, 0.8, M["copper"]); sphere("mstackcap", (MX + 0.35, MY + 0.35, MZ + 2.16), 0.1, M["brass"], sub=2)
cyl("mgauge", (MX - 0.35, MY - 0.37, MZ + 1.0), 0.07, 0.03, M["brass"], rot=(R(90), 0, 0))
# racks of plates spinning inside (seen through the glass)
rk = bpy.data.objects.new("mrack", None); bpy.context.scene.collection.objects.link(rk); rk.location = (MX, MY + 0.1, MZ + 0.6)
parts = []
for k in range(14):
    a = k / 14 * 6.283; parts.append(plate((math.cos(a) * 0.3, math.sin(a) * 0.3, 0), 0.12, (R(90), 0, a + R(90)), name="mplate"))
bpy.ops.mesh.primitive_torus_add(location=(0, 0, -0.12), major_radius=0.32, minor_radius=0.006); parts.append(bpy.context.active_object); parts[-1].data.materials.append(M["wire"])
for p in parts: p.parent = rk
rk.keyframe_insert("rotation_euler", frame=F(T0)); rk.rotation_euler.z = 6.283 * 0.8 * (T1 - T0); rk.keyframe_insert("rotation_euler", frame=F(T1))
for fc in rk.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
# drive belt up to a line shaft overhead (the fair machines were powered)
cyl("lineshaft", (0, MY + 0.6, 4.2), 0.06, 12, M["darkiron"], rot=(0, R(90), 0))
for x in (-4, 0, 4): box("hanger", (x, MY + 0.6, 4.6), (0.08, 0.08, 0.8), M["darkiron"])
cyl("pulley", (MX + 0.72, MY + 0.6, 4.2), 0.25, 0.12, M["iron"], rot=(0, R(90), 0)); cyl("mpulley", (MX + 0.72, MY + 0.3, MZ + 0.6), 0.18, 0.1, M["iron"], rot=(0, R(90), 0))
for dy in (-0.15, 0.15):
    b = box("belt", (MX + 0.72, MY + 0.45 + dy * 0.5, (4.2 + MZ + 0.6) / 2), (0.08, 0.01, 4.2 - MZ - 0.6), pbr("leather", (0.25, 0.12, 0.06), 0.6))
# drying racks of gleaming clean plates on a side table
box("sidetable", (MX - 1.7, MY + 0.5, 0.8), (0.9, 0.55, 0.05), M["darkwood"])
for x in (MX - 2.1, MX - 1.3): box("stleg", (x, MY + 0.5, 0.4), (0.05, 0.05, 0.8), M["darkwood"])
for k in range(8): plate((MX - 2.05 + k * 0.1, MY + 0.55, 0.95), 0.11, (R(80), 0, 0))
for k in range(4): cyl("cupB", (MX - 1.95 + k * 0.17, MY + 0.32, 0.86), 0.04, 0.07, china(0.04))
# the company sign over the machine
box("msignboard", (MX, MY + 0.85, 2.75), (2.2, 0.06, 0.55), M["sign"]); box("msigntrim", (MX, MY + 0.88, 2.75), (2.3, 0.04, 0.65), M["gold"])
text3d("GARIS-COCHRAN", (MX, MY + 0.81, 2.8), 0.22, M["gold"]); text3d("DISH WASHING MACHINE", (MX, MY + 0.81, 2.56), 0.12, M["gold"])
# steam: the veil that hides the cut from the shed, then the machine's own puffs
steam_m = [smoke_mat(f"steam{k}", (0.96, 0.96, 0.97), 0.6, (1, 0.95, 0.9), 0.3) for k in range(4)]
for k in range(22):
    smoke((MX + random.uniform(-0.9, 0.9), MY - 0.6 + random.uniform(-1.2, 0.6), 1.4 + random.uniform(-0.4, 0.8)), random.uniform(0.6, 1.0),
          drift=(random.uniform(-0.15, 0.15), random.uniform(-0.1, 0.2), 0.55), grow=0.35, mats=steam_m[k % 4], life=1.3 + (k % 5) * 0.12)   # clears so the hall shows
for k in range(14):
    smoke((MX + 0.35, MY + 0.35, MZ + 2.25), 0.18, drift=(random.uniform(-0.05, 0.05), 0.02, 0.45), grow=0.6, t_on=42.5 + k * 1.1, mats=steam_m[k % 4], life=3.5)
# PATENT 1886 in gold, floating in the steam where the camera comes out
pt = text3d("PATENT", (MX, MY - 1.05, 1.95), 0.32, M["gold"]); pt2 = text3d("1886", (MX, MY - 1.05, 1.58), 0.34, M["gold"])
for o in (pt, pt2):
    key_vis(o, None, 44.0)
glow = light("POINT", (MX, MY - 1.4, 1.8), 0, (1.0, 0.8, 0.45), 0.3)
key_light(glow, ((41.8, 40), (43.0, 60), (43.9, 0)))
# the blue prize ribbon the judge pins on the machine
rib = bpy.data.objects.new("ribbon", None); bpy.context.scene.collection.objects.link(rib)
rp_ = [cyl("rosette", (0, 0, 0), 0.075, 0.015, M["ribbon"], rot=(R(90), 0, 0)), cyl("rosettec", (0, -0.01, 0), 0.04, 0.012, M["gold"], rot=(R(90), 0, 0)),
       box("tail1", (-0.03, 0, -0.12), (0.035, 0.008, 0.17), M["ribbon"], rot=(0, R(10), 0)), box("tail2", (0.03, 0, -0.12), (0.035, 0.008, 0.17), M["ribbon"], rot=(0, R(-10), 0))]
for p in rp_: p.parent = rib
for tt, loc in ((46.9, (0.72, 1.12, 1.15)), (47.35, (0.45, MY - 0.37, MZ + 0.95)), (47.55, (0.38, MY - 0.375, MZ + 0.92))):
    rib.location = loc; rib.keyframe_insert("location", frame=F(tt))
key_vis(rib, 46.9, None)
# medal glint on the pin
sparks((0.38, MY - 0.4, MZ + 0.92), 47.55, n=10, spread=0.6, up=0.4, life=0.35, col=(1, 0.9, 0.5), es=25)

# ------------------------------------------------------------------ more life in the hall: electric bulb strings, pennants, pigeons, confetti
for x in (-HW * 0.85 + 1.3, HW * 0.85 - 1.3):
    for y in range(-6, 42, 4): bulbs((x, y, 4.95), (x, y + 4, 4.95), n=8, sag=0.3, r=0.03, es=7, wire=M["darkiron"])
for y in (6.0, 14.0, 26.0, 34.0): bulbs((-6.3, y, 6.6), (6.3, y, 6.6), n=26, sag=0.9, r=0.035, es=8, wire=M["darkiron"], lights_every=9)
for y in (10.0, 22.0, 30.0): pennants((-6.3, y, 7.6), (6.3, y, 7.6), n=22, sag=0.8, size=0.32, mats=(M["red"], M["white"], M["blue"]), seed=int(y))
birds((0.0, 20.0, 10.5), n=6, radius=4.5, spread=1.0, speed=2.6, span=0.38, col=(0.42, 0.42, 0.45), seed=7)     # pigeons under the glass roof
confetti((0.6, 1.6, 4.0), (2.0, 0.8, 0.6), 47.7, T1, n=90, fall=0.5)

# ------------------------------------------------------------------ characters
c_jo = card("jo_B", path=JO_B, scale=0.95, t0=T0, t1=T1)
c_judge = card("judge_B", path=JUDGE_B, scale=1.0, t0=T0, t1=T1)
c_chef = card("chef_B", path=CHEF_B, scale=1.0, t0=47.9, t1=T1)
for i, (x, y, var, fc) in enumerate(CROWD_B):
    card(f"crowd{i:02d}_B", loc=(x, y, 0), scale=0.95 if "lady" in var else 1.0, t0=T0, t1=T1)

# ------------------------------------------------------------------ camera: out of the steam, up past the gold text, over the hall, down to her
cam, E = camera()
K = [
    (41.8, (0.0, -0.05, 1.8), (0.0, 1.4, 1.8), (0.0, 1.05, 1.78), 32, 2.8, 0),
    (43.0, (0.0, -0.9, 1.85), (0.0, 1.0, 1.78), (0.0, 1.05, 1.78), 34, 4.0, 0),
    (44.5, (0.6, -1.0, 4.3), (-0.2, 10.0, 4.6), (0.0, 18.0, 7.0), 26, 8.0, -3),
    (45.9, (-1.4, -2.3, 2.7), (-0.35, 2.0, 1.05), (-0.5, 1.6, 1.2), 28, 4.0, 2),
    (46.9, (0.05, -1.05, 1.45), (0.5, 1.6, 1.2), (0.6, 1.2, 1.2), 28, 2.8, 0),
    (47.6, (-0.25, 0.8, 1.1), (0.38, 1.73, 0.95), (0.38, 1.73, 0.95), 42, 2.4, 0),
    (48.4, (0.15, -0.25, 1.45), (0.75, 1.5, 1.25), (0.75, 1.3, 1.25), 32, 2.6, 0),
    (49.05, (0.5, -0.3, 1.55), (1.05, 1.5, 1.5), (1.05, 1.4, 1.5), 30, 2.6, 4),
    (50.9, (0.35, -0.3, 1.5), (0.9, 1.45, 1.4), (1.05, 1.4, 1.5), 32, 2.6, 0),
    (51.6, (-0.55, -0.15, 1.45), (-0.8, 1.35, 1.35), (-0.8, 1.3, 1.4), 32, 2.4, 0),
    (55.6, (-0.72, -0.05, 1.5), (-0.8, 1.35, 1.47), (-0.8, 1.3, 1.5), 32, 2.0, 0),
    (56.4, (-0.76, 0.08, 1.52), (-0.8, 1.35, 1.48), (-0.8, 1.3, 1.52), 34, 2.0, 0),
    (58.08, (-0.77, 0.14, 1.52), (-0.8, 1.35, 1.48), (-0.8, 1.3, 1.52), 34, 2.0, 0),
]
cam_keys(cam, E, K)
# the same steam veil as at the end of scene A, clearing as we come out
veil(cam, ((41.8, 1.0), (42.05, 1.0), (42.75, 0.0)))
finalize(cam, E, "B", samples=8, res=(432, 768), exposure=0.0)
