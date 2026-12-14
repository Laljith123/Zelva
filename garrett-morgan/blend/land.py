"""Daylight worlds: F city hall medals, G fair, H tent inside, I street 1920s -> today."""
import sys, math, random, bpy
sys.path.insert(0, "/home/user/gm3/blend")
from lib3 import *
from mathutils import Vector
SEG = sys.argv[sys.argv.index("--") + 1]
RANGES = {"F": (29.6, 33.9), "G": (33.9, 41.3), "H": (41.3, 46.2), "I": (46.2, 58.5)}
T0, T1 = RANGES[SEG]
reset(T0, T1 - 1 / 30); random.seed(11)
cam, E = camera()


def walkdist(t, a, b, r, v):
    """distance walked by time t when speed ramps 0->v over r s after a and back to 0 over r s before b (matches wramp in clips3.mjs)"""
    if t <= a: return 0.0
    n = 200; t1 = min(t, b); h = (t1 - a) / n; s = 0.0
    for i in range(n):
        u = a + (i + 0.5) * h; s += max(0.0, min(1.0, (u - a) / r, (b - u) / r)) * v * h
    return s

def sky(elev, azim, strength=1.0, air=1.0, dust=1.0):
    w = bpy.data.worlds.new("sky"); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links
    sk = n.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"; sk.sun_elevation = math.radians(elev); sk.sun_rotation = math.radians(azim)
    sk.air_density = air; sk.dust_density = dust; sk.sun_disc = True
    l.new(sk.outputs[0], n["Background"].inputs[0]); n["Background"].inputs[1].default_value = strength
    sun = light("SUN", (0, 0, 20), 4.0, (1, 0.93, 0.82), 1.5); sun.rotation_euler = (math.radians(90 - elev), 0, math.radians(azim + 90))
    return sk, sun

def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
stone = tex_mat("stone", "voronoi", (0.62, 0.58, 0.52), (0.48, 0.45, 0.4), scale=2, rough=0.7, bump=0.15, grime=0.35)
paving = tex_mat("paving", "brick", (0.5, 0.48, 0.45), (0.42, 0.4, 0.38), scale=1.2, rough=0.75, bump=0.25, grime=0.4)
grass = tex_mat("grass", "noise", (0.12, 0.24, 0.06), (0.2, 0.33, 0.08), scale=6, rough=0.9, bump=0.3, grime=0.4)
dirt = tex_mat("dirt", "noise", (0.3, 0.22, 0.14), (0.22, 0.16, 0.1), scale=4, rough=0.95, bump=0.3)
timber = tex_mat("timber", "wave", (0.36, 0.24, 0.14), (0.24, 0.15, 0.09), scale=3, rough=0.7, bump=0.2)
brickw = tex_mat("brickw", "brick", (0.45, 0.2, 0.13), (0.36, 0.16, 0.1), scale=3, rough=0.8, bump=0.3, grime=0.45)
steel = tex_mat("steel", "noise", (0.15, 0.15, 0.15), (0.3, 0.3, 0.3), scale=8, rough=0.4, metal=0.9)
def stripes(name, c1, c2, scale=6):
    m, n, l = new_mat(name); b = n["Principled BSDF"]; tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sep.inputs[0])
    at = n.new("ShaderNodeMath"); at.operation = "ARCTAN2"; l.new(sep.outputs[1], at.inputs[0]); l.new(sep.outputs[0], at.inputs[1])
    mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = scale; l.new(at.outputs[0], mu.inputs[0])
    sn = n.new("ShaderNodeMath"); sn.operation = "SINE"; l.new(mu.outputs[0], sn.inputs[0])
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation = "CONSTANT"; cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].position = 0.5; cr.color_ramp.elements[1].color = (*c2, 1)
    l.new(sn.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8
    b.inputs["Subsurface Weight"].default_value = 0.0; return m

def bunting(p0, p1, n=14, drop=0.5):
    cols = [(0.75, 0.08, 0.06), (0.92, 0.9, 0.85), (0.1, 0.2, 0.55)]; mats = [pbr(f"bunt{i}", c, 0.7) for i, c in enumerate(cols)]
    p0, p1 = Vector(p0), Vector(p1)
    for i in range(n):
        u = (i + 0.5) / n; p = p0.lerp(p1, u) - Vector((0, 0, drop * 4 * u * (1 - u)))
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.18, depth=0.02, location=p - Vector((0, 0, 0.15)), rotation=(math.radians(90), 0, math.atan2(*(p1 - p0).xy[::-1]) if False else math.atan2((p1 - p0).y, (p1 - p0).x)))
        o = bpy.context.active_object; o.scale = (1, 1.6, 1); o.data.materials.append(mats[i % 3])

def string_lights(p0, p1, n=20, drop=0.6, col=(1, 0.8, 0.45), es=25):
    m = emit("bulbs", col, es); p0, p1 = Vector(p0), Vector(p1)
    for i in range(n):
        u = (i + 0.5) / n; sphere("sl", p0.lerp(p1, u) - Vector((0, 0, drop * 4 * u * (1 - u))), 0.035, m, 1)

