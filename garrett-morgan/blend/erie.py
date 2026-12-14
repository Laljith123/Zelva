"""Lake Erie world (tunnel, shaft, crib, lake, Cleveland) and segments A-E camera."""
import sys, math, random, bpy
sys.path.insert(0, "/home/user/gm3/blend")
from lib3 import *
from mathutils import Vector
SEG = sys.argv[sys.argv.index("--") + 1]
RANGES = {"A": (0.0, 6.4), "B": (6.4, 9.3), "C": (9.3, 13.5), "D": (13.5, 22.5), "E": (22.5, 29.6)}
T0, T1 = RANGES[SEG]
reset(T0, T1 - 1 / 30)
random.seed(7)
TUN_L = 62.0; R = 1.9; ZC = 1.15; DECK = 27.0; WATER = 24.0

def walkdist(t, a, b, r, v):
    """distance walked by time t when speed ramps 0->v over r s after a and back to 0 over r s before b (matches wramp in clips3.mjs)"""
    if t <= a: return 0.0
    n = 200; t1 = min(t, b); h = (t1 - a) / n; s = 0.0
    for i in range(n):
        u = a + (i + 0.5) * h; s += max(0.0, min(1.0, (u - a) / r, (b - u) / r)) * v * h
    return s

def boolean(o, cutter):
    md = o.modifiers.new("cut", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = cutter; md.solver = "EXACT"; cutter.hide_render = True; cutter.hide_viewport = True

brick = tex_mat("brick", "brick", (0.36, 0.17, 0.11), (0.28, 0.13, 0.09), scale=7, rough=0.75, bump=0.35, grime=0.6)
timber = tex_mat("timber", "wave", (0.22, 0.14, 0.08), (0.12, 0.08, 0.05), scale=3, rough=0.7, bump=0.3)
steel = tex_mat("steel", "noise", (0.12, 0.11, 0.1), (0.3, 0.26, 0.22), scale=8, rough=0.45, metal=0.9, bump=0.1)
rust = tex_mat("rust", "noise", (0.25, 0.1, 0.04), (0.08, 0.05, 0.04), scale=12, rough=0.8, metal=0.4)
stone = tex_mat("stone", "voronoi", (0.32, 0.3, 0.27), (0.18, 0.17, 0.16), scale=3, rough=0.8, bump=0.4)
wetfloor = wet_mat("wet", (0.09, 0.07, 0.05), puddle=0.55)
bulb = emit("bulb", (1.0, 0.72, 0.4), 40)

def lamp(loc, e=60, col=(1, 0.68, 0.38)):
    sphere("bulbm", loc, 0.05, bulb, 1); cyl("cage", (loc[0], loc[1], loc[2] + 0.07), 0.035, 0.06, steel)
    return light("POINT", loc, e, col, 0.05)

def tunnel():
    t = cyl("tunnel", (0, 2 + TUN_L / 2, ZC), R, TUN_L, brick, rot=(math.radians(90), 0, 0), v=48, caps=False)
    face = box("face", (0, TUN_L + 2, 1.2), (4.2, 0.4, 3.4), stone)
    box("floor", (0, 2 + TUN_L / 2, -0.02), (3.2, TUN_L, 0.06), wetfloor)
    for x in (-0.45, 0.45): box("rail", (x, 2 + TUN_L / 2, 0.06), (0.06, TUN_L, 0.08), steel)
    for i in range(int(TUN_L / 0.8)): box("sleeper", (0, 2.4 + i * 0.8, 0.02), (1.4, 0.18, 0.06), timber)
    for i in range(int(TUN_L / 3)):
        y = 3 + i * 3
        for s in (-1, 1): box("post", (s * 1.45, y, 1.0), (0.16, 0.16, 2.0), timber)
        box("cap", (0, y, 2.35), (3.2, 0.18, 0.18), timber, rot=(0, 0, 0))
    cyl("pipe", (1.55, 2 + TUN_L / 2, 1.9), 0.06, TUN_L, rust, rot=(math.radians(90), 0, 0), v=12)
    cyl("cable", (-1.6, 2 + TUN_L / 2, 1.75), 0.02, TUN_L, steel, rot=(math.radians(90), 0, 0), v=8)
    lamps = []
    for i in range(10):
        y = 4 + i * 6.2; lamps.append(lamp((-1.25, y, 2.15), 110))
    # cart + tools at the face
    box("cart", (0, 54, 0.55), (1.0, 1.6, 0.7), rust, bevel=0.03)
    for i in range(8):
        box("rock", (random.uniform(-1, 1), random.uniform(57, 61), random.uniform(0.05, 0.25)), (random.uniform(0.15, 0.4),) * 3, stone, rot=(random.random(), random.random(), random.random()))
    return lamps

def shaft():
    import bmesh
    me = bpy.data.meshes.new("shaftwall"); bm = bmesh.new(); N = 48; levels = [-0.1, 3.3, 10, 20, 30.5]
    ring = [[bm.verts.new((2.0 * math.cos(k / N * math.tau), 2.0 * math.sin(k / N * math.tau), z)) for k in range(N)] for z in levels]
    for li in range(len(levels) - 1):
        for k in range(N):
            ang = (k + 0.5) / N * math.tau; dy = math.degrees(abs(math.atan2(math.cos(ang), math.sin(ang))))
            if li == 0 and dy < 68: continue   # opening into the tunnel (+y)
            bm.faces.new((ring[li][k], ring[li][(k + 1) % N], ring[li + 1][(k + 1) % N], ring[li + 1][k]))
    bm.to_mesh(me); o = bpy.data.objects.new("shaftwall", me); bpy.context.scene.collection.objects.link(o); me.materials.append(stone)
    for k in range(N): pass
    box("shaftfloor", (0, 0, -0.02), (4.2, 4.2, 0.06), wetfloor)
    for i in range(13):  # ring lamps and bracing
        z = 2.2 + i * 2.15; lamp((1.5 * math.cos(i * 2.1), 1.5 * math.sin(i * 2.1), z), 650, (1, 0.6, 0.3))
        sg = 1 if i % 2 else -1  # braces sit near the wall so the middle of the shaft stays open
        box("brace", (0, sg * 1.35, z + 0.6), (3.0, 0.14, 0.14), timber); box("brace2", (-sg * 1.35, 0, z + 1.6), (0.14, 3.0, 0.14), timber)
    for x in (-1.75,):
        for i in range(60): box("rung", (x, 0.2, 0.4 + i * 0.45), (0.06, 0.5, 0.04), steel)
        box("rail1", (x, -0.05, 14), (0.05, 0.05, 28), steel); box("rail2", (x, 0.45, 14), (0.05, 0.05, 28), steel)
    cyl("hoist", (0.8, 0.6, 15), 0.015, 30, steel, v=6); cyl("hoist2", (0.6, 0.6, 15), 0.015, 30, steel, v=6)

def crib():
    wall = cyl("crib", (0, 0, 22.5), 11, 9, stone, v=10)
    deck = cyl("deck", (0, 0, DECK + 0.1), 11.2, 0.3, timber, v=10)
    cut = cyl("dcut", (0, 0, 22), 2.0, 14, v=32); boolean(wall, cut); boolean(deck, cut)
    for a in range(10):  # rail posts on the rim
        ang = a / 10 * math.tau
        box("rimpost", (10.6 * math.cos(ang), 10.6 * math.sin(ang), DECK + 0.7), (0.18, 0.18, 1.2), timber)
    # headframe over shaft
    for sx in (-1, 1):
        for sy in (-1, 1): box("leg", (sx * 2.4, sy * 2.4, DECK + 4.5), (0.3, 0.3, 9), timber, rot=(sy * 0.08, -sx * 0.08, 0))
    for sx in (-1, 1): box("top", (sx * 2.45, 0, DECK + 9), (0.35, 5.2, 0.35), timber); box("top", (0, sx * 2.45, DECK + 9), (5.2, 0.35, 0.35), timber)
    box("top", (0, -1.4, DECK + 9), (5.2, 0.3, 0.3), timber)
    cyl("sheave", (0, -1.4, DECK + 9.8), 1.0, 0.2, steel, rot=(0, math.radians(90), 0), v=32)
    box("winch", (6.0, 3.5, DECK + 1.4), (3.0, 2.4, 2.6), timber, bevel=0.05)
    box("winchroof", (6.0, 3.5, DECK + 2.8), (3.4, 2.8, 0.2), rust)
    for i in range(10):
        box("crate", (random.uniform(-8, 8), random.uniform(-8, 8), DECK + 0.4), (0.8, 0.8, 0.8), timber, rot=(0, 0, random.random()))
    for i in range(6):
        cyl("barrel", (random.uniform(-7, 7), random.uniform(3, 8), DECK + 0.5), 0.35, 1.0, rust)
    lamps = []
    for (x, y) in ((-5, -6), (5, -5.5), (-6, 4), (3.5, 7)):
        box("pole", (x, y, DECK + 1.8), (0.12, 0.12, 3.6), timber); lamps.append(lamp((x, y, DECK + 3.7), 1600))
    return lamps

def lake_city():
    m, n, l = new_mat("water"); b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.01, 0.015, 0.02, 1); b.inputs["Roughness"].default_value = 0.08
    tc = n.new("ShaderNodeTexCoord"); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.2; nz.inputs["Detail"].default_value = 8
    mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.3, 1.0, 1.0); l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], nz.inputs[0])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.3; l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, -1500, WATER)); bpy.context.active_object.data.materials.append(m)
    # Cleveland skyline: windows as random lit cells
    w, n, l = new_mat("windows"); b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.03, 0.03, 0.035, 1)
    tc = n.new("ShaderNodeTexCoord"); vo = n.new("ShaderNodeTexVoronoi"); vo.feature = "F1"; vo.inputs["Scale"].default_value = 0.6
    mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, 1.4); l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], vo.inputs[0])
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.86; cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].position = 0.87; cr.color_ramp.elements[1].color = (1, 0.66, 0.32, 1)
    l.new(vo.outputs["Color"], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 5
    b.inputs["Roughness"].default_value = 0.9
    for i in range(260):
        x = random.uniform(-1100, 1100); y = random.uniform(-1650, -1150); h = random.choice((10, 14, 18, 22, 30, 40, 55, 80)) * random.uniform(0.7, 1.2)
        if abs(x) < 300: h *= 1.6
        box("bld", (x, y, WATER + h / 2), (random.uniform(18, 45), random.uniform(18, 40), h), w)
    sl = emit("shore", (1, 0.7, 0.35), 25)
    for i in range(90): sphere("shorel", (random.uniform(-1200, 1200), -1120 + random.uniform(-5, 5), WATER + 3), 1.2, sl, 1)

def tug(loc):
    hull = box("hull", loc, (4.0, 11, 2.2), pbr("hullp", (0.08, 0.08, 0.09), 0.5), bevel=0.4)
    box("cabin", (loc[0], loc[1] + 1.2, loc[2] + 2.0), (2.8, 3.5, 2.0), pbr("cabp", (0.16, 0.13, 0.1), 0.6))
    cyl("funnel", (loc[0], loc[1] + 3.2, loc[2] + 3.5), 0.5, 2.6, pbr("fun", (0.18, 0.04, 0.03), 0.5))
    win = emit("tugwin", (1, 0.75, 0.45), 8)
    for k in range(3): box("tw", (loc[0] + 1.42, loc[1] + 0.2 + k * 1.0, loc[2] + 2.2), (0.04, 0.6, 0.5), win)

def night_world():
    world((0.004, 0.006, 0.014), 1.0, stars=True)
    w = bpy.context.scene.world; n, l = w.node_tree.nodes, w.node_tree.links; bg = n["Background"]
    # horizon city glow added on top of stars
    tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"], sep.inputs[0])
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (0.08, 0.045, 0.025, 1)
    cr.color_ramp.elements[1].position = 0.16; cr.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1); l.new(sep.outputs[2], cr.inputs[0])
    old = bg.inputs[0].links[0].from_socket; ad = n.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = 1
    l.new(old, ad.inputs[6]); l.new(cr.outputs[0], ad.inputs[7]); l.new(ad.outputs[2], bg.inputs[0])
    moon = emit("moon", (1, 0.95, 0.85), 30); sphere("moon", (-700, -2600, 520), 45, moon, 3); light("SUN", (0, 0, 50), 0.25, (0.55, 0.65, 1.0), 2, rot=(math.radians(60), 0, math.radians(200)))

