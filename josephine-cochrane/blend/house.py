"""Scene A: Josephine's kitchen -> hall with the portrait -> back yard at golden hour -> George's shed with the machine.
One continuous camera move. Run: blender python house.py   (PLAN=1 writes card motion for the character renderer)"""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector, Euler, Quaternion
from lib import *
import lib
from props import *
from blocking import JO_A, MAID_A, GEORGE_A, MACHINE_A

T0, T1 = 0.0, 41.9
s = reset(T0, T1); s.render.resolution_x, s.render.resolution_y = 432, 768
R = math.radians
random.seed(1886)

# ------------------------------------------------------------------ materials
M = dict(
    floor=plank("floor", (0.32, 0.19, 0.1), (0.26, 0.15, 0.08)),
    hallfloor=plank("hallfloor", (0.22, 0.12, 0.07), (0.18, 0.1, 0.06), w=0.1),
    wainscot=plank("wainscot", (0.28, 0.16, 0.08), (0.24, 0.13, 0.07), w=0.18, rot=R(90), length=0.9),
    paper=stripes("paper", (0.78, 0.74, 0.58), (0.62, 0.66, 0.5)),
    hallpaper=stripes("hallpaper", (0.42, 0.1, 0.12), (0.34, 0.07, 0.1), period=0.12, damask=True),
    ceiling=pbr("ceiling", (0.72, 0.68, 0.6), 0.8), beam=plank("beam", (0.2, 0.11, 0.06), (0.17, 0.09, 0.05), w=0.3),
    wood=plank("wood", (0.36, 0.2, 0.1), (0.31, 0.17, 0.09), w=0.2), darkwood=plank("darkwood", (0.16, 0.08, 0.04), (0.13, 0.06, 0.03), w=0.2),
    paint=pbr("paint", (0.25, 0.36, 0.34), 0.55), trim=pbr("trim", (0.86, 0.82, 0.72), 0.4),
    iron=pbr("iron", (0.03, 0.03, 0.035), 0.35, 0.8), copper=pbr("copper", (0.95, 0.5, 0.3), 0.22, 1.0), brass=pbr("brass", (0.95, 0.75, 0.35), 0.25, 1.0),
    tin=pbr("tin", (0.75, 0.76, 0.78), 0.3, 1.0), wire=pbr("wire", (0.62, 0.64, 0.66), 0.35, 1.0),
    glass=pbr("glass", (0.9, 0.95, 1.0), 0.02, **{"Transmission Weight": 1.0, "IOR": 1.45}),
    water=pbr("water", (0.6, 0.7, 0.72), 0.05, **{"Transmission Weight": 0.9, "IOR": 1.33}),
    suds=pbr("suds", (0.95, 0.95, 0.97), 0.3, **{"Subsurface Weight": 0.4}),
    cloth=pbr("cloth", (0.92, 0.9, 0.84), 0.8), redcloth=tex_mat("redcloth", "wave", (0.5, 0.08, 0.06), (0.32, 0.04, 0.04), scale=12, rough=0.85, bump=0.05),
    rug=tex_mat("rug", "voronoi", (0.42, 0.12, 0.08), (0.2, 0.08, 0.14), scale=9, rough=0.9, bump=0.1),
    fire=emit("fire", (1.0, 0.38, 0.08), 18), lampglow=emit("lampglow", (1.0, 0.72, 0.38), 12), candle=emit("candle", (1.0, 0.66, 0.3), 25),
    paper_env=pbr("envelope", (0.86, 0.8, 0.66), 0.7), redseal=pbr("seal", (0.6, 0.05, 0.04), 0.4), black=pbr("black", (0.015, 0.015, 0.02), 0.6),
    jar=pbr("jar", (0.55, 0.65, 0.5), 0.05, **{"Transmission Weight": 0.85}), flour=pbr("flour", (0.85, 0.8, 0.7), 0.8),
    leaf=tex_mat("leaf", "voronoi", (0.12, 0.28, 0.08), (0.05, 0.14, 0.04), scale=6, rough=0.7, bump=0.4),
    bark=tex_mat("bark", "wave", (0.18, 0.12, 0.08), (0.1, 0.07, 0.05), scale=8, rough=0.9, bump=0.6),
    grass=tex_mat("grass", "noise", (0.16, 0.26, 0.07), (0.3, 0.36, 0.1), scale=3, rough=0.85, bump=0.3),
    dirt=tex_mat("dirt", "noise", (0.25, 0.18, 0.11), (0.16, 0.11, 0.07), scale=6, rough=0.95, bump=0.4),
    stone=tex_mat("stone", "voronoi", (0.42, 0.4, 0.36), (0.3, 0.29, 0.27), scale=6, rough=0.8, bump=0.5),
    shedwall=plank("shedwall", (0.33, 0.24, 0.15), (0.27, 0.19, 0.12), w=0.2, rot=R(90), length=3.0, rough=0.8),
    sheet=pbr("sheet", (0.93, 0.92, 0.88), 0.85, **{"Subsurface Weight": 0.15}), fence=pbr("fence", (0.82, 0.8, 0.74), 0.7),
    roof=tex_mat("roof", "brick", (0.22, 0.2, 0.2), (0.17, 0.15, 0.15), scale=8, rough=0.8, bump=0.3),
    brick=tex_mat("brick", "brick", (0.45, 0.2, 0.14), (0.38, 0.16, 0.12), scale=6, rough=0.85, bump=0.4),
    tile=tex_mat("tile", "brick", (0.9, 0.9, 0.86), (0.84, 0.86, 0.86), scale=14, rough=0.15, bump=0.15),
    gold=pbr("gold", (1.0, 0.78, 0.36), 0.2, 1.0), sepia=pbr("sepia", (0.45, 0.33, 0.2), 0.6),
    window_lit=emit("winlit", (1.0, 0.7, 0.35), 6),
)

def wall(name, a, b, z0, z1, m, th=0.12, holes=()):
    """vertical wall from a to b (x,y) with rectangular holes [(u0, u1, z0, z1)] along its length"""
    a, b = Vector((*a, 0)), Vector((*b, 0)); d = b - a; Lw = d.length; ang = math.atan2(d.y, d.x)
    cuts = sorted(holes); spans = []; u = 0.0
    for (u0, u1, hz0, hz1) in cuts:
        spans.append((u, u0, z0, z1)); spans.append((u0, u1, z0, hz0)); spans.append((u0, u1, hz1, z1)); u = u1
    spans.append((u, Lw, z0, z1))
    for i, (u0, u1, q0, q1) in enumerate(spans):
        if u1 - u0 < 0.005 or q1 - q0 < 0.005: continue
        c = a + d.normalized() * ((u0 + u1) / 2)
        box(f"{name}{i}", (c.x, c.y, (q0 + q1) / 2), (u1 - u0, th, q1 - q0), m, rot=(0, 0, ang))