# ======================================================================== F
if SEG == "F":
    sky(28, 200, 0.8)
    box("plaza", (0, 0, -0.05), (120, 120, 0.1), paving)
    for k in range(6): box("step", (0, 3.0 + k * 0.35, 0.1 + k * 0.17), (16, 3.0 - k * 0.35 + 0.4, 0.2 + k * 0.34), stone)
    box("facade", (0, 13, 9), (34, 4, 18), stone); box("cornice", (0, 10.8, 15.5), (32, 0.8, 1.0), stone)
    for i in range(10): cyl("col", (-11.25 + i * 2.5, 9.0, 7.6), 0.45, 13.5, stone, v=20); cyl("base", (-11.25 + i * 2.5, 9.0, 1.15), 0.62, 0.4, stone, v=20)
    box("doors", (0, 10.95, 3.5), (3.2, 0.1, 5.0), pbr("door", (0.18, 0.1, 0.06), 0.4))
    winm = pbr("win", (0.05, 0.06, 0.08), 0.08, metal=0.0)
    for r in range(2):
        for i in range(8): box("win", (-12 + i * 3.4, 10.98, 4 + r * 5), (1.2, 0.05, 2.4), winm)
    box("podium", (-0.5, 4.2, 1.6), (0.8, 0.5, 1.1), timber)
    bunting((-8, 8.6, 7.5), (8, 8.6, 7.5), 26, 0.8); bunting((-12, 8.6, 9.5), (12, 8.6, 9.5), 30, 0.6)
    for x in (-9, 9): cyl("flagpole", (x, 6, 4), 0.05, 8, steel); box("flag", (x + 0.8, 6, 7.4), (1.5, 0.02, 0.9), pbr("flagc", (0.7, 0.1, 0.08), 0.8))
    for i in range(10):  # trees
        x = random.choice((-1, 1)) * random.uniform(12, 30); y = random.uniform(-10, 6)
        cyl("trunk", (x, y, 2), 0.25, 4, timber); sphere("crown", (x, y, 5), random.uniform(2, 3), pbr("leaf", (0.12, 0.25, 0.07), 0.8), 2)
    Z = 2.07
    for tr, x in (("hero1", -3.4), ("hero2", -1.9), ("hero3", -0.4)): card(tr, (x, 4.3, Z))
    card("morgan_f", (1.9, 4.5, Z)); card("photog", (0.3, -2.4, 0))
    confetti((-1.9, 4.2, 5.0), (2.5, 1.0, 1.5), 30.0, 33.6, n=110, fall=1.3)
    for t in (30.05, 30.45, 30.85, 31.6): flash((0.6, -2.0, 2.1), t, 2500, (0.95, 0.97, 1.0), 0.12, 0.1)
    wf = flash((0, -4, 3), 29.6, 0, (1, 1, 1), 0.1); key_light(wf, ((29.6, 60000), (29.95, 0)))
    K = [
        (29.60, (-6.5, -3.2, 2.4), (-3.4, 4.3, 2.6), (-3.4, 4.3, 3.0), 28, 4.0, -6),
        (30.70, (-3.6, -2.3, 2.6), (-2.2, 4.3, 3.0), (-1.9, 4.3, 3.0), 32, 2.8, 0),
        (31.70, (-0.6, -1.9, 2.7), (0.6, 4.3, 3.0), (0.6, 4.3, 3.0), 34, 2.8, 0),
        (32.25, (1.1, 0.9, 3.25), (1.9, 4.5, 3.6), (1.9, 4.5, 3.7), 50, 2.0, 0),
        (33.30, (1.7, 2.3, 3.6), (1.9, 4.5, 3.75), (1.9, 4.5, 3.75), 75, 1.6, 0),
        (33.60, (1.75, 2.4, 3.6), (1.95, 4.5, 3.75), (1.9, 4.5, 3.75), 75, 1.6, 0),
        (33.90, (1.9, 2.3, 3.7), (9.0, 6.5, 5.0), (9, 6, 5), 50, 6, 25),
    ]
    cam_keys(cam, E, K); finalize(cam, E, "F", exposure=-1.2)