cam, E = camera()
night_world()

# ======================================================================== A
if SEG == "A":
    lamps = tunnel(); shaft(); crib(); lake_city()
    # crew at the face
    card("w1", (-0.75, 51.2, 0)); card("w2", (0.35, 49.7, 0))
    card("w3", path=lambda t: Vector((0.85 - max(0, t - 1.2) * 0.0, 51.4 - max(0, t - 1.2) * 2.8, 0)))
    face_l = lamp((0.9, 50.5, 2.1), 70)
    fireball((0, 59.5, 1.3), 0.45, r=1.6, dur=1.4, es=40)
    debris((0, 59.0, 1.3), 0.46, n=28, speed=9, dirv=(0, -1, 0.25)); sparks((0, 58.8, 1.2), 0.46, n=30, spread=4, up=3, life=0.7, dirv=(0, -5, 0))
    sparks((-0.5, 52.0, 0.4), 0.15, n=8, spread=1.5, up=1.2, life=0.35); sparks((0.6, 51.0, 0.4), 0.33, n=8, spread=1.5, up=1.2, life=0.35)
    # gas / dust wave chasing the camera down the tunnel
    camy = [(1.55, 59.0), (2.3, 32.0), (3.1, 10.5), (3.4, 6.0)]
    def wave_t(y):
        for (ta, ya), (tb, yb) in zip(camy, camy[1:]):
            if yb < ya and yb <= y <= ya: return ta + (ya - y) / (ya - yb) * (tb - ta)
        return 3.4
    for i in range(36):
        y = 59 - i * 1.5; ton = wave_t(y)
        smoke((random.uniform(-0.9, 0.9), y, random.uniform(0.5, 1.9)), random.uniform(1.4, 2.4), (0.8, 0.7, 0.55), 0.55, drift=(0, -2.0, 0.15),
              emitc=(1, 0.42, 0.12), es=3.5 if i % 3 == 0 else 1.2, grow=0.5, t_on=ton)
    fl = light("POINT", (0, 59, 1.3), 0, (1, 0.45, 0.12), 0.6)
    for (ta, ya) in camy: fl.location = (0, ya, 1.3); fl.keyframe_insert("location", frame=F(ta))
    for (ta, z) in ((3.55, 0.8), (4.3, 11.0), (4.85, 23.0), (5.3, 27.5)): fl.location = (0, 0, z); fl.keyframe_insert("location", frame=F(ta))
    fl.location = (0, 59, 1.3); fl.keyframe_insert("location", frame=F(0.5)); key_light(fl, ((0.5, 0), (0.6, 2500), (1.6, 1500), (3.1, 1500), (3.55, 2600), (4.85, 2600), (5.4, 0)))
    # the fiery gas keeps chasing the camera up the shaft
    for i in range(12):
        z = 0.8 + i * 2.1; ton = 3.55 + (z - 1.4) / (29.5 - 1.4) * 1.3 + 0.2
        smoke((random.uniform(-0.8, 0.8), random.uniform(-0.8, 0.8), max(0.5, z - 3.0)), random.uniform(1.6, 2.4), (0.8, 0.7, 0.55), 0.5, drift=(0, 0, 2.2),
              emitc=(1, 0.42, 0.12), es=3.0 if i % 2 == 0 else 1.2, grow=0.4, t_on=ton)
    sparks((0, 0, 1.0), 3.6, n=26, spread=1.2, up=9, life=1.2)
    motes((0, 40, 1.2), (1.4, 20, 1.0), n=140, t0=0, t1=6.5, col=(1, 0.8, 0.55), es=2.0)
    # lamps flicker after the blast
    for i, L in enumerate(lamps):
        seq = [(0, 110), (0.44, 110)]; tt = 0.46 + (60 - L.location.y) / 60 * 0.3
        for k in range(6): seq += [(tt + k * 0.11, 10 if k % 2 == 0 else 110)]
        key_light(L, seq + [(tt + 0.8, 110)])
    # plume from the shaft top once the wave gets there
    for i in range(16):
        smoke((random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5), DECK + 1 + i * 0.6), 3 + i * 0.4, (0.45, 0.4, 0.35), 0.45, drift=(random.uniform(-0.5, 0.5), -0.6, 2.4), grow=0.3, t_on=4.95 + i * 0.06,
              emitc=(1, 0.45, 0.15), es=0.6 if i < 6 else 0.0)
    crib_lamps = []  # crib lamps already made inside crib()
    tug((3, -24, WATER + 0.6))
    sl = light("SPOT", (3, -19.5, WATER + 4.3), 60000, (1, 0.92, 0.8), 0.15); sl.data.spot_size = math.radians(14); sl.data.spot_blend = 0.4
    sl.rotation_euler = (math.radians(80), 0, math.radians(170))
    sphere("slglow", (3, -19.4, WATER + 4.3), 0.25, emit("slg", (1, 0.95, 0.85), 80), 2)
    K = [
        (0.00, (0.55, 45.6, 1.05), (0.1, 50.6, 1.35), (0.35, 49.7, 1.4), 30, 2.2, 0),
        (0.40, (0.45, 46.4, 1.12), (0.1, 50.6, 1.4), (0.35, 49.7, 1.4), 32, 2.2, 0),
        (0.60, (0.5, 46.2, 1.0), (0.2, 52, 1.5), (0.35, 49.7, 1.4), 26, 2.8, -6),
        (1.25, (0.38, 48.0, 1.55), (0.35, 49.8, 1.58), (0.35, 49.7, 1.55), 40, 2.0, 4),
        (1.55, (0.35, 47.4, 1.5), (0.3, 50.2, 1.5), (0.35, 49.7, 1.5), 32, 2.4, 0),
        (2.30, (0.0, 26.0, 1.3), (0.0, 38, 1.2), (0.0, 45, 1.2), 16, 8, -35),
        (3.10, (0.0, 4.5, 1.25), (0.0, 14, 1.3), (0, 20, 1.3), 16, 8, 10),
        (3.55, (0.0, 0.6, 1.4), (0.0, -0.3, 8.0), (0, 0, 8), 14, 8, 60),
        (4.30, (0.0, 0.2, 16.0), (0.0, 0.0, 30), (0, 0, 30), 14, 8, 200),
        (4.85, (0.1, 0.0, 29.5), (0.3, -1.5, 40), (0, -3, 40), 16, 8, 330),
        (5.45, (5.0, 9.0, 41.0), (0.0, -3.0, 29.0), (0.0, 0.0, 29.0), 18, 8, 360),
        (6.40, (6.0, 30.0, 42.0), (-14, -270, -21), (0, 0, 28), 18, 8, 360),
    ]
    cam_keys(cam, E, K); shake(E, 0.45, 2.2, 0.12, 1.2)
    finalize(cam, E, "A")