def lamp_glass(loc, r, power, col=(1, 0.72, 0.4)):
    sphere("lampglass", loc, r, M["lampglow"], sub=3).visible_shadow = False
    return light("POINT", loc, power, col, r * 1.5)

# ------------------------------------------------------------------ world: golden hour turning to dusk
w = world((0.6, 0.4, 0.25), 1.0, sky=((1.0, 0.55, 0.26), (0.28, 0.36, 0.62)))
bg = w.node_tree.nodes["Background"]
for t, st in ((0, 1.1), (22, 1.0), (27, 0.75), (41.9, 0.6)): bg.inputs[1].default_value = st; bg.inputs[1].keyframe_insert("default_value", frame=F(t))
sun = light("SUN", (0, 0, 10), 4.0, (1.0, 0.68, 0.4), 1.5)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.35, -0.8, -0.45)).to_track_quat("-Z", "Y")
key_light(sun, ((0, 4.2), (22, 3.8), (27, 2.6), (41.9, 2.2)))
for t, c in ((0, (1.0, 0.72, 0.45)), (22, (1.0, 0.64, 0.36)), (28, (1.0, 0.5, 0.28))): sun.data.color = c; sun.data.keyframe_insert("color", frame=F(t))

# ------------------------------------------------------------------ house shell
H = 2.9
box("kfloor", (-0.25, 1.5, -0.02), (6.6, 7.0, 0.04), M["floor"])           # extends under the camera (front is open)
box("hfloor", (5.25, 1.0, -0.019), (4.5, 6.0, 0.04), M["hallfloor"])
box("ceil", (2.0, 2.5, H + 0.05), (11.2, 5.2, 0.1), M["ceiling"])
for x in (-2.6, -1.2, 0.2, 1.6):
    box("kbeam", (x, 2.5, H - 0.08), (0.16, 5.0, 0.16), M["beam"])
# kitchen back wall (window over the basin)
wall("kback", (-3.5, 5.0), (3.0, 5.0), 0, H, M["paper"], holes=[(2.0, 3.0, 1.15, 2.15)])
wall("kleft", (-3.5, 0.0), (-3.5, 5.0), 0, H, M["paper"])
# partition kitchen | hall with the doorway at y 1.0..2.1
wall("part", (3.0, 0.0), (3.0, 5.0), 0, H, M["paper"], th=0.16, holes=[(1.0, 2.1, 0, 2.2)])
box("partcap", (3.0, -0.005, H / 2), (0.18, 0.02, H), M["darkwood"])         # front edge of the cut wall (camera wipes past it)
wall("hback", (3.0, 3.0), (7.5, 3.0), 0, H, M["hallpaper"])
wall("hend", (7.5, 0.0), (7.5, 3.0), 0, H, M["brick"], th=0.2, holes=[(1.0, 2.1, 0, 2.2)])
box("hendcap", (7.5, -0.005, H / 2), (0.22, 0.02, H), M["darkwood"])
# wainscot + chair rail
for nm, a, b in (("wk", (-3.45, 4.93), (3.0, 4.93)), ("wl", (-3.43, 0.0), (-3.43, 4.93)), ("wh", (3.08, 2.93), (7.45, 2.93))):
    wall(nm, a, b, 0, 0.95, M["wainscot"], th=0.04)
    wall(nm + "r", a, b, 0.95, 1.0, M["darkwood"], th=0.07)
    wall(nm + "s", a, b, 0.0, 0.14, M["darkwood"], th=0.06)
# door frames + open doors
for x, swing in ((3.0, 1), (7.5, -1)):
    for y in (0.97, 2.13): box("jamb", (x, y, 1.1), (0.24, 0.07, 2.25), M["trim"])
    box("head", (x, 1.55, 2.24), (0.24, 1.23, 0.1), M["trim"])
dk = box("door1", (0, 0, 0), (1.0, 0.05, 2.15), M["paint"]); dk.location = (3.385, 2.525, 1.08); dk.rotation_euler = (0, 0, R(58))   # hinged on the hall side of the kitchen doorway
dk2 = box("door2", (0, 0, 0), (1.05, 0.05, 2.15), M["paint"]); dk2.location = (7.905, 2.51, 1.08); dk2.rotation_euler = (0, 0, R(55))   # back door swung out to the yard
box("step", (7.85, 1.55, 0.06), (0.6, 1.4, 0.12), M["stone"])
# window over the basin: frame, muntins, glass, curtains, sill plant
for z in (1.15, 2.15): box("wfr", (-1.0, 5.0, z), (1.06, 0.18, 0.06), M["trim"])
for x in (-1.5, -1.0, -0.5): box("wfv", (x, 5.0, 1.65), (0.05, 0.18, 1.0), M["trim"])
box("wfh", (-1.0, 5.0, 1.65), (1.0, 0.18, 0.04), M["trim"])
box("wglass", (-1.0, 5.02, 1.65), (1.0, 0.01, 1.0), M["glass"])
for x in (-1.62, -0.38):
    c = box("curtain", (x, 4.9, 1.7), (0.24, 0.04, 1.2), M["redcloth"]); c.modifiers.new("w", "WAVE").height = 0.02
box("rod", (-1.0, 4.88, 2.32), (1.4, 0.025, 0.025), M["brass"])
cyl("pot", (-1.3, 4.92, 1.24), 0.06, 0.1, M["brick"]); sphere("geranium", (-1.3, 4.92, 1.36), 0.09, pbr("gerr", (0.75, 0.08, 0.1), 0.6), sub=1)
cyl("pot2", (-0.7, 4.92, 1.24), 0.05, 0.09, M["brick"]); sphere("herb", (-0.7, 4.92, 1.34), 0.08, M["leaf"], sub=1)

# ------------------------------------------------------------------ the dry sink where the maid washes up
box("sinkcab", (-0.95, 4.72, 0.42), (1.3, 0.55, 0.84), M["wood"], bevel=0.01)
for x in (-1.3, -0.62): box("cabdoor", (x, 4.44, 0.4), (0.5, 0.02, 0.6), M["darkwood"], bevel=0.005); sphere("knob", (x + 0.18, 4.42, 0.45), 0.018, M["brass"], sub=1)
basin = cyl("basin", (-1.05, 4.7, 0.92), 0.34, 0.2, M["copper"], v=48, caps=False); basin.scale = (1.25, 0.8, 1)
cyl("basinbot", (-1.05, 4.7, 0.83), 0.33, 0.01, M["copper"], v=48).scale = (1.25, 0.8, 1)
wat = cyl("water", (-1.05, 4.7, 0.95), 0.33, 0.005, M["water"], v=48); wat.scale = (1.24, 0.79, 1)
for k in range(26):
    a = random.uniform(0, 6.28); rr = random.uniform(0.05, 0.3)
    sphere("sud", (-1.05 + math.cos(a) * rr * 1.2, 4.7 + math.sin(a) * rr * 0.75, 0.955), random.uniform(0.015, 0.04), M["suds"], sub=2)