# ======================================================================== G
if SEG == "G":
    sky(22, 230, 0.8)
    box("ground", (0, 0, -0.05), (200, 200, 0.1), grass); box("path", (0, 0, -0.03), (4, 60, 0.08), dirt)
    tm = stripes("tent", (0.75, 0.08, 0.06), (0.92, 0.88, 0.8), 8)
    TX, TY = -6.6, 6.6
    cyl("tentwall", (TX, TY, 1.4), 3.3, 2.8, tm, v=40); bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=3.6, depth=2.6, location=(TX, TY, 4.1)); o = bpy.context.active_object; o.data.materials.append(tm)
    cyl("tentpole", (TX, TY, 5.9), 0.05, 1.4, steel); box("pennant", (TX + 0.4, TY, 6.4), (0.7, 0.02, 0.4), pbr("pen", (0.9, 0.75, 0.1), 0.6))
    box("flapdark", (TX + 3.25, TY - 0.2, 1.1), (0.1, 1.2, 2.2), pbr("dark", (0.02, 0.02, 0.02), 0.9))
    for i in range(10):
        smoke((TX + 3.4 + random.uniform(0, 1.0), TY - 0.2 + random.uniform(-0.7, 0.7), random.uniform(0.4, 2.4)), random.uniform(0.9, 1.6), (0.82, 0.8, 0.78), 0.55, drift=(0.25, -0.05, 0.15), grow=0.05)
    box("stage", (0, 4.6, 0.4), (4.4, 2.6, 0.8), timber, bevel=0.03)
    for x in (-2.1, 2.1): cyl("spole", (x, 5.8, 2.2), 0.06, 4.4, timber)
    banner = box("banner", (0, 5.85, 3.9), (4.0, 0.05, 0.9), pbr("ban", (0.85, 0.75, 0.45), 0.8))
    text3d("SAFETY HOOD", (0, 5.8, 3.7), 0.55, pbr("bantxt", (0.6, 0.06, 0.05), 0.6), extrude=0.02)
    string_lights((-9, 3, 3.6), (9, 3, 3.6), 36, 0.6); string_lights((-2.1, 5.8, 4.4), (TX, TY, 4.8), 18, 0.4)
    bunting((-2.1, 5.7, 4.35), (2.1, 5.7, 4.35), 14, 0.35)
    # ferris wheel in the distance, turning
    fw = bpy.data.objects.new("fw", None); bpy.context.scene.collection.objects.link(fw); fw.location = (10, 28, 11)
    rim = bpy.ops.mesh.primitive_torus_add(major_radius=9, minor_radius=0.12, location=(10, 28, 11), rotation=(0, math.radians(90), 0)); r = bpy.context.active_object; r.data.materials.append(steel); r.parent = fw; r.location = (0, 0, 0)
    lm = emit("fwl", (1, 0.75, 0.4), 15)
    for k in range(12):
        a = k / 12 * math.tau; s = box("spoke", (0, 0, 0), (0.08, 0.08, 9), steel); s.parent = fw; s.location = (0, 4.5 * math.cos(a), 4.5 * math.sin(a)); s.rotation_euler = (a - math.pi / 2 + math.pi / 2 + math.pi / 2, 0, 0)
        c = box("gondola", (0, 0, 0), (0.9, 0.9, 0.9), pbr("gon", (0.7, 0.15, 0.1) if k % 2 else (0.9, 0.8, 0.2), 0.6)); c.parent = fw; c.location = (0, 9 * math.cos(a), 9 * math.sin(a))
        b = sphere("fwb", (0, 0, 0), 0.15, lm, 1); b.parent = fw; b.location = (0, 9.3 * math.cos(a), 9.3 * math.sin(a))
    fw.rotation_euler = (0, 0, math.radians(90)); 
    for t in (T0, T1): fw.rotation_euler[0] = (t - T0) * 0.12; fw.keyframe_insert("rotation_euler", frame=F(t))
    for i in range(14):
        x = random.choice((-1, 1)) * random.uniform(10, 35); y = random.uniform(8, 40)
        cyl("trunk", (x, y, 2), 0.25, 4, timber); sphere("crown", (x, y, 5), random.uniform(2, 3.2), pbr("leaf", (0.12, 0.25, 0.07), 0.8), 2)
    for i in range(6): box("booth", (random.uniform(4, 14), random.uniform(6, 16), 1.2), (2.4, 2.0, 2.4), stripes(f"bs{i}", (0.15, 0.3, 0.7), (0.9, 0.9, 0.85), 10))
    card("actor", (0, 4.5, 0.8))
    for tr, (x, y) in zip(("c1", "c2", "c3", "c4"), ((2.9, 3.2), (3.8, 2.4), (-1.8, 2.0), (2.4, 1.4))): card(tr, (x, y, 0))
    card("morgan_g", path=lambda t: Vector((-2.4 - max(0, t - 40.4) * 0.6, 6.0, 0)))
    confetti((0, 4.2, 4.6), (2.0, 1.0, 1.0), 39.1, 41.3, n=90, fall=1.4)
    K = [
        (33.90, (9.0, -4.0, 7.0), (2.0, 6.0, 3.0), (0, 4.5, 2), 24, 6, -25),
        (35.00, (3.4, -3.6, 3.4), (0.0, 4.5, 2.2), (0, 4.5, 2.2), 26, 4, 0),
        (37.20, (1.3, -1.6, 2.1), (0.0, 4.5, 2.4), (0, 4.5, 2.4), 30, 3.2, 0),
        (38.90, (0.6, 0.6, 2.0), (0.0, 4.5, 2.6), (0, 4.5, 2.6), 36, 2.8, 0),
        (39.25, (0.25, 1.7, 2.2), (0.0, 4.5, 2.75), (0, 4.5, 2.75), 46, 2.4, -3),
        (39.75, (-1.4, 3.1, 1.75), (-1.95, 6.0, 1.85), (-2.4, 6.0, 1.85), 50, 2.0, 2),
        (40.40, (-1.5, 3.4, 1.65), (-2.05, 6.0, 1.75), (-2.45, 6.0, 1.75), 46, 2.2, 0),
        (41.30, (-2.3, 4.6, 1.45), (-3.6, 6.2, 1.35), (-3.0, 6.0, 1.4), 30, 3.0, -8),
    ]
    cam_keys(cam, E, K); finalize(cam, E, "G", exposure=-0.9)