def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def vcard_pos(track, y0, t, sign=1):
    """integrate the card's vcardPath (m/s) from its t0"""
    m = META[track]; vp = m["vcardPath"]; y = y0; tt = m["t0"]
    for (ta, va), nxt in zip(vp, vp[1:] + [(99, vp[-1][1])]):
        tb = nxt[0]; dt = max(0, min(t, tb) - max(tt, ta))
        y += va * dt * sign
    return y
def gas(y0, y1, n, z=(0.4, 2.0), alpha=0.55, size=(1.4, 2.4)):
    for i in range(n):
        smoke((random.uniform(-1.0, 1.0), random.uniform(y0, y1), random.uniform(*z)), random.uniform(*size), (0.45, 0.55, 0.3), alpha,
              drift=(random.uniform(-0.05, 0.05), random.uniform(-0.15, 0.05), random.uniform(0.0, 0.06)), emitc=(0.35, 0.6, 0.15), es=0.35, grow=0.03)

if SEG == "B":
    lamps = tunnel(); shaft(); crib(); lake_city(); tug((3, -24, WATER + 0.6))
    for L in lamps: key_light(L, ((7.0, 170), (8.6, 150), (8.9, 30), (9.15, 0)))
    gas(5.6, 16, 40); motes((0, 6, 1.2), (1.3, 5, 1.0), n=80, col=(0.7, 1, 0.5), es=1.5)
    card("r1", path=lambda t: Vector((0.55, vcard_pos("r1", 1.2, t), 0)))
    card("r2", path=lambda t: Vector((0.15, vcard_pos("r2", 0.5, t), 0)))
    for tr, x, y0 in (("r1", 0.55, 1.2), ("r2", 0.15, 0.5)):
        L = light("POINT", (0, 0, 0), 70, (1, 0.7, 0.35), 0.05)
        for f in range(F(6.4), F(9.3) + 1):
            t = (f - 1) / 30; L.location = (x - 0.25, vcard_pos(tr, y0, t) + 0.35, 0.8); L.keyframe_insert("location", frame=f)
        key_light(L, ((8.3, 70), (8.45, 0)))
    # the dropped lantern rolls and gutters out
    lan = pbr("langlass", (1, 0.85, 0.6), 0.1, **{"Emission Color": (1, 0.7, 0.35, 1), "Emission Strength": 6})
    body = cyl("lantern", (0.35, 5.0, 0.12), 0.07, 0.2, lan, rot=(0, math.radians(90), 0), v=16)
    key_vis(body, 8.45, None)
    for t, x, rz in ((8.45, 0.35, 0), (8.7, 0.2, 2.4), (9.0, 0.08, 3.6), (9.3, 0.05, 3.8)):
        body.location = (x, 5.0 + (t - 8.45) * 0.15, 0.08); body.rotation_euler = (rz, math.radians(90), 0.3)
        body.keyframe_insert("location", frame=F(t)); body.keyframe_insert("rotation_euler", frame=F(t))
    ll = light("POINT", (0.3, 5.05, 0.25), 0, (1, 0.62, 0.3), 0.05)
    key_light(ll, ((8.44, 0), (8.45, 30), (8.8, 22), (8.9, 6), (8.95, 20), (9.05, 3), (9.1, 12), (9.18, 0)))
    K = [
        (6.40, (6.0, 30.0, 42.0), (-14, -270, -21), (0, 0, 28), 18, 8, 0),
        (6.80, (1.2, 2.5, 33.0), (0.0, 0.0, 20.0), (0, 0, 20), 16, 8, -40),
        (7.20, (0.1, 0.3, 6.0), (0.0, 0.0, -4.0), (0, 0, 0), 16, 8, -250),
        (7.50, (-0.9, 1.6, 1.35), (0.4, 4.2, 1.0), (0.4, 3.8, 1.0), 18, 4, -360),
        (8.25, (-1.2, 3.6, 1.05), (0.4, 5.4, 0.85), (0.4, 5.1, 0.9), 20, 3.2, -360),
        (8.80, (-0.6, 4.3, 0.45), (0.3, 5.1, 0.15), (0.3, 5.05, 0.12), 26, 2.2, -362),
        (9.30, (-0.35, 4.6, 0.3), (0.2, 5.1, 0.1), (0.2, 5.1, 0.1), 32, 1.8, -363),
    ]
    cam_keys(cam, E, K); shake(E, 7.5, 9.3, 0.04, 1.5)
    finalize(cam, E, "B", exposure=0.6)