for k in range(5): plate((-1.15 + k * 0.04, 4.72, 0.93 + k * 0.015), 0.11, (R(70), 0, R(10)))   # plates soaking
for k in range(7): plate((-0.25, 4.72, 0.86 + k * 0.016), 0.105)                                # dirty stack on the counter
box("tile_splash", (-0.95, 4.98, 1.0), (1.4, 0.02, 0.3), M["tile"])
pump = cyl("pump", (-1.55, 4.85, 1.05), 0.035, 0.42, M["iron"]); cyl("spout", (-1.47, 4.85, 1.2), 0.018, 0.2, M["iron"], rot=(0, R(70), 0))
box("pumph", (-1.6, 4.85, 1.32), (0.04, 0.025, 0.3), M["iron"], rot=(0, R(-35), 0))
box("soap", (-0.42, 4.6, 0.865), (0.09, 0.05, 0.03), pbr("soap", (0.85, 0.75, 0.5), 0.5))
box("towel", (-1.75, 4.45, 0.7), (0.05, 0.25, 0.4), M["cloth"])

# ------------------------------------------------------------------ china dresser (hutch) full of blue and white plates
DX = -2.7
box("dresserlow", (DX, 4.68, 0.45), (1.25, 0.6, 0.9), M["darkwood"], bevel=0.01)
box("dressertop", (DX, 4.66, 0.92), (1.32, 0.66, 0.04), M["darkwood"])
box("hutchback", (DX, 4.95, 1.6), (1.25, 0.04, 1.3), M["paint"])
for z in (1.0, 1.42, 1.84, 2.26): box("shelf", (DX, 4.82, z), (1.25, 0.3, 0.03), M["darkwood"])
for x in (DX - 0.62, DX + 0.62): box("hutchside", (x, 4.82, 1.62), (0.04, 0.3, 1.3), M["darkwood"])
box("crown", (DX, 4.8, 2.3), (1.4, 0.36, 0.08), M["darkwood"])
for zi, z in enumerate((1.02, 1.44, 1.86)):
    for k in range(6 if zi < 2 else 4):
        r = 0.13 if zi == 0 else 0.11
        plate((DX - 0.5 + k * (0.2 if zi < 2 else 0.3), 4.9, z + r + 0.01), r, (R(78), 0, 0))
for k in range(7): cup((DX - 0.5 + k * 0.16, 4.75, 0.97));
for k in range(5): o = cyl("saucer", (DX - 0.45 + k * 0.22, 4.62, 0.945), 0.07, 0.01, china(0.07))
for k in range(6): cup((DX - 0.45 + k * 0.18, 4.72, 2.3))

# ------------------------------------------------------------------ cast iron range with the fire showing
SX = 1.8
box("range", (SX, 4.62, 0.42), (1.25, 0.7, 0.84), M["iron"], bevel=0.01)
box("rangetop", (SX, 4.6, 0.86), (1.32, 0.76, 0.04), M["iron"])
box("ovendoor", (SX + 0.25, 4.26, 0.45), (0.5, 0.03, 0.45), M["iron"], bevel=0.01)
box("firebox", (SX - 0.35, 4.26, 0.45), (0.32, 0.02, 0.2), M["fire"])
for k in range(4): box("grate", (SX - 0.47 + k * 0.08, 4.245, 0.45), (0.015, 0.01, 0.22), M["iron"])
fl = light("POINT", (SX - 0.35, 4.05, 0.45), 60, (1.0, 0.42, 0.12), 0.15)
key_light(fl, [(t, 60 + 25 * math.sin(t * 13) + 15 * math.sin(t * 7.3)) for t in [i / 6 for i in range(0, 6 * 42)]])
cyl("pipe", (SX + 0.3, 4.85, 1.9), 0.08, 2.1, M["iron"])
k1 = sphere("kettle", (SX - 0.3, 4.55, 0.98), 0.14, M["copper"], sub=3); k1.scale = (1, 1, 0.75)
cyl("kspout", (SX - 0.45, 4.55, 1.02), 0.02, 0.16, M["copper"], rot=(0, R(-55), 0))
cyl("stockpot", (SX + 0.25, 4.6, 1.0), 0.16, 0.24, M["tin"])
for k in range(4): smoke((SX + 0.25, 4.6, 1.2 + k * 0.15), 0.25, (0.95, 0.95, 0.95), 0.25, drift=(0.02, 0, 0.12), spin=0.3)
box("splash2", (SX, 4.98, 1.25), (1.3, 0.02, 0.8), M["tile"])
# hanging copper pans on a rail
box("panrail", (SX, 4.9, 1.95), (1.3, 0.03, 0.03), M["iron"])
for k, rr in enumerate((0.11, 0.14, 0.09, 0.12)):
    cyl("pan", (SX - 0.45 + k * 0.3, 4.92, 1.72), rr, 0.02, M["copper"], rot=(R(90), 0, 0), v=32)
    box("panh", (SX - 0.45 + k * 0.3, 4.92, 1.86), (0.02, 0.01, 0.16), M["copper"])

# ------------------------------------------------------------------ table, chairs, hanging lamp, left wall shelves, clock
box("table", (0.6, 2.95, 0.74), (1.3, 0.85, 0.05), M["wood"], bevel=0.01)
box("tcloth", (0.6, 2.95, 0.77), (0.9, 0.9, 0.01), M["cloth"])
for x in (0.0, 1.2):
    for y in (2.6, 3.3): box("tleg", (x, y, 0.36), (0.06, 0.06, 0.72), M["wood"])
cyl("teapot", (0.4, 3.05, 0.86), 0.08, 0.14, china(0.08)); sphere("tplid", (0.4, 3.05, 0.94), 0.04, china(0.04))
for k in range(3): plate((0.75 + k * 0.05, 2.95, 0.79 + k * 0.014), 0.12)
cyl("vase", (0.95, 3.2, 0.86), 0.05, 0.16, M["jar"])
for k in range(5): sphere("flower", (0.95 + random.uniform(-0.06, 0.06), 3.2 + random.uniform(-0.05, 0.05), 1.0 + random.uniform(0, 0.06)), 0.035, pbr(f"fl{k}", random.choice([(0.9, 0.85, 0.2), (0.85, 0.3, 0.4), (0.95, 0.95, 0.9)]), 0.6), sub=1)
def chair(x, y, ry):
    o = []
    o.append(box("seat", (x, y, 0.46), (0.42, 0.42, 0.04), M["wood"]))
    for dx in (-0.18, 0.18):
        for dy in (-0.18, 0.18): o.append(box("cleg", (x + dx, y + dy, 0.23), (0.035, 0.035, 0.46), M["wood"]))
    o.append(box("cback", (x, y + 0.2, 0.78), (0.42, 0.03, 0.6), M["wood"]))
    for ob in o:
        ob.rotation_euler.z = ry