# ======================================================================== H
if SEG == "H":
    world((0.01, 0.008, 0.006), 1.0)
    tm = stripes("tent", (0.55, 0.06, 0.04), (0.8, 0.75, 0.66), 8)
    tw = cyl("tentwall", (0, 2.5, 1.4), 3.4, 2.8, tm, v=40, caps=False)
    import bmesh; bm = bmesh.new(); bm.from_mesh(tw.data)   # doorway: drop the wall panels facing the camera's exit
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().y < -3.0 and abs(f.calc_center_median().x) < 0.75], context="FACES"); bm.to_mesh(tw.data); bm.free()
    for sx in (-1, 1): box("flap", (sx * 0.78, -0.95, 0.95), (0.3, 0.05, 1.9), tm, rot=(0, 0, math.radians(sx * 25)))
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=3.7, depth=2.6, location=(0, 2.5, 4.1), end_fill_type="NOTHING")
    bpy.context.active_object.data.materials.append(tm)
    box("floor", (0, 2.5, -0.02), (8, 8, 0.04), dirt); cyl("pole", (-1.0, 3.9, 2.7), 0.06, 5.4, timber)
    box("stool", (0, 3.0, 0.22), (0.45, 0.45, 0.44), timber); box("crate", (0.75, 1.3, 0.35), (0.6, 0.6, 0.7), timber)
    # pocket watch time-lapse (twenty minutes)
    gold = pbr("gold", (0.9, 0.65, 0.25), 0.25, metal=1.0); face = pbr("face", (0.92, 0.9, 0.84), 0.5); ink = pbr("ink", (0.03, 0.03, 0.03), 0.5)
    W0 = Vector((0.72, 1.25, 0.72))
    wc = bpy.data.objects.new("watch", None); bpy.context.scene.collection.objects.link(wc); wc.location = W0; wc.rotation_euler = (math.radians(70), 0, math.radians(8))
    for o in (cyl("case", (0, 0, 0), 0.16, 0.04, gold, v=48), cyl("dial", (0, 0, 0.021), 0.145, 0.003, face, v=48), cyl("crown", (0, 0.18, 0), 0.025, 0.05, gold, rot=(math.radians(90), 0, 0))): o.parent = wc; o.location = o.location
    for k in range(12):
        tk = box("tick", (0, 0, 0), (0.008, 0.025, 0.002), ink); tk.parent = wc; a = k / 12 * math.tau; tk.location = (0.125 * math.sin(a), 0.125 * math.cos(a), 0.025); tk.rotation_euler = (0, 0, -a)
    hands = []
    for nm, ln, w in (("minute", 0.11, 0.008), ("second", 0.12, 0.003)):
        piv = bpy.data.objects.new(nm, None); bpy.context.scene.collection.objects.link(piv); piv.parent = wc; piv.location = (0, 0, 0.027)
        h = box(nm + "h", (0, 0, 0), (w, ln, 0.002), ink if nm == "minute" else pbr("red", (0.7, 0.05, 0.03), 0.5)); h.parent = piv; h.location = (0, ln / 2 - 0.01, 0); hands.append(piv)
    for t, a in ((41.3, 0), (45.9, -120)): hands[0].rotation_euler = (0, 0, math.radians(a)); hands[0].keyframe_insert("rotation_euler", frame=F(t))
    for t, a in ((41.3, 0), (45.9, -360 * 20)): hands[1].rotation_euler = (0, 0, math.radians(a)); hands[1].keyframe_insert("rotation_euler", frame=F(t))
    for p in hands:
        for fc in p.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    card("morgan_h", path=lambda t: Vector((0.0, 3.05 - walkdist(t, 45.0, 99, 0.25, 1.6 * 0.56 * 0.95), 0)))
    lan = light("POINT", (-1.2, 2.0, 1.9), 60, (1, 0.65, 0.3), 0.08); sphere("lanb", (-1.2, 2.0, 1.9), 0.05, emit("lb", (1, 0.7, 0.35), 40), 1)
    sunleak = light("SPOT", (0, 6.5, 3.0), 1500, (1, 0.92, 0.8), 0.1); sunleak.rotation_euler = (math.radians(70), 0, math.radians(180)); sunleak.data.spot_size = math.radians(40)
    godray((0.4, 4.5, 2.4), (math.radians(-65), 0, math.radians(0)), 4, 0.9, es=0.4)
    door = light("AREA", (0, -1.3, 1.3), 0, (1, 0.95, 0.85), 2.0); door.rotation_euler = (math.radians(-90), 0, 0); key_light(door, ((44.7, 0), (45.3, 1500), (46.2, 9000)))
    for i in range(30):
        smoke((random.uniform(-2.6, 2.6), random.uniform(0.2, 5.0), random.uniform(0.3, 2.8)), random.uniform(1.0, 1.9), (0.7, 0.68, 0.64), 0.42, drift=(random.uniform(-0.1, 0.1), 0, 0.05), grow=0.02)
    motes((0, 2.5, 1.5), (2.5, 2.5, 1.2), n=100, col=(1, 0.9, 0.7), es=1.5, r=0.006)
    K = [
        (41.30, (0.6, -0.4, 1.3), (0.0, 3.0, 1.2), (0, 3.0, 1.3), 28, 2.6, -6),
        (42.60, (0.4, 0.3, 1.15), (0.1, 3.0, 1.25), (0, 3.0, 1.3), 34, 2.2, 0),
        (43.40, (0.75, 0.75, 0.85), (0.72, 1.25, 0.72), (0.72, 1.25, 0.75), 45, 1.6, 0),
        (44.40, (0.65, 0.65, 0.95), (0.55, 1.4, 0.8), (0.72, 1.25, 0.75), 42, 1.6, 4),
        (44.90, (0.3, 0.6, 1.4), (0.0, 3.0, 1.55), (0, 3.0, 1.55), 30, 2.4, 0),
        (46.20, (0.1, -1.6, 1.55), (0.0, 2.5, 1.5), (0, 1.9, 1.5), 22, 3.0, 0),
    ]
    cam_keys(cam, E, K); finalize(cam, E, "H", exposure=0.4)