if SEG in ("C", "D"):
    shaft(); crib_l = crib(); lake_city(); tug((3, -24, WATER + 0.6))
    sl = light("SPOT", (3, -19.5, WATER + 4.3), 90000, (1, 0.92, 0.8), 0.15); sl.data.spot_size = math.radians(16); sl.data.spot_blend = 0.4
    sl.rotation_euler = (math.radians(84), 0, math.radians(172))
    sphere("slglow", (3, -19.4, WATER + 4.3), 0.25, emit("slg", (1, 0.95, 0.85), 120), 2)
    pass  # godray((2.0, -14.0, WATER + 4.2), (math.radians(-84), 0, math.radians(-8)), 11, 1.6, es=0.12)
    for i in range(24):  # shaft plume hanging over deck
        smoke((random.uniform(-3, 3), random.uniform(-3, 3), DECK + random.uniform(2, 14)), random.uniform(3, 6), (0.4, 0.38, 0.35), 0.5, drift=(0.1, -0.2, 0.6), grow=0.03)
    motes((0, -7, DECK + 1.5), (5, 5, 1.5), n=120, col=(1, 0.9, 0.7), es=1.8, r=0.008)
    if SEG == "C":
        for L in crib_l: key_light(L, ((9.3, 0), (9.45, 1600)))
        key_light(sl, ((9.3, 0), (9.5, 90000)))
        card("police", (-1.5, -5.0, DECK + 0.25)); card("crew_c", (1.9, -3.6, DECK + 0.25))
        fill = light("AREA", (-2.6, -6.6, DECK + 2.2), 140, (1, 0.8, 0.6), 1.2); fill.rotation_euler = (math.radians(55), 0, math.radians(220))
        card("morgan_c", path=lambda t: Vector((0.5, -11.3 + walkdist(t, 10.0, 11.9, 0.25, 1.7 * 0.59) - walkdist(10.4, 10.0, 11.9, 0.25, 1.7 * 0.59), DECK + 0.25)))
        K = [
            (9.30, (-10, -23, 34), (-1.5, -5, 28), (-1.5, -5, 28), 28, 8, 4),
            (10.30, (-4.2, -9.6, 29.2), (-1.5, -5.0, 28.4), (-1.5, -5.0, 28.4), 32, 2.8, 0),
            (11.05, (-2.5, -3.6, 28.8), (0.4, -10.6, 28.3), (0.5, -10.6, 28.3), 42, 2.0, -3),
            (11.90, (-0.7, -6.4, 28.45), (0.5, -9.8, 28.45), (0.5, -9.8, 28.5), 50, 2.0, 0),
            (12.25, (-3.1, -7.4, 28.35), (-1.5, -5.0, 28.55), (-1.5, -5.0, 28.6), 34, 2.0, 3),
            (13.50, (-2.6, -6.9, 28.45), (-1.5, -5.0, 28.6), (-1.5, -5.0, 28.6), 40, 2.0, 0),
        ]
        cam_keys(cam, E, K); shake(E, 12.15, 13.4, 0.025, 2.0)
        finalize(cam, E, "C", exposure=0.5)
    else:
        for L in crib_l: L.data.energy = 1600
        MX, MY = 0.5, -9.8
        sm = lambda t, a, b: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - a) / (b - a))))
        card("morgan_d", path=lambda t: Vector((MX, MY + walkdist(t, 14.45, 16.35, 0.3, 1.25 * 0.50) + walkdist(t, 22.0, 99, 0.2, 1.6 * 0.55), DECK + 0.25)))
        card("frank_d", path=lambda t: Vector((MX + 1.25, MY - 0.7 + walkdist(t, 22.05, 99, 0.2, 1.6 * 0.55), DECK + 0.25)))
        card("police", (-1.5, -5.0, DECK + 0.25)) if False else None
        # low smoke layer at chest height, clean air glowing near the floor flowing into the sponge
        for i in range(18):
            smoke((MX + random.uniform(-3, 3), MY - random.uniform(0.6, 3.5), DECK + random.uniform(1.4, 2.3)), random.uniform(0.9, 1.5), (0.5, 0.48, 0.44), 0.3, drift=(0.15, 0.0, 0.02), grow=0.02)
        fill = light("AREA", (MX - 0.8, MY + 1.8, DECK + 1.9), 120, (1, 0.8, 0.6), 1.2); fill.rotation_euler = (math.radians(60), 0, math.radians(200))
        sponge = Vector((MX + 0.32, MY + 1.05, DECK + 0.33)); am = emit("air", (0.6, 0.9, 1.0), 12)
        for k in range(30):
            o = sphere(f"air{k}", sponge, 0.012, am, 1); o.visible_shadow = False
            for rep in range(3):
                ts = 18.6 + k * 0.03 + rep * 0.4; p = sponge + Vector((random.uniform(-0.9, 0.9), random.uniform(-0.9, 0.9), random.uniform(0.0, 0.25)))
                o.location = p; o.keyframe_insert("location", frame=F(ts)); o.location = sponge; o.keyframe_insert("location", frame=F(ts + 1.5))
            key_vis(o, 18.6, 19.8)
        rim = light("AREA", (MX, MY - 1.6, DECK + 2.2), 0, (0.7, 0.8, 1.0), 2.0); rim.rotation_euler = (math.radians(-60), 0, 0)
        key_light(rim, ((16.9, 0), (17.3, 900), (18.1, 300)))
        hf = flash((MX + 0.2, MY - 1.5, DECK + 2.4), 17.25, 3000, (1, 0.9, 0.7), 0.5, 0.3)
        K = [
            (13.50, (-2.6, -6.9, 28.45), (-1.5, -5.0, 28.6), (-1.5, -5.0, 28.6), 40, 2.0, 0),
            (14.40, (-1.6, -6.3, 28.1), (MX + 0.6, MY, 28.3), (MX, MY, 28.3), 28, 2.4, 0),
            (15.40, (-0.4, -5.9, 28.0), (MX, MY + 0.55, 28.35), (MX, MY + 0.55, 28.35), 28, 2.2, 0),
            (16.40, (0.2, -6.3, 27.7), (MX, MY + 1.0, 28.5), (MX, MY + 1.0, 28.5), 26, 2.2, 0),
            (17.00, (0.4, -7.0, 27.4), (MX, MY + 0.9, 28.95), (MX, MY + 1.0, 28.9), 22, 2.0, -4),
            (17.40, (0.45, -7.3, 28.25), (MX, MY + 1.0, 28.6), (MX, MY + 1.0, 28.6), 34, 2.0, 0),
            (18.40, (MX + 0.1, -7.15, 28.6), (MX + 0.15, MY + 1.0, 28.55), (MX + 0.15, MY + 1.0, 28.6), 26, 2.0, 0),
            (19.30, (MX + 0.6, -7.4, 27.35), (MX + 0.3, MY + 1.0, 27.45), (MX + 0.3, MY + 1.0, 27.45), 28, 1.8, 6),
            (20.30, (MX - 0.25, -7.0, 28.55), (MX + 0.1, MY + 1.0, 28.6), (MX + 0.1, MY + 1.0, 28.7), 26, 2.0, 0),
            (21.70, (MX + 0.3, -6.9, 28.6), (MX, MY + 1.0, 28.7), (MX, MY + 1.0, 28.8), 28, 2.2, 0),
            (22.50, (0.2, -3.6, 29.8), (0, 0, 26.0), (0, 0, 27), 18, 6, 0),
        ]
        cam_keys(cam, E, K); shake(E, 17.2, 17.6, 0.03, 1.0)
        finalize(cam, E, "D", exposure=0.5)