chair(0.2, 3.6, 0); chair(1.05, 3.6, 0.1)
cyl("lampchain", (0.6, 2.95, 2.6), 0.008, 0.6, M["brass"])
cyl("lampshade", (0.6, 2.95, 2.25), 0.18, 0.1, M["brass"], caps=False)
lamp_glass((0.6, 2.95, 2.17), 0.07, 40)
for z in (1.3, 1.75):
    box("lshelf", (-3.3, 2.6, z), (0.3, 1.6, 0.03), M["darkwood"])
    for k in range(6):
        cyl("jar", (-3.28, 1.95 + k * 0.26, z + 0.11), 0.06, 0.2, M["jar"]); cyl("jarfill", (-3.28, 1.95 + k * 0.26, z + 0.07), 0.055, 0.11, M["flour"] if k % 2 else pbr(f"jam{k}", (0.4, 0.05, 0.08), 0.3))
cyl("clock", (-3.44, 3.9, 2.1), 0.2, 0.05, M["darkwood"], rot=(0, R(90), 0)); cyl("clockface", (-3.41, 3.9, 2.1), 0.16, 0.01, M["trim"], rot=(0, R(90), 0))
box("clockhand2", (-3.4, 3.93, 2.1), (0.01, 0.08, 0.012), M["black"])
hp = bpy.data.objects.new("clockpivot", None); bpy.context.scene.collection.objects.link(hp); hp.location = (-3.4, 3.9, 2.1)
hand = box("clockhand", (0, 0, 0.06), (0.01, 0.012, 0.12), M["black"]); hand.parent = hp      # second hand that ticks once a second
for sec in range(0, 44):
    for tt, a in ((sec - 0.06, sec), (sec, sec + 1)):
        if tt >= 0: hp.rotation_euler = (-a * 6.283 / 60, 0, 0); hp.keyframe_insert("rotation_euler", frame=max(1, F(tt)))
box("krug", (0.6, 2.4, 0.004), (2.2, 1.4, 0.008), M["rug"])
box("broom", (2.75, 4.7, 0.7), (0.03, 0.03, 1.4), M["wood"], rot=(R(8), 0, 0))
box("coalbox", (2.6, 4.4, 0.2), (0.4, 0.35, 0.4), M["darkwood"])
# fill light in the kitchen (warm bounce from the window)
light("AREA", (-0.5, 2.0, 2.7), 120, (1.0, 0.85, 0.7), 2.5, rot=(0, 0, 0))

# ------------------------------------------------------------------ hall: the portrait with black mourning crepe, the bills
PX = 5.0
box("pframe", (PX, 2.93, 1.68), (0.66, 0.05, 0.82), M["gold"], bevel=0.02)
pimg = bpy.data.images.load("/home/user/cj/char/portrait.png") if os.path.exists("/home/user/cj/char/portrait.png") else None
pm = pbr("portraitmat", (0.45, 0.33, 0.2), 0.55)
if pimg:
    n = pm.node_tree.nodes; tx = n.new("ShaderNodeTexImage"); tx.image = pimg; pm.node_tree.links.new(tx.outputs[0], n["Principled BSDF"].inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(PX, 2.9, 1.68), rotation=(R(90), 0, 0)); pp = bpy.context.active_object; pp.scale = (0.54, 0.7, 1); pp.data.materials.append(pm)
box("crepe1", (PX - 0.2, 2.88, 2.0), (0.38, 0.02, 0.08), M["black"], rot=(0, R(-40), 0))
box("crepe2", (PX + 0.2, 2.88, 2.0), (0.38, 0.02, 0.08), M["black"], rot=(0, R(40), 0))
sphere("crepebow", (PX, 2.86, 2.1), 0.06, M["black"], sub=2).scale = (1.6, 0.5, 1)
box("console", (PX, 2.78, 0.82), (0.8, 0.36, 0.04), M["darkwood"])
for x in (PX - 0.36, PX + 0.36): box("cleg", (x, 2.78, 0.4), (0.04, 0.04, 0.8), M["darkwood"])
for x in (PX - 0.25, PX + 0.25):
    cyl("candlestick", (x, 2.78, 0.9), 0.03, 0.12, M["brass"]); cyl("candle", (x, 2.78, 1.05), 0.016, 0.2, M["trim"])
    sphere("flame", (x, 2.78, 1.17), 0.012, M["candle"], sub=1).scale = (1, 1, 1.8); light("POINT", (x, 2.7, 1.2), 3, (1.0, 0.6, 0.25), 0.02)
cyl("vaseh", (PX, 2.8, 0.95), 0.05, 0.22, M["black"])
for k in range(4): sphere("lily", (PX + random.uniform(-0.07, 0.07), 2.8, 1.1 + random.uniform(0, 0.1)), 0.035, M["trim"], sub=1)
# hall table with the pile of bills
TX = 6.25
box("htable", (TX, 2.72, 0.8), (0.9, 0.45, 0.04), M["wood"], bevel=0.01)
for x in (TX - 0.4, TX + 0.4): box("htleg", (x, 2.72, 0.39), (0.04, 0.04, 0.78), M["wood"])
for k in range(14):
    e = box("bill", (TX - 0.15 + random.uniform(-0.12, 0.12), 2.7 + random.uniform(-0.08, 0.08), 0.83 + k * 0.007), (0.22, 0.12, 0.005), M["paper_env"], rot=(0, 0, random.uniform(-0.4, 0.4)))
    if k % 3 == 0: sphere("seal", (e.location.x, e.location.y, e.location.z + 0.004), 0.012, M["redseal"], sub=1).scale = (1, 1, 0.3)
box("ledger", (TX + 0.25, 2.72, 0.84), (0.22, 0.3, 0.04), pbr("ledger", (0.25, 0.08, 0.06), 0.5))
lamp_glass((TX + 0.3, 2.78, 1.15), 0.06, 15)
cyl("lampbase", (TX + 0.3, 2.78, 0.95), 0.06, 0.25, M["brass"])
box("hrug", (5.25, 1.7, 0.004), (4.2, 1.1, 0.008), M["rug"])
for x in (4.0, 6.9):   # gas sconces
    box("sconce", (x, 2.93, 1.85), (0.06, 0.08, 0.15), M["brass"]); lamp_glass((x, 2.82, 1.95), 0.05, 12)
box("hatstand", (7.2, 2.6, 0.9), (0.04, 0.04, 1.8), M["darkwood"]); sphere("hat", (7.2, 2.6, 1.82), 0.13, M["black"], sub=2).scale = (1, 1, 0.5)
box("frame2", (3.7, 2.95, 1.6), (0.35, 0.03, 0.45), M["gold"]); box("frame2i", (3.7, 2.93, 1.6), (0.28, 0.01, 0.38), pbr("landscape", (0.35, 0.42, 0.3), 0.6))