# ======================================================================== I (1920s street -> today)
def car(name, modern, col):
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    paint = pbr(name + "p", col, 0.25 if modern else 0.4, metal=0.5 if modern else 0.2, **{"Coat Weight": 0.6 if modern else 0.2})
    blk = pbr("blk", (0.02, 0.02, 0.02), 0.5); glass = pbr("glass", (0.05, 0.07, 0.09), 0.05, metal=0.3)
    parts = []
    if modern:
        parts += [box("body", (0, 0, 0.6), (4.4, 1.85, 0.7), paint, bevel=0.15), box("cab", (-0.2, 0, 1.15), (2.4, 1.6, 0.6), glass, bevel=0.15)]
        hl = emit("hl", (1, 0.97, 0.9), 30); tl = emit("tl", (1, 0.02, 0.01), 12)
        for s in (-1, 1): parts += [box("head", (2.2, s * 0.65, 0.68), (0.05, 0.35, 0.12), hl), box("tail", (-2.2, s * 0.65, 0.72), (0.05, 0.4, 0.12), tl)]
        R, WX, WY = 0.34, 1.4, 0.86
    else:
        parts += [box("body", (0.3, 0, 0.85), (3.0, 1.5, 0.7), paint, bevel=0.06), box("hood", (1.6, 0, 0.8), (1.0, 1.0, 0.55), paint, bevel=0.05),
                  box("cab", (-0.4, 0, 1.6), (1.6, 1.45, 0.9), blk, bevel=0.04), box("grille", (2.12, 0, 0.85), (0.06, 0.9, 0.6), steel)]
        for s in (-1, 1): parts += [box("fender", (1.3, s * 0.82, 0.55), (1.1, 0.3, 0.12), blk), box("fender", (-0.9, s * 0.82, 0.55), (1.1, 0.3, 0.12), blk),
                                    sphere("lamp", (2.15, s * 0.6, 1.15), 0.13, pbr("lampc", (0.95, 0.9, 0.7), 0.2, **{"Emission Color": (1, 0.85, 0.5, 1), "Emission Strength": 3}), 2)]
        R, WX, WY = 0.4, 1.25, 0.8
    for sx in (-1, 1):
        for sy in (-1, 1): parts.append(cyl("wheel", (sx * WX, sy * WY, R), R, 0.2, blk, rot=(math.radians(90), 0, 0)))
    for p in parts: p.parent = root
    return root

def drive(o, fn, t0, t1, step=2):
    for f in range(F(t0), F(t1) + 1, step):
        t = (f - 1) / 30; p, yaw = fn(t); o.location = p; o.rotation_euler = (0, 0, yaw); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)