if SEG == "E":
    lamps = tunnel(); shaft(); crib(); lake_city()
    for L in lamps: L.data.energy = 70
    gas(5.5, 22, 60)
    def cz(t): return DECK * (1 - ss((t - 22.6) / 1.35))
    cage_m = steel
    cg = []
    for sx in (-1, 1):
        for sy in (-1, 1): cg.append(box("cpost", (sx * 0.8, sy * 0.8, 1.2), (0.06, 0.06, 2.4), cage_m))
    cg.append(box("cfloor", (0, 0, 0.03), (1.7, 1.7, 0.06), timber)); cg.append(box("croof", (0, 0, 2.4), (1.7, 1.7, 0.05), cage_m))
    for o in cg:
        base = o.location.copy()
        for f in range(F(22.5), F(24.2) + 1, 2): o.location = base + Vector((0, 0, cz((f - 1) / 30))); o.keyframe_insert("location", frame=f)
    cl = light("POINT", (0, 0, 2.2), 120, (1, 0.75, 0.45), 0.1)
    for f in range(F(22.5), F(24.2) + 1, 2): cl.location = (0, 0, cz((f - 1) / 30) + 2.2); cl.keyframe_insert("location", frame=f)
    card("morgan_cage", path=lambda t: Vector((-0.35, -0.2, cz(t) + 0.06)))
    card("frank_cage", path=lambda t: Vector((0.4, -0.1, cz(t) + 0.06)))
    starts = {"drag1": (0.55, 6.0, 24.1), "drag2": (0.25, 11.0, 27.6), "drag3": (0.6, 13.6, 28.5)}
    for tr, (x, y0, tv) in starts.items():
        o = card(tr, path=lambda t, x=x, y0=y0: Vector((x, y0 - max(0, t - 24.1) * 0.42, 0)))
        if tv > 24.2:
            o.hide_render = True; o.keyframe_insert("hide_render", frame=F(24.1)); o.hide_render = False; o.keyframe_insert("hide_render", frame=F(tv))
    day = light("POINT", (0, 0.2, 8), 0, (1, 0.97, 0.92), 1.0); key_light(day, ((29.0, 0), (29.6, 60000)))
    K = [
        (22.50, (0.2, -3.6, 29.8), (0, 0, 26.0), (0, 0, 27), 18, 6, 0),
        (22.90, (-1.35, 1.1, DECK - 4.0), (0, -0.2, cz(22.9) + 1.3), (0, -0.2, cz(22.9) + 1.4), 16, 4, 0),
        (23.50, (-1.35, 1.1, cz(23.5) + 0.6), (0, -0.2, cz(23.5) + 1.4), (0, -0.2, cz(23.5) + 1.4), 16, 4, 0),
        (24.00, (-1.2, 1.2, 1.2), (0.0, 0.0, 1.3), (0, 0, 1.3), 18, 4, 0),
        (24.50, (-1.3, 4.0, 1.1), (0.6, 6.6, 0.9), (0.55, 5.8, 0.95), 20, 3.0, 0),
        (26.50, (-1.3, 3.4, 1.0), (0.5, 5.2, 0.9), (0.55, 5.0, 0.95), 22, 3.0, 0),
        (28.13, (-1.2, 4.6, 1.2), (0.3, 9.4, 1.0), (0.25, 9.3, 1.0), 26, 3.0, 2),
        (28.84, (-1.1, 5.2, 1.2), (0.5, 11.4, 1.0), (0.6, 11.3, 1.0), 36, 3.0, -2),
        (29.60, (-0.5, 2.0, 1.4), (0.0, -0.5, 3.5), (0, 0, 2), 18, 8, 0),
    ]
    cam_keys(cam, E, K); shake(E, 24.5, 29.0, 0.015, 1.2)
    finalize(cam, E, "E", exposure=0.5)