# ------------------------------------------------------------------ back yard at golden hour
box("ground", (12, 6, -0.03), (60, 50, 0.04), M["grass"])
for k in range(9):                                                      # stepping stones from the back door to the shed
    o = cyl("stone", (8.1 + k * 0.32, 1.55 + random.uniform(-0.08, 0.08), 0.0), random.uniform(0.12, 0.16), 0.03, M["stone"], v=10); o.scale = (1, 0.75, 1)
box("pathdirt", (9.0, 1.55, -0.008), (3.2, 0.9, 0.01), M["dirt"])
for x in [6.5 + i * 0.22 for i in range(60)]:                         # picket fence
    box("picket", (x, 6.5, 0.55), (0.08, 0.03, 1.1), M["fence"])
for z in (0.3, 0.85): box("rail", (13.0, 6.52, z), (13.2, 0.04, 0.06), M["fence"])
def tree(x, y, h, r):
    cyl("trunk", (x, y, h / 2), 0.12 * h / 4, h, M["bark"], v=12)
    for k in range(6):
        sphere("canopy", (x + random.uniform(-r, r) * 0.6, y + random.uniform(-r, r) * 0.6, h + random.uniform(-0.3, 0.6) * r), r * random.uniform(0.6, 0.9), M["leaf"], sub=2)
tree(8.6, 8.0, 4.0, 1.4); tree(15.8, 8.6, 5.0, 1.8); tree(18.5, 4.0, 4.2, 1.5); tree(5.5, 9.5, 3.5, 1.2)
for x, y in ((8.2, 4.4), (10.2, 5.6)): cyl("cpost", (x, y, 1.0), 0.04, 2.0, M["wood"])
bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); ln = bpy.context.active_object
ln.data.splines[0].bezier_points[0].co = (8.2, 4.4, 1.9); ln.data.splines[0].bezier_points[1].co = (10.2, 5.6, 1.9)
for p in ln.data.splines[0].bezier_points: p.handle_left_type = p.handle_right_type = "AUTO"
ln.data.bevel_depth = 0.004; ln.data.materials.append(M["cloth"])
for k, col in enumerate(((0.93, 0.92, 0.88), (0.72, 0.8, 0.9), (0.93, 0.92, 0.88))):
    u = 0.2 + k * 0.3; x, y = 8.2 + 2.0 * u, 4.4 + 1.2 * u
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 1.55), rotation=(R(90), 0, math.atan2(1.2, 2.0)))
    sh = bpy.context.active_object; sh.scale = (0.5, 0.65, 1); bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=8); bpy.ops.object.mode_set(mode="OBJECT")
    wv = sh.modifiers.new("w", "WAVE"); wv.height = 0.05; wv.width = 0.4; wv.speed = 0.02; wv.use_normal = True
    sh.data.materials.append(pbr(f"sheet{k}", col, 0.85, **{"Subsurface Weight": 0.2}))
cyl("ypump", (9.2, 3.6, 0.45), 0.06, 0.9, M["iron"]); cyl("ytrough", (9.45, 3.6, 0.2), 0.25, 0.3, M["wood"], rot=(R(90), 0, 0), v=16)
cyl("barrel", (10.0, 0.35, 0.4), 0.28, 0.8, M["wood"], v=20)
for z in (0.15, 0.65): cyl("hoop", (10.0, 0.35, z), 0.285, 0.04, M["iron"], v=20, caps=False)
# distant town: rooftops, a church steeple, lit windows
for k in range(14):
    x = -2 + k * 2.6 + random.uniform(-0.5, 0.5); y = 22 + random.uniform(-2, 4); h = random.uniform(3, 6)
    box("town", (x, y, h / 2), (2.0, 1.6, h), M["brick"])
    for j in range(3): box("twin", (x + random.uniform(-0.6, 0.6), y - 0.81, random.uniform(1, h - 0.8)), (0.3, 0.02, 0.4), M["window_lit"])
box("church", (14, 28, 5), (3, 3, 10), M["stone"]); cyl("spire", (14, 28, 12.5), 1.2, 5, M["roof"], v=4)
motes((10.8, 2.6, 1.3), (3.0, 2.2, 0.8), n=28, col=(1, 0.85, 0.5), es=2.5, r=0.006)   # dust and midges in the low sun

# ------------------------------------------------------------------ George's shed: open front, doorway on the left wall
SX0, SX1, SY = 10.5, 15.0, 4.0
box("shedfloor", (12.75, 2.0, 0.0), (4.5, 4.0, 0.03), M["wood"])
wall("shedleft", (SX0, 0.0), (SX0, SY), 0, 2.6, M["shedwall"], th=0.08, holes=[(1.0, 2.1, 0, 2.15)])
box("shedleftcap", (SX0, -0.01, 1.3), (0.1, 0.02, 2.6), M["darkwood"])
wall("shedright", (SX1, 0.0), (SX1, SY), 0, 2.6, M["shedwall"], th=0.08)
wall("shedback", (SX0, SY), (SX1, SY), 0, 2.6, M["shedwall"], th=0.08, holes=[(3.2, 4.0, 1.2, 1.9)])
box("shedwin", (SX0 + 3.6, SY, 1.55), (0.8, 0.02, 0.7), M["glass"])
r1 = box("shedroof", (12.75, 2.0, 2.75), (4.9, 4.6, 0.08), M["roof"], rot=(R(-8), 0, 0))
for x in (SX0 + 0.05, 12.75, SX1 - 0.05): box("rafter", (x, 2.0, 2.62), (0.1, 4.4, 0.12), M["darkwood"], rot=(R(-8), 0, 0))
for x, a in ((SX0 + 0.05, R(-110)), (SX1 - 0.05, R(110))):     # barn doors swung open
    d = box("barndoor", (0, 0, 0), (0.06, 1.2, 2.4), M["shedwall"])   # box() bakes its location into the mesh, so build at the origin and place it
    d.location = (x + (-0.55 if x < 12 else 0.55), -0.55, 1.2); d.rotation_euler.z = R(-50) if x < 12 else R(50)
# workbench along the back wall: plates, cups, saucers being measured, tools, wire
box("bench", (11.6, 3.55, 0.85), (1.9, 0.75, 0.06), M["wood"], bevel=0.01)
for x in (10.75, 12.45):
    for y in (3.25, 3.85): box("bleg", (x, y, 0.42), (0.07, 0.07, 0.84), M["wood"])