if SEG == "I":
    sk, sun = sky(12, 250, 0.7, dust=2.0)
    TS = 51.2  # the jump to today
    for t, el, st, se in ((T0, 12, 0.7, 4.0), (TS - 0.05, 9, 0.6, 3.5), (TS + 0.05, 1.0, 0.25, 0.6), (T1, 0.5, 0.2, 0.4)):
        sk.sun_elevation = math.radians(el); sk.keyframe_insert("sun_elevation", frame=F(t))
        bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = st; bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].keyframe_insert("default_value", frame=F(t))
        sun.data.energy = se; sun.data.keyframe_insert("energy", frame=F(t)); sun.rotation_euler = (math.radians(90 - el), 0, math.radians(340)); sun.keyframe_insert("rotation_euler", frame=F(t))
    asphalt = wet_mat("asphalt", (0.05, 0.05, 0.05), puddle=0.6, scale=0.6)
    m, n, l = asphalt, asphalt.node_tree.nodes, asphalt.node_tree.links
    rough = n["Principled BSDF"].inputs["Roughness"]
    box("road", (0, 0, -0.05), (200, 200, 0.1), asphalt)
    line = pbr("paint", (0.85, 0.8, 0.6), 0.6)
    for k in range(-12, 13):
        if abs(k) > 1: box("lane", (k * 3.0, 0, 0.005), (1.5, 0.12, 0.01), line); box("lane", (0, k * 3.0, 0.005), (0.12, 1.5, 0.01), line)
    for i in range(8): box("zebra", (-3.5 + i * 1.0, -5.6, 0.005), (0.5, 2.2, 0.01), line)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("walk", (sx * 29, sy * 29, 0.08), (50, 50, 0.16), paving)
            h = random.choice((11, 14, 17)); bx, by = sx * 18.2, sy * 18.2
            box("bld", (bx, by, h / 2), (16, 16, h), brickw)
            for fl in range(1, int(h / 3.4)):
                for k in range(-3, 4):
                    for side in (0, 1):
                        wx, wy = (bx + k * 2.1, by - sy * 8.02) if side == 0 else (bx - sx * 8.02, by + k * 2.1)
                        wm = bpy.data.materials.get("winI") or pbr("winI", (0.05, 0.06, 0.08), 0.1, **{"Emission Color": (1, 0.7, 0.35, 1), "Emission Strength": 0.0})
                        box("w", (wx, wy, fl * 3.4 + 0.6), (1.0 if side == 0 else 0.06, 0.06 if side == 0 else 1.0, 1.6), wm)
            aw = stripes(f"aw{sx}{sy}", (0.1, 0.35, 0.2) if sx > 0 else (0.6, 0.1, 0.08), (0.9, 0.88, 0.8), 30)
            box("awning", (bx, by - sy * 8.6, 3.2), (12, 1.2, 0.08), aw, rot=(sy * 0.25, 0, 0))
    wm = bpy.data.materials["winI"]; es = wm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, v in ((TS - 0.05, 0.0), (TS + 0.05, 4.0)): es.default_value = v; es.keyframe_insert("default_value", frame=F(t))
    lampm = pbr("lglobe", (1, 0.95, 0.85), 0.2, **{"Emission Color": (1, 0.75, 0.45, 1), "Emission Strength": 0.0})
    les = lampm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, v in ((TS - 0.05, 0.3), (TS + 0.05, 25)): les.default_value = v; les.keyframe_insert("default_value", frame=F(t))
    for (x, y) in ((-5.2, -9), (5.2, 9), (-9, 5.2), (9, -9.5), (-5.2, 12), (12, 5.2)):
        cyl("lpost", (x, y, 2.2), 0.07, 4.4, steel); sphere("lglobe", (x, y, 4.5), 0.22, lampm, 2)
        L = light("POINT", (x, y, 4.3), 0, (1, 0.7, 0.4), 0.2); key_light(L, ((TS - 0.05, 0), (TS + 0.05, 300)))
    # ---- 1920s: Morgan's three-position signal and old cars
    old = []
    SX, SY = 4.6, -4.4
    old.append(cyl("tpole", (SX, SY, 1.8), 0.08, 3.6, pbr("green", (0.08, 0.2, 0.1), 0.5)))
    old.append(box("thead", (SX, SY, 3.7), (0.3, 0.3, 0.5), pbr("green2", (0.08, 0.2, 0.1), 0.5)))
    red = pbr("stopc", (0.75, 0.05, 0.04), 0.5); grn = pbr("goc", (0.1, 0.45, 0.15), 0.5); wht = pbr("txt", (0.95, 0.95, 0.9), 0.5)
    arms = []
    for k, (ang, mat, word) in enumerate(((0, grn, "GO"), (90, red, "STOP"))):
        piv = bpy.data.objects.new(f"arm{k}", None); bpy.context.scene.collection.objects.link(piv); piv.location = (SX, SY, 3.75); old.append(piv)
        a = box("arm", (0, 0, 0), (1.3, 0.05, 0.32), mat); a.parent = piv; a.location = (0.0, 0, 0); old.append(a)
        tx = text3d(word, (0, 0, 0), 0.24, wht, rot=(math.radians(90), 0, math.radians(180)), extrude=0.01); tx.parent = piv; tx.location = (0, 0.04, -0.09); old.append(tx)
        tx2 = text3d(word, (0, 0, 0), 0.24, wht, rot=(math.radians(90), 0, 0), extrude=0.01); tx2.parent = piv; tx2.location = (0, -0.04, -0.09); old.append(tx2)
        arms.append(piv)
    # GO arm faces the camera (along x) first; at "Stop." both turn to STOP (third position: all stop)
    for t, a0, a1 in ((T0, 0, 90), (49.9, 0, 90), (50.15, 90, 0), (T1, 90, 0)):
        arms[0].rotation_euler = (0, 0, math.radians(a0)); arms[0].keyframe_insert("rotation_euler", frame=F(t))
        arms[1].rotation_euler = (0, 0, math.radians(a1)); arms[1].keyframe_insert("rotation_euler", frame=F(t))
    bell = flash((SX, SY, 4.1), 49.96, 400, (1, 0.6, 0.2), 0.3)
    c1 = car("car1", False, (0.1, 0.12, 0.2)); c2 = car("car2", False, (0.35, 0.08, 0.06)); c3 = car("car3", False, (0.12, 0.25, 0.12))
    drive(c1, lambda t: (Vector((24 - (t - 46.2) * 9.0, -2.0, 0)), math.pi), 46.2, 49.5)
    def c2f(t):
        if t < 46.75: y = -24 + (t - 46.2) * 10
        else: u = min(1, (t - 46.75) / 0.45); y = -18.5 + 13.0 * (1 - (1 - u) ** 2)
        return Vector((2.0, y, 0)), math.pi / 2 + (0.12 * math.sin(min(1, max(0, t - 46.75) / 0.45) * math.pi))
    drive(c2, c2f, 46.2, TS)
    def c3f(t):
        if t < 50.1: x = 26 - (t - 47.6) * 7.0
        else: u = min(1, (t - 50.1) / 0.5); x = 26 - 2.5 * 7.0 - 3.0 * (1 - (1 - u) ** 2)
        return Vector((x, 2.0, 0)), math.pi
    drive(c3, c3f, 47.6, TS)
    sparks((2.0, -6.3, 0.05), 46.8, n=18, spread=1.5, up=1.2, life=0.5, dirv=(0, 2, 0)); sparks((2.6, -6.0, 0.05), 46.85, n=14, spread=1.5, up=1.2, life=0.5, dirv=(0, 2, 0))
    sparks((6.2, 1.3, 0.05), 50.15, n=18, spread=1.5, up=1.2, life=0.5, dirv=(-2, 0, 0)); sparks((6.2, 2.7, 0.05), 50.2, n=14, spread=1.5, up=1.2, life=0.5, dirv=(-2, 0, 0))
    for i in range(6): smoke((2 + random.uniform(-0.8, 0.8), -6.5 + random.uniform(-1, 1), 0.4), 0.9, (0.6, 0.55, 0.5), 0.45, drift=(0.2, 0.5, 0.3), grow=1.0, t_on=46.85 + i * 0.05)
    for i in range(6): smoke((6.3 + random.uniform(-0.8, 0.8), 2 + random.uniform(-1, 1), 0.4), 0.9, (0.6, 0.55, 0.5), 0.45, drift=(-0.5, 0.2, 0.3), grow=1.0, t_on=50.2 + i * 0.05)
    for o in [c1, c2, c3] + list(c1.children) + list(c2.children) + list(c3.children) + old:
        o.hide_render = False; o.keyframe_insert("hide_render", frame=F(TS) - 1); o.hide_render = True; o.keyframe_insert("hide_render", frame=F(TS))
    # ---- today: traffic light, modern cars
    new = []
    new.append(cyl("tlpole", (SX, SY, 2.0), 0.09, 4.0, steel)); new.append(box("tlhous", (SX, SY, 4.4), (0.4, 0.35, 1.2), pbr("tlh", (0.12, 0.1, 0.02), 0.5), bevel=0.04))
    LENS = {}
    for nm, z, col in (("red", 4.8, (1, 0.05, 0.02)), ("amber", 4.4, (1, 0.55, 0.02)), ("green", 4.0, (0.1, 1, 0.4))):
        lm = pbr("lens_" + nm, (0.05, 0.05, 0.05), 0.2, **{"Emission Color": (*col, 1), "Emission Strength": 0.0})
        for d in (-1, 1): new.append(cyl("lens", (SX, SY + d * 0.18, z), 0.13, 0.04, lm, rot=(math.radians(90), 0, 0)))
        for d in (-1, 1): new.append(box("visor", (SX, SY + d * 0.27, z + 0.12), (0.3, 0.16, 0.03), pbr("tlh2", (0.12, 0.1, 0.02), 0.5)))
        pl = light("POINT", (SX, SY - 0.45, z), 0, col, 0.15); LENS[nm] = (lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], pl)
    seq = {"green": [(TS, 1), (52.38, 1), (52.42, 0), (54.25, 0), (54.3, 1), (55.0, 1), (55.05, 0)],
           "amber": [(TS, 0), (52.38, 0), (52.42, 1), (53.4, 1), (53.45, 0), (55.0, 0), (55.05, 1), (56.3, 1), (56.35, 0)],
           "red": [(TS, 0), (53.4, 0), (53.45, 1), (54.25, 1), (54.3, 0), (56.3, 0), (56.35, 1)]}
    for nm, ks in seq.items():
        sock, pl = LENS[nm]
        for t, v in ks:
            sock.default_value = 60 * v; sock.keyframe_insert("default_value", frame=F(t)); pl.data.energy = 120 * v; pl.data.keyframe_insert("energy", frame=F(t))
    flare = flash((SX, SY - 0.4, 4.4), 52.42, 2500, (1, 0.55, 0.05), 0.5, 0.2); flash((SX, SY - 0.4, 4.4), 55.05, 1800, (1, 0.55, 0.05), 0.4, 0.2)
    c4 = car("car4", True, (0.6, 0.62, 0.65)); c5 = car("car5", True, (0.5, 0.05, 0.05))
    drive(c4, lambda t: (Vector((2.0, -20 + 13.5 * (1 - (1 - min(1, max(0, (t - TS) / 1.9))) ** 2), 0)), math.pi / 2), TS, T1)
    drive(c5, lambda t: (Vector((-40 + (t - TS) * 11, -2.0, 0)), 0), TS, T1)
    for o in [c4, c5] + list(c4.children) + list(c5.children) + new:
        o.hide_render = True; o.keyframe_insert("hide_render", frame=F(TS) - 1); o.hide_render = False; o.keyframe_insert("hide_render", frame=F(TS))
    swap = flash((0, -6, 4), TS - 0.02, 0, (1, 0.9, 0.7), 0.1); key_light(swap, ((TS - 0.25, 0), (TS, 30000), (TS + 0.3, 0)))
    card("morgan_i", (5.4, -5.6, 0.16)); card("morgan_j", (5.4, -5.6, 0.16))
    card("ped1", path=lambda t: Vector((-9 + min(t, 49.95) * 0 + max(0, min(t, 49.95) - 46.1) * 0.65, 5.6, 0.16)))
    K = [
        (46.20, (9.0, -13.0, 1.9), (2.0, -3.0, 1.0), (2.0, -6, 1.0), 24, 5, 0),
        (46.90, (6.0, -10.0, 1.3), (2.0, -5.5, 0.9), (2.0, -6.0, 0.9), 26, 4, -4),
        (47.60, (7.6, -7.9, 1.75), (5.4, -5.6, 1.6), (5.4, -5.6, 1.7), 38, 2.4, 0),
        (48.70, (7.2, -7.0, 2.1), (5.0, -5.4, 2.4), (5.4, -5.6, 2.0), 32, 2.6, 0),
        (49.50, (6.6, -2.2, 3.4), (SX, SY, 3.7), (SX, SY, 3.7), 36, 2.4, 0),
        (50.00, (6.2, -2.8, 3.6), (SX, SY, 3.75), (SX, SY, 3.75), 44, 2.4, 0),
        (50.45, (9.6, -1.2, 1.3), (6.0, 2.0, 0.9), (6.0, 2.0, 0.9), 26, 3, 3),
        (50.95, (4.0, -11.0, 6.0), (2.0, 0.0, 1.0), (2, 0, 1), 20, 8, -25),
        (51.30, (-5.0, -10.0, 5.5), (2.0, -2.0, 1.5), (2, -2, 1.5), 20, 8, 0),
        (52.20, (6.8, -1.4, 3.7), (SX, SY, 4.35), (SX, SY, 4.4), 36, 2.4, 0),
        (53.20, (7.6, -1.8, 3.3), (SX, SY, 4.3), (SX, SY, 4.4), 42, 2.4, 0),
        (54.10, (8.6, -9.8, 1.9), (5.4, -5.6, 2.0), (5.4, -5.6, 2.0), 36, 2.4, 0),
        (55.05, (8.9, -10.6, 1.6), (5.0, -4.6, 2.7), (5.4, -5.6, 2.0), 30, 2.8, 0),
        (56.00, (7.0, -7.4, 1.75), (5.4, -5.6, 1.62), (5.4, -5.6, 1.7), 44, 2.0, 0),
        (57.10, (7.2, -7.7, 1.9), (5.4, -5.6, 1.65), (5.4, -5.6, 1.7), 40, 2.0, 0),
        (58.50, (8.0, -26.0, 18.0), (3.0, -2.0, 2.0), (5.4, -5.6, 2.0), 22, 8, 0),
    ]
    cam_keys(cam, E, K); shake(E, 46.8, 47.4, 0.05, 1.2); shake(E, 50.1, 50.6, 0.05, 1.2)
    finalize(cam, E, "I", exposure=-0.6)