box("benchshelf", (11.6, 3.55, 0.2), (1.8, 0.7, 0.03), M["wood"])
for k in range(6): plate((11.0 + k * 0.03, 3.55, 0.89 + k * 0.014), 0.12)
for k in range(4): cup((11.45 + k * 0.12, 3.75, 0.91))
for k in range(3): cyl("saucer", (11.9 + k * 0.16, 3.4, 0.885), 0.07, 0.01, china(0.07))
plate((11.55, 3.35, 0.885), 0.12)
box("ruler", (11.55, 3.35, 0.9), (0.3, 0.03, 0.004), pbr("rulerm", (0.85, 0.72, 0.3), 0.5))
for k in range(4): bpy.ops.mesh.primitive_torus_add(location=(12.2, 3.75 - k * 0.04, 0.89 + k * 0.01), major_radius=0.1, minor_radius=0.004); bpy.context.active_object.data.materials.append(M["wire"])
box("pliers", (12.25, 3.35, 0.89), (0.18, 0.03, 0.02), M["iron"], rot=(0, 0, 0.4)); box("hammer", (10.9, 3.3, 0.9), (0.28, 0.03, 0.03), M["wood"], rot=(0, 0, -0.3))
box("vise", (12.4, 3.25, 0.95), (0.12, 0.12, 0.12), M["iron"])
box("paper", (11.2, 3.3, 0.885), (0.3, 0.22, 0.002), M["paper_env"], rot=(0, 0, 0.15))
for k in range(5): box("sketch", (11.12 + k * 0.04, 3.3, 0.887), (0.02, 0.16, 0.001), pbr(f"ink{k}", (0.1, 0.1, 0.2), 0.6), rot=(0, 0, 0.15))
# pegboard with tools + hanging wire racks (the plate compartments she bent)
box("pegboard", (11.6, 3.95, 1.55), (1.9, 0.03, 0.9), M["darkwood"])
for k in range(6):
    x = 10.85 + k * 0.3
    box("tool", (x, 3.92, 1.5 + random.uniform(-0.1, 0.2)), (0.04, 0.02, random.uniform(0.2, 0.35)), random.choice([M["iron"], M["wood"]]))
def rack(loc, rot=0, w=0.5, h=0.32, slots=5):
    g = bpy.data.objects.new("rack", None); bpy.context.scene.collection.objects.link(g); g.location = loc; g.rotation_euler.z = rot
    parts = []
    for zz in (0, h): parts.append(box("rk", (0, 0, zz), (w, 0.005, 0.005), M["wire"]))
    for k in range(slots + 1): parts.append(box("rk", (-w / 2 + k * w / slots, 0, h / 2), (0.005, 0.005, h), M["wire"]))
    for p in parts: p.parent = g
    return g
for k in range(3): rack((13.6 + k * 0.45, 3.93, 1.75), 0)
for k in range(2): rack((14.93, 1.2 + k * 0.7, 1.65), R(90))
lant = cyl("lantern", (12.2, 2.3, 2.15), 0.07, 0.18, M["glass"]); cyl("lanterncap", (12.2, 2.3, 2.27), 0.08, 0.04, M["iron"])
sphere("lflame", (12.2, 2.3, 2.15), 0.03, M["candle"], sub=2)
ll = light("POINT", (12.2, 2.3, 2.12), 140, (1.0, 0.62, 0.3), 0.08)
key_light(ll, [(t, 140 + 12 * math.sin(t * 9) + 8 * math.sin(t * 23)) for t in [i / 5 for i in range(0, 5 * 42)]])
light("AREA", (12.7, 0.6, 2.4), 90, (1.0, 0.75, 0.5), 2.0, rot=(R(60), 0, 0))
box("crate", (14.5, 3.5, 0.25), (0.5, 0.45, 0.5), M["wood"]); box("crate2", (14.55, 3.45, 0.7), (0.4, 0.35, 0.4), M["wood"], rot=(0, 0, 0.2))
cyl("coal", (14.6, 0.8, 0.25), 0.25, 0.5, M["iron"], v=16)

# ------------------------------------------------------------------ THE MACHINE: copper boiler, wire wheel with plates, hand crank
MX, MY = MACHINE_A.x, MACHINE_A.y
box("mstand", (MX, MY, 0.42), (0.95, 0.95, 0.06), M["wood"])
for dx in (-0.42, 0.42):
    for dy in (-0.42, 0.42): box("mleg", (MX + dx, MY + dy, 0.2), (0.07, 0.07, 0.4), M["wood"])
tub = cyl("tub", (MX, MY, 0.72), 0.43, 0.56, M["copper"], v=64, caps=False)
sol = tub.modifiers.new("t", "SOLIDIFY"); sol.thickness = 0.015
cyl("tubbot", (MX, MY, 0.46), 0.43, 0.02, M["copper"], v=64)
for z in (0.5, 0.72, 0.99):
    bpy.ops.mesh.primitive_torus_add(location=(MX, MY, z), major_radius=0.44, minor_radius=0.012, major_segments=64); bpy.context.active_object.data.materials.append(M["brass"])
for k in range(12):
    a = k / 12 * 6.283; sphere("rivet", (MX + math.cos(a) * 0.442, MY + math.sin(a) * 0.442, 0.6), 0.01, M["brass"], sub=1)
# water inside
cyl("tubwater", (MX, MY, 0.62), 0.41, 0.005, M["water"], v=48)
# the wheel: a horizontal ring of wire compartments holding plates on edge, turns on a centre post
wheel = bpy.data.objects.new("wheel", None); bpy.context.scene.collection.objects.link(wheel); wheel.location = (MX, MY, 0.7)
parts = [cyl("hub", (0, 0, 0.05), 0.04, 0.22, M["iron"])]
for z in (-0.02, 0.18):
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, z), major_radius=0.34, minor_radius=0.006, major_segments=48); o = bpy.context.active_object; o.data.materials.append(M["wire"]); parts.append(o)
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, z), major_radius=0.14, minor_radius=0.006, major_segments=32); o = bpy.context.active_object; o.data.materials.append(M["wire"]); parts.append(o)
NP = 12
for k in range(NP):
    a = k / NP * 6.283
    parts.append(box("spoke", (math.cos(a) * 0.24, math.sin(a) * 0.24, -0.02), (0.2, 0.006, 0.006), M["wire"], rot=(0, 0, a)))
    parts.append(box("slot", (math.cos(a + 0.13) * 0.34, math.sin(a + 0.13) * 0.34, 0.08), (0.006, 0.006, 0.2), M["wire"]))
    p = plate((math.cos(a) * 0.24, math.sin(a) * 0.24, 0.1), 0.11, (R(90), 0, a), name="wplate"); parts.append(p)
for p in parts: p.parent = wheel
# hand crank on the right: gear housing, axle, arm, handle
box("gearbox", (MX + 0.5, MY, 0.8), (0.1, 0.22, 0.22), M["iron"], bevel=0.01)
crank = bpy.data.objects.new("crank", None); bpy.context.scene.collection.objects.link(crank); crank.location = (MX + 0.57, MY, 0.8)
cp = [cyl("axle", (0.02, 0, 0), 0.02, 0.08, M["iron"], rot=(0, R(90), 0)), box("arm", (0.05, 0, -0.1), (0.03, 0.04, 0.22), M["iron"]),
      cyl("handle", (0.11, 0, -0.2), 0.022, 0.12, M["wood"], rot=(0, R(90), 0))]
for p in cp: p.parent = crank
crank.rotation_mode = "XYZ"
# boiler with its firebox, pipe into the tub
cyl("boiler", (MX - 0.75, MY + 0.75, 0.45), 0.2, 0.9, M["copper"], v=32); sphere("bdome", (MX - 0.75, MY + 0.75, 0.9), 0.2, M["copper"], sub=3).scale = (1, 1, 0.5)
box("bfire", (MX - 0.75, MY + 0.55, 0.15), (0.16, 0.02, 0.1), M["fire"])
light("POINT", (MX - 0.75, MY + 0.45, 0.15), 25, (1.0, 0.4, 0.12), 0.1)
cyl("bpipe", (MX - 0.42, MY + 0.42, 0.52), 0.025, 0.55, M["copper"], rot=(0, R(90), R(-45)))
cyl("gauge", (MX - 0.75, MY + 0.55, 0.7), 0.05, 0.02, M["brass"], rot=(R(90), 0, 0))
cyl("bucket", (MX - 0.7, MY - 0.5, 0.15), 0.14, 0.3, M["tin"])
for k in range(4): plate((MX + 0.7, MY - 0.55, 0.02 + k * 0.016), 0.11)

# crank + wheel animation: still, then George turns it from 33.9 s (eases up), keeps going to the end of the scene
def turns(t):          # crank revolutions at time t
    if t < 33.9: return 0.0
    u = t - 33.9; return 1.15 * (u - 0.5 * (1 - math.exp(-u / 0.5)) * 1.0) if u > 0 else 0.0
for i in range(F(33.0), F(T1) + 1, 2):
    t = (i - 1) / FPS; rv = turns(t)
    crank.rotation_euler.x = -rv * 6.283; crank.keyframe_insert("rotation_euler", frame=i)
    wheel.rotation_euler.z = rv * 6.283 * 0.9; wheel.keyframe_insert("rotation_euler", frame=i)
for o in (crank, wheel):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
# hot soapy water squirting up from below while it turns, and steam
dm = pbr("drop", (0.85, 0.9, 0.95), 0.05, **{"Transmission Weight": 0.7, "Emission Color": (1, 0.85, 0.65, 1), "Emission Strength": 0.4})
t = 34.3
while t < 40.7:
    for j in range(3):
        a = random.uniform(0, 6.283); r = random.uniform(0.05, 0.36)
        o = sphere("drop", (MX, MY, 0.6), random.uniform(0.006, 0.012), dm, sub=1); o.visible_shadow = False
        ballistic(o, t + j * 0.02, (MX + math.cos(a) * r, MY + math.sin(a) * r, 0.62), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), random.uniform(2.2, 3.4)), random.uniform(0.35, 0.6))
    t += 0.09
steam_m = [smoke_mat(f"steam{k}", (0.95, 0.95, 0.96), 0.55, (1, 0.9, 0.8), 0.25) for k in range(4)]
for k in range(16):
    smoke((MX + random.uniform(-0.25, 0.25), MY + random.uniform(-0.25, 0.25), 1.05 + random.uniform(0, 0.4)), random.uniform(0.35, 0.6), drift=(random.uniform(-0.05, 0.05), random.uniform(-0.08, 0.02), 0.35),
          grow=0.25, t_on=34.6 + k * 0.3, mats=steam_m[k % 4])
for k in range(14):   # the big burst that swallows the camera
    smoke((MX + random.uniform(-0.3, 0.3), MY - 0.1 + random.uniform(-0.3, 0.2), 1.05 + random.uniform(0, 0.3)), random.uniform(0.6, 0.9), drift=(0, -0.35, 0.45), grow=0.6, t_on=40.3 + k * 0.08, mats=steam_m[k % 4])

# ------------------------------------------------------------------ the plate that slips: falls from the maid's hands and shatters
fp = plate((-0.62, 3.9, 0.95), 0.11, name="fallplate")
key_vis(fp, 3.72, 4.27)
for i, (tt, loc, rot) in enumerate(((3.72, (-0.62, 3.9, 0.95), (R(60), 0, 0)), (3.9, (-0.65, 3.78, 0.76), (R(110), R(20), 0)), (4.1, (-0.7, 3.58, 0.39), (R(190), R(40), R(10))), (4.26, (-0.74, 3.42, 0.03), (R(268), R(55), R(15))))):
    fp.location = loc; fp.rotation_euler = rot; fp.keyframe_insert("location", frame=F(tt)); fp.keyframe_insert("rotation_euler", frame=F(tt))
for fc in fp.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "QUAD"; kp.easing = "EASE_IN"
shard_m = china(0.11)
for k in range(16):
    sz = random.uniform(0.02, 0.06); o = box("shard", (0, 0, 0), (sz, sz * 0.7, 0.008), shard_m)
    a = random.uniform(0, 6.283); v = random.uniform(0.6, 1.6)
    p0 = Vector((-0.74, 3.42, 0.03)); p1 = p0 + Vector((math.cos(a) * v * 0.35, math.sin(a) * v * 0.25, 0))
    o.hide_render = True; o.keyframe_insert("hide_render", frame=F(4.27) - 1); o.hide_render = False; o.keyframe_insert("hide_render", frame=F(4.27))
    o.location = p0; o.keyframe_insert("location", frame=F(4.27)); o.location = p0.lerp(p1, 0.7) + Vector((0, 0, 0.08)); o.keyframe_insert("location", frame=F(4.42))
    o.location = p1; o.rotation_euler = (0, 0, random.uniform(0, 6)); o.keyframe_insert("location", frame=F(4.7)); o.keyframe_insert("rotation_euler", frame=F(4.7))
    o.rotation_euler = (random.uniform(0, 6), random.uniform(0, 6), 0); o.keyframe_insert("rotation_euler", frame=F(4.27))
sparks((-0.74, 3.42, 0.05), 4.27, n=8, spread=1.2, up=1.2, life=0.25, col=(1, 0.95, 0.85), es=8)

# ------------------------------------------------------------------ life along the way: dust in the light, hens, birds, flowers, moths
motes((-0.9, 4.1, 1.6), (0.7, 0.6, 0.6), n=30, col=(1, 0.88, 0.6), es=2.0, r=0.004, drift=0.1)        # dust in the window light
motes((12.6, 2.0, 1.3), (1.6, 1.4, 0.9), n=40, col=(1, 0.8, 0.5), es=1.8, r=0.004, drift=0.12)        # sawdust in the shed
motes((12.2, 2.3, 2.0), (0.3, 0.3, 0.22), n=6, col=(1, 0.93, 0.8), es=1.2, r=0.011, drift=0.22)       # moths round the lantern
for k, (x, y, hd) in enumerate(((8.7, 2.9, 0.4), (9.6, 4.6, 2.6), (7.7, 4.3, -1.2))):
    chicken((x, y, 0.0), hd, seed=k, col=((0.92, 0.88, 0.8), (0.55, 0.3, 0.14), (0.85, 0.82, 0.76))[k])
birds((13.0, 9.0, 7.0), n=5, radius=5.0, spread=1.2, speed=3.0, span=0.5, seed=1)
fm = [pbr(f"flw{k}", c, 0.6) for k, c in enumerate(((0.85, 0.15, 0.2), (0.95, 0.8, 0.2), (0.75, 0.4, 0.8), (0.95, 0.95, 0.9)))]
for k in range(70):                                                    # flower bed along the fence
    x = 6.6 + k * 0.17 + random.uniform(-0.05, 0.05); y = 6.25 + random.uniform(-0.12, 0.1)
    cyl("stem", (x, y, 0.15), 0.006, 0.3, M["leaf"], v=5); sphere("bloom", (x, y, 0.3 + random.uniform(-0.04, 0.06)), random.uniform(0.03, 0.05), random.choice(fm), sub=1)
    if k % 3 == 0: sphere("bush", (x, y + 0.08, 0.1), random.uniform(0.1, 0.16), M["leaf"], sub=1)

# ------------------------------------------------------------------ characters (cards)
CS = {"jo": 0.95, "maid": 0.9, "george": 1.0}
c_jo = card("jo_A", path=JO_A, scale=CS["jo"], t0=T0, t1=T1)
c_maid = card("maid_A", path=MAID_A, scale=CS["maid"], t0=T0, t1=20.0)
c_geo = card("george_A", path=GEORGE_A, scale=CS["george"], t0=24.0, t1=T1)
card_emis(c_jo, ((0, 0.5), (23.5, 0.5), (26.0, 0.62), (28.0, 0.55)))

# ------------------------------------------------------------------ the one-take camera
cam, E = camera()
K = [
    (0.0, (-0.45, 2.4, 1.35), (-0.52, 3.95, 1.15), (-0.5, 3.92, 1.1), 26, 2.0, 0),
    (2.4, (-0.45, 2.62, 1.3), (-0.52, 3.95, 1.1), (-0.58, 3.9, 1.0), 27, 2.0, 0),
    (3.75, (-0.55, 2.75, 1.2), (-0.62, 3.85, 0.95), (-0.62, 3.88, 0.92), 28, 2.4, 1),
    (4.2, (-0.55, 2.7, 0.8), (-0.75, 3.42, 0.12), (-0.74, 3.42, 0.05), 32, 2.8, -2),
    (4.62, (0.15, 1.15, 1.35), (2.2, 1.75, 1.35), (2.4, 1.6, 1.3), 34, 2.8, -5),
    (5.4, (0.2, 0.4, 1.4), (1.6, 1.85, 1.35), (1.3, 1.85, 1.4), 36, 2.6, -1),
    (6.6, (0.05, 0.3, 1.35), (1.15, 2.3, 1.15), (1.3, 1.85, 1.3), 34, 3.0, 0),
    (7.4, (-0.75, 0.95, 1.25), (-0.4, 3.8, 0.82), (-0.3, 3.95, 0.85), 34, 2.8, 0),
    (8.9, (-0.85, 1.35, 1.15), (-0.35, 3.85, 0.8), (-0.3, 3.95, 0.85), 36, 2.6, 0),
    (9.7, (-0.3, 1.1, 1.4), (0.6, 2.3, 1.2), (1.1, 2.0, 1.3), 34, 2.8, 0),
    (11.4, (-1.4, 1.35, 1.45), (-2.1, 3.65, 1.25), (-1.95, 3.55, 1.3), 32, 2.6, 0),
    (12.7, (-1.75, 2.15, 1.42), (-1.98, 3.6, 1.32), (-1.95, 3.55, 1.35), 34, 2.2, 0),
    (13.5, (-1.65, 2.05, 1.45), (-1.85, 3.45, 1.35), (-1.95, 3.55, 1.4), 40, 2.2, 0),
    (15.3, (0.4, 0.15, 1.45), (0.0, 1.95, 1.3), (-0.2, 2.0, 1.35), 34, 2.8, 0),
    (17.0, (3.0, -0.35, 1.5), (3.3, 1.8, 1.35), (3.1, 1.6, 1.4), 32, 3.0, 0),
    (18.5, (4.2, 0.55, 1.5), (4.6, 2.6, 1.55), (4.3, 2.2, 1.45), 34, 2.6, 0),
    (20.4, (4.45, 1.05, 1.58), (4.9, 2.9, 1.72), (4.98, 2.9, 1.7), 38, 2.4, 0),
    (21.6, (5.45, 0.65, 1.5), (5.95, 2.4, 1.3), (5.9, 2.2, 1.35), 32, 2.6, 0),
    (23.4, (5.65, 0.75, 1.42), (6.05, 2.55, 1.15), (5.95, 2.3, 1.25), 30, 2.4, 0),
    (25.0, (7.3, -0.45, 1.5), (7.7, 1.6, 1.2), (7.6, 1.55, 1.2), 32, 3.2, 0),
    (26.5, (9.0, -1.7, 3.1), (9.3, 1.7, 0.6), (9.4, 1.55, 0.8), 30, 4.0, -3),
    (27.9, (10.85, -0.85, 2.0), (11.35, 2.3, 1.0), (11.3, 2.5, 1.0), 32, 3.2, 0),
    (29.6, (11.35, 0.95, 1.5), (11.65, 3.05, 1.02), (11.55, 2.9, 1.1), 36, 2.6, 0),
    (30.95, (11.45, 0.85, 1.5), (11.75, 3.0, 1.15), (11.55, 2.9, 1.2), 36, 2.6, 0),
    (31.4, (12.4, 0.6, 1.5), (13.9, 2.3, 1.35), (13.95, 2.3, 1.4), 35, 2.8, 3),
    (32.7, (12.55, 0.4, 1.45), (13.25, 2.3, 1.2), (12.6, 2.1, 1.3), 30, 3.2, 0),
    (34.0, (12.8, 0.95, 1.7), (13.1, 2.45, 0.85), (13.1, 2.45, 0.8), 30, 3.0, 0),
    (36.6, (13.0, 1.75, 1.75), (13.1, 2.48, 0.78), (13.1, 2.45, 0.8), 28, 3.2, 0),
    (38.3, (12.55, 0.95, 1.45), (12.56, 2.1, 1.45), (12.55, 2.1, 1.5), 30, 2.4, 0),
    (40.4, (12.6, 1.15, 1.5), (12.57, 2.1, 1.5), (12.55, 2.1, 1.5), 32, 2.4, 0),
    (41.0, (12.95, 1.9, 1.32), (13.1, 2.4, 1.1), (13.1, 2.4, 1.1), 34, 3.0, 0),
    (41.9, (13.08, 2.25, 1.15), (13.1, 2.45, 1.0), (13.1, 2.45, 1.0), 30, 3.0, 0),
]
cam_keys(cam, E, K)
# the steam veil in front of the lens hides the move to the fair (scene B starts behind the same veil)
veil(cam, ((41.0, 0.0), (41.3, 0.15), (41.75, 1.0), (41.9, 1.0)))
finalize(cam, E, "A", samples=8, res=(432, 768), exposure=0.15)
