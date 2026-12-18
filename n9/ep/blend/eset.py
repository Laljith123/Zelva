"""Sets for the episode (Paris, 1925): the tower over the Champ de Mars with a cafe table, a grand hotel salon, a night train platform.
One set per scene, built once, with fixed lights: nothing appears, vanishes or moves unless the story makes it (a train leaving)."""
import bpy, bmesh, math, random
from mathutils import Vector
from lib import *
from sets import chair as _chair, frame_pic, walls, window
from props import stripes, plank, cup
R = math.radians
def M_(name, col, rough=0.5, metal=0.0): return pbr(name, col, rough, metal)

def leafy(name, c1, c2, scale=3.0):
    return tex_mat(name, "voronoi", c1, c2, scale=scale, rough=0.75, bump=0.6, grime=0.35)

def crown(name, loc, r, m, sub=3, squash=0.8):
    o = sphere(name, loc, r, m, sub=sub); o.scale = (1, 1, squash)
    tx = bpy.data.textures.get("crowntex") or bpy.data.textures.new("crowntex", "CLOUDS"); tx.noise_scale = 0.6
    d = o.modifiers.new("d", "DISPLACE"); d.texture = tx; d.strength = r * 0.3; d.texture_coords = "GLOBAL"
    return o

def mesh_obj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o

# ================================================================== the tower (to scale: 300 m, base 125 m square)
TW = Vector((0.0, 150.0, 0.0))            # centre of the tower's base
def tw_w(z): return 62.0 * max(0.0, 1 - z / 318.0) ** 2.25   # half-width of the outline at height z

def _tube(bm, rings):
    """rings: [(z, cx, cy, hx, hy)] square rings bottom to top; quads between them, split in cells so the lattice shows"""
    prev = None
    for z, cx, cy, hx, hy in rings:
        n = max(2, int(round(2 * max(hx, hy) / 6.5)))     # cells about 6 m wide
        ring = []
        for side in range(4):
            for k in range(n):
                u = -1 + 2 * k / n
                x, y = [(u, -1), (1, u), (-u, 1), (-1, -u)][side]
                ring.append(bm.verts.new((cx + x * hx, cy + y * hy, z)))
        if prev is not None:
            a, b = prev, ring
            if len(a) == len(b):
                for i in range(len(a)): bm.faces.new((a[i], a[(i + 1) % len(a)], b[(i + 1) % len(b)], b[i]))
            else:   # cell count changes: bridge by nearest
                for i in range(len(b)):
                    j = int(i * len(a) / len(b)); j2 = int(((i + 1) % len(b)) * len(a) / len(b))
                    vs = [a[j], b[i], b[(i + 1) % len(b)]] + ([a[j2]] if j2 != j else [])
                    try: bm.faces.new(vs)
                    except ValueError: pass
        prev = ring

def tower():
    iron = tex_mat("towiron", "noise", (0.26, 0.17, 0.11), (0.36, 0.24, 0.15), scale=60, rough=0.6, bump=0.1, metal=0.3, grime=0.3)
    bm = bmesh.new()
    # four legs up to the second platform (115 m), each a tapering square tube in its corner
    for sx in (-1, 1):
        for sy in (-1, 1):
            rings = []
            for k in range(24):
                z = 115 * k / 23; hs = 13.5 - 0.016 * z; c = tw_w(z) - hs
                rings.append((z, TW.x + sx * c, TW.y + sy * c, hs, hs))
            _tube(bm, rings)
    # one shaft from 115 m to the top deck
    rings = [(z, TW.x, TW.y, tw_w(z), tw_w(z)) for z in [115 + (276 - 115) * k / 26 for k in range(27)]]
    _tube(bm, rings)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    o = mesh_obj("towerlattice", bm, iron)
    w = o.modifiers.new("w", "WIREFRAME"); w.thickness = 0.55; w.use_even_offset = True
    # the great arches between the legs, platforms, the top
    for i, (ax, ay) in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1)]):
        bm = bmesh.new(); inner = tw_w(0) - 27.0; d = tw_w(30)
        pts = [(math.cos(math.pi * k / 20) * inner, 22 + 26 * math.sin(math.pi * k / 20)) for k in range(21)]
        prev = None
        for (u, z) in pts:
            hw = 0.9
            c = Vector((TW.x + ax * (tw_w(z) - 1) + ay * u, TW.y + ay * (tw_w(z) - 1) + ax * u, z))
            n = Vector((ax, ay, 0))
            ring = [bm.verts.new(c + n * dn + Vector((0, 0, dz))) for dn, dz in ((-hw, -hw), (hw, -hw), (hw, hw), (-hw, hw))]
            if prev:
                for j in range(4): bm.faces.new((prev[j], prev[(j + 1) % 4], ring[(j + 1) % 4], ring[j]))
            prev = ring
        mesh_obj(f"arch{i}", bm, iron)
    for nm, z, hh in (("deck1", 57, 5.5), ("deck2", 115, 3.5), ("deck3", 276, 3.0)):
        hw = tw_w(z) + 3.5
        box(nm, (TW.x, TW.y, z), (2 * hw, 2 * hw, hh), iron)
        box(nm + "rail", (TW.x, TW.y, z + hh / 2 + 0.6), (2 * hw + 0.6, 2 * hw + 0.6, 1.2), M_("towrail", (0.2, 0.13, 0.08), 0.7))
    box("towtop", (TW.x, TW.y, 283), (7, 7, 9), iron)
    cyl("towmast", (TW.x, TW.y, 294), 0.9, 14, iron, v=10)
    sphere("towlamp", (TW.x, TW.y, 289), 2.0, M_("towlampm", (0.6, 0.5, 0.35), 0.3, 0.6))

# ================================================================== the Champ de Mars: lawns, gravel, rows of trees, Paris all round
def champ(evening=False):
    random.seed(25)
    if evening:
        world((0.6, 0.45, 0.4), 0.8, sky=((0.95, 0.62, 0.42), (0.32, 0.38, 0.62)))
        light("SUN", (0, 0, 50), 2.6, (1.0, 0.72, 0.45), 2.0, rot=(R(72), R(0), R(160)))
    else:
        world((0.6, 0.7, 0.85), 1.0, sky=((0.86, 0.88, 0.9), (0.28, 0.48, 0.88)))
        light("SUN", (0, 0, 50), 4.6, (1.0, 0.9, 0.74), 1.5, rot=(R(48), R(0), R(140)))
    grass = tex_mat("lawn", "noise", (0.18, 0.32, 0.1), (0.28, 0.42, 0.15), scale=0.8, rough=0.9, bump=0.1, grime=0.2)
    gravel = tex_mat("gravel", "voronoi", (0.62, 0.56, 0.45), (0.5, 0.45, 0.36), scale=40, rough=0.9, bump=0.15, grime=0.25)
    box("ground", (0, 150, -0.05), (900, 900, 0.1), grass)
    box("path", (0, 60, 0.005), (24, 200, 0.02), gravel)                # the wide gravel walk to the tower
    box("forecourt", (0, 150, 0.006), (150, 150, 0.02), gravel)
    for x in (-34, 34): box(f"walk{x}", (x, 60, 0.004), (8, 200, 0.02), gravel)
    bark = M_("bark", (0.16, 0.12, 0.09), 0.9); lv = leafy("plane_tree", (0.14, 0.26, 0.08), (0.28, 0.42, 0.14), 2.0)
    for x in (-42, -26, 26, 42):          # rows of plane trees along the lawns
        for k in range(14):
            y = -24 + k * 9 + random.uniform(-0.6, 0.6)
            cyl(f"tr{x}_{k}", (x, y, 2.6), 0.28, 5.2, bark, v=8)
            crown(f"cr{x}_{k}", (x, y, 7.2), 4.2 + random.uniform(-0.4, 0.4), lv, sub=2)
    hedge = leafy("hedge", (0.12, 0.24, 0.07), (0.2, 0.34, 0.1), 4.0)
    for x in (-13.5, 13.5): box(f"hedge{x}", (x, 40, 0.4), (0.9, 110, 0.8), hedge)
    # Paris round about: cream stone blocks with grey mansard roofs, far enough to stay soft
    stone = tex_mat("hausstone", "noise", (0.82, 0.76, 0.64), (0.74, 0.68, 0.56), scale=3, rough=0.8, bump=0.05)
    roof = M_("hausroof", (0.32, 0.34, 0.38), 0.6, 0.2); win = M_("hauswin", (0.12, 0.13, 0.16), 0.3)
    for side in (-1, 1):
        for k in range(16):
            y = -60 + k * 26; h = random.uniform(18, 24); d = 20
            x = side * (95 + random.uniform(0, 8))
            box(f"hz{side}{k}", (x, y, h / 2), (d, 24, h), stone)
            box(f"hr{side}{k}", (x, y, h + 2), (d - 3, 23, 4.5), roof)
            for r_ in range(4): box(f"hw{side}{k}{r_}", (x - side * (d / 2 + 0.05), y, 4 + r_ * 4), (0.1, 21, 1.6), win)
    for k in range(10):                     # the far end of the park behind the camera, and across the river behind the tower
        x = -110 + k * 24; h = random.uniform(18, 24)
        box(f"hb{k}", (x, -70, h / 2), (23, 18, h), stone); box(f"hbr{k}", (x, -70, h + 2), (22, 16, 4.5), roof)
        box(f"hf{k}", (x, 330, h / 2), (23, 18, h), stone); box(f"hfr{k}", (x, 330, h + 2), (22, 16, 4.5), roof)
    tower()

def cafe_table(name, at, m_top=None, m_iron=None):
    """a round cafe table with two iron chairs on the near side of the walk; returns the table top centre"""
    top = m_top or M_("marble", (0.86, 0.84, 0.8), 0.25); iron = m_iron or M_("cafeiron", (0.08, 0.09, 0.08), 0.5, 0.6)
    x, y = at
    cyl(name + "top", (x, y, 0.74), 0.36, 0.03, top, v=32); cyl(name + "stem", (x, y, 0.37), 0.03, 0.72, iron, v=10); cyl(name + "foot", (x, y, 0.02), 0.22, 0.03, iron, v=20)
    return Vector((x, y, 0.755))

def bistro_chair(name, x, y, rot, m=None):
    """iron cafe chair; rot = the way the sitter faces (radians, 0 = +x); the back is behind the sitter"""
    m = m or M_("cafeiron", (0.08, 0.09, 0.08), 0.5, 0.6); seat = M_("caneseat", (0.55, 0.4, 0.22), 0.8)
    f = Vector((math.cos(rot), math.sin(rot), 0)); sd = Vector((-f.y, f.x, 0)); c = Vector((x, y, 0))
    cyl(name + "seat", c + Vector((0, 0, 0.46)), 0.2, 0.04, seat, v=20)
    for a in (f * 0.14 + sd * 0.14, f * 0.14 - sd * 0.14, -f * 0.14 + sd * 0.14, -f * 0.14 - sd * 0.14):
        cyl(name + f"leg{a.x:.2f}{a.y:.2f}", c + a + Vector((0, 0, 0.22)), 0.012, 0.46, m, v=6)
    b = c - f * 0.2
    for k in (-1, 1): cyl(name + f"bp{k}", b + sd * 0.15 * k + Vector((0, 0, 0.7)), 0.012, 0.5, m, v=6)
    box(name + "back", b + Vector((0, 0, 0.9)), (0.04 + abs(f.y) * 0.3, 0.04 + abs(f.x) * 0.3, 0.12), m)

def newspaper(name, p, rot_z=0.0, headline=("LA TOUR EIFFEL", "ROUILLE !"), sub="TROP CHERE POUR PARIS ?"):
    """a folded newspaper lying flat, its headline readable from above"""
    pap = tex_mat("newsprint", "noise", (0.86, 0.83, 0.74), (0.78, 0.75, 0.66), scale=30, rough=0.9, bump=0.02, grime=0.15)
    ink = M_("ink", (0.04, 0.04, 0.04), 0.6)
    o = box(name, p, (0.42, 0.3, 0.006), pap); o.rotation_euler = (0, 0, rot_z)
    objs = []
    rot = (0, 0, rot_z)
    def at(dx, dy): return p + Vector((dx * math.cos(rot_z) - dy * math.sin(rot_z), dx * math.sin(rot_z) + dy * math.cos(rot_z), 0.005))
    objs.append(text3d("LE PETIT PARISIEN", at(0, 0.115), 0.028, ink, rot=rot, extrude=0.0005))
    objs.append(text3d(headline[0], at(0, 0.06), 0.05, ink, rot=rot, extrude=0.0008))
    objs.append(text3d(headline[1], at(0, 0.0), 0.06, M_("redink", (0.55, 0.04, 0.03), 0.6), rot=rot, extrude=0.0008))
    objs.append(text3d(sub, at(0, -0.055), 0.022, ink, rot=rot, extrude=0.0005))
    for k in range(5): box(name + f"col{k}", at(-0.15 + k * 0.075, -0.11), (0.06, 0.05, 0.001), M_("greyink", (0.35, 0.35, 0.33), 0.8)).rotation_euler = rot
    return o

# ================================================================== the grand hotel salon
SALON = dict(HALF=4.2, BACK=3.2, FRONT=-6.0, H=4.2)
def salon():
    random.seed(7)
    HALF, BACK, FRONT, H = SALON["HALF"], SALON["BACK"], SALON["FRONT"], SALON["H"]
    wallm = stripes("salwall", (0.72, 0.66, 0.5), (0.66, 0.6, 0.45), damask=True)
    wain = tex_mat("salwain", "wave", (0.82, 0.78, 0.68), (0.9, 0.86, 0.76), scale=3, rough=0.35, bump=0.03)
    floor = plank("salfloor", (0.24, 0.13, 0.07), (0.32, 0.18, 0.09))
    ceil = M_("salceil", (0.88, 0.84, 0.74), 0.7)
    walls(HALF, BACK, FRONT, H, wallm, floor, wain, m_ceil=ceil, holes_left=[(-1.6, 1.4, 0.7, 3.5), (1.4, 1.4, 0.7, 3.5)], wain_h=0.95)
    gold = M_("gilt", (0.75, 0.55, 0.22), 0.3, 1.0)
    box("cornice", (0, BACK - 0.08, H - 0.12), (2 * HALF, 0.14, 0.22), gold)
    box("corniceR", (HALF - 0.08, (BACK + FRONT) / 2, H - 0.12), (0.14, BACK - FRONT, 0.22), gold)
    box("corniceL", (-HALF + 0.08, (BACK + FRONT) / 2, H - 0.12), (0.14, BACK - FRONT, 0.22), gold)
    for c in (-1.6, 1.4):   # tall windows with velvet curtains; soft daylight in (fixed)
        window(f"salwin{c}", 0, c, 2.1, 1.4, 2.8, wall_x=-HALF - 0.1, view=((0.95, 0.92, 0.85), (0.6, 0.72, 0.9)), glass_es=1.4, curtains=M_("velvet", (0.42, 0.05, 0.07), 0.9))
    light("AREA", (-HALF + 0.4, -0.1, 2.3), 380, (1.0, 0.95, 0.88), 3.0, rot=(0, R(-90), 0))
    light("AREA", (0.5, -1.5, H - 0.3), 160, (1.0, 0.86, 0.66), 3.5)
    light("AREA", (2.5, 1.6, H - 0.3), 90, (1.0, 0.84, 0.62), 2.0)
    # back wall: double doors and a large painting; right wall: paintings, a sideboard
    door = M_("saldoor", (0.86, 0.82, 0.72), 0.4)
    box("doorL", (-0.55 + 0, BACK - 0.03, 1.35), (0.85, 0.06, 2.7), door); box("doorR", (0.35, BACK - 0.03, 1.35), (0.85, 0.06, 2.7), door)
    box("doorframe", (-0.1, BACK - 0.05, 2.78), (1.95, 0.06, 0.16), gold)
    for k, x in enumerate((-0.6, 0.4)): sphere(f"knob{k}", (x + 0.32 * (1 if k == 0 else -1), BACK - 0.08, 1.1), 0.03, gold)
    land = map_landscape()
    frame_pic("bigpic", Vector((2.4, BACK - 0.03, 2.2)), 1.4, 1.0, land, m_frame=gold)
    frame_pic("bigpic2", Vector((-2.7, BACK - 0.03, 2.2)), 1.0, 1.2, land, m_frame=gold)
    for k, y in enumerate((-2.6, 0.0)): frame_pic(f"rpic{k}", Vector((HALF - 0.03, y, 2.2)), 1.1, 0.8, land, rot_z=R(90), m_frame=gold)
    wood = M_("salwood", (0.2, 0.1, 0.05), 0.35)
    box("sideboard", (HALF - 0.3, 1.6, 0.45), (0.5, 1.6, 0.9), wood)
    # chandelier high over the table (kept out of shot), lit softly
    cyl("chandrod", (0, 0.2, H - 0.3), 0.02, 0.6, gold, v=8); cyl("chandring", (0, 0.2, H - 0.62), 0.45, 0.05, gold, v=24)
    for k in range(8):
        a = k / 8 * 2 * math.pi; sphere(f"chb{k}", (math.cos(a) * 0.45, 0.2 + math.sin(a) * 0.45, H - 0.55), 0.04, emit(f"chbm{k}", (1, 0.85, 0.6), 3)).visible_shadow = False
    # the long table, green baize, six chairs
    box("tabletop", (0, 0.15, 0.75), (1.15, 3.6, 0.06), wood)
    box("baize", (0, 0.15, 0.785), (0.95, 3.4, 0.01), M_("baize", (0.12, 0.28, 0.16), 0.9))
    for dx in (-0.5, 0.5):
        for dy in (-1.6, 1.9): box(f"tleg{dx}{dy}", (dx, dy, 0.37), (0.08, 0.08, 0.74), wood)
    seatfab = M_("salseat", (0.5, 0.08, 0.1), 0.8)
    SEATS = {}
    for side in (-1, 1):
        for k, y in enumerate((-1.05, 0.15, 1.35)):
            x = side * 0.88; face = 0 if side < 0 else 180
            armchair(f"ch{side}{k}", x, y, R(face), wood, seatfab)
            SEATS[(side, k)] = (x, y, face)
    # papers in front of each seat, an ink stand, the letter with the ministry's heading in front of the nearest dealer
    pap = M_("letterpaper", (0.92, 0.9, 0.84), 0.8)
    for (side, k), (x, y, face) in SEATS.items(): box(f"pap{side}{k}", (x * 0.55, y, 0.792), (0.21, 0.29, 0.004), pap).rotation_euler = (0, 0, R(random.uniform(-8, 8)))
    letter = box("letter", (-0.24, -1.42, 0.793), (0.21, 0.29, 0.004), pap)
    ink = M_("ink2", (0.05, 0.05, 0.08), 0.6)
    for txt, dy, sz, mm in (("MINISTERE", 0.11, 0.024, ink), ("DES POSTES ET TELEGRAPHES", 0.075, 0.0125, ink), ("CONFIDENTIEL", -0.02, 0.022, M_("redink2", (0.6, 0.05, 0.04), 0.6))):
        text3d(txt, Vector((-0.24, -1.42 + dy, 0.796)), sz, mm, rot=(0, 0, 0), extrude=0.0004)
    for k in range(4): box(f"letline{k}", (-0.24, -1.49 - k * 0.025, 0.7955), (0.15, 0.004, 0.0008), M_("greyink2", (0.4, 0.4, 0.42), 0.8))
    sphere("seal", (-0.18, -1.57, 0.795), 0.018, M_("wax", (0.5, 0.04, 0.03), 0.4)).scale = (1, 1, 0.2)
    cyl("inkstand", (0.1, 1.9, 0.82), 0.05, 0.07, gold, v=16)
    # the quiet corner (scene B): a small round table and two armchairs by the right wall, a palm, a lamp off
    cyl("smalltop", (2.6, 1.75, 0.7), 0.42, 0.04, wood, v=32); cyl("smallstem", (2.6, 1.75, 0.35), 0.05, 0.7, wood, v=10)
    armchair("bA", 2.0, 1.75, R(0), wood, seatfab); armchair("bB", 3.2, 1.75, R(180), wood, seatfab)
    cyl("pot", (3.7, 2.8, 0.3), 0.22, 0.6, M_("pot", (0.5, 0.3, 0.2), 0.6), v=16)
    for k in range(7):
        a = k / 7 * 2 * math.pi; o = box(f"frond{k}", (3.7 + math.cos(a) * 0.35, 2.8 + math.sin(a) * 0.35, 1.25), (0.7, 0.18, 0.02), leafy("palm", (0.1, 0.3, 0.08), (0.2, 0.4, 0.12)))
        o.rotation_euler = (R(-30) * math.cos(a) * 0 + R(25), 0, a)
    world((0.5, 0.45, 0.38), 0.4)
    return SEATS

def map_landscape():
    m, n, l = new_mat("oilpaint"); b = n["Principled BSDF"]; tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ")
    l.new(tc.outputs["Generated"], sep.inputs[0])
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.25, 0.3, 0.15, 1); cr.color_ramp.elements[1].color = (0.6, 0.7, 0.85, 1)
    cr.color_ramp.elements[0].position = 0.4; cr.color_ramp.elements[1].position = 0.6
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 8; l.new(tc.outputs["Object"], nz.inputs[0])
    ad = n.new("ShaderNodeMath"); ad.operation = "ADD"; l.new(sep.outputs[2], ad.inputs[0]); ml = n.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 0.15
    l.new(nz.outputs["Fac"], ml.inputs[0]); l.new(ml.outputs[0], ad.inputs[1]); l.new(ad.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.6; return m

def armchair(name, x, y, rot, wood, fab):
    """a salon armchair; rot = the way the sitter faces (radians, 0 = +x). Seat top at 0.46 m, back and arms behind/beside the sitter"""
    f = Vector((math.cos(rot), math.sin(rot), 0)); sd = Vector((-f.y, f.x, 0)); c = Vector((x, y, 0))
    def bx(nm, p, along_f, along_s, h, m, z):
        size = (abs(f.x) * along_f + abs(sd.x) * along_s, abs(f.y) * along_f + abs(sd.y) * along_s, h)
        return box(name + nm, c + p + Vector((0, 0, z)), size, m)
    bx("seat", Vector((0, 0, 0)), 0.5, 0.52, 0.1, fab, 0.42)
    bx("base", Vector((0, 0, 0)), 0.48, 0.5, 0.36, wood, 0.18)
    bx("back", -f * 0.26, 0.08, 0.56, 0.62, fab, 0.78)
    bx("backw", -f * 0.3, 0.04, 0.6, 0.7, wood, 0.78)
    # no arm rests: an arm rest crosses a seated card from most views

# ================================================================== the night platform and the train to Vienna
def station():
    random.seed(3)
    world((0.05, 0.06, 0.1), 0.8, sky=((0.12, 0.13, 0.2), (0.03, 0.035, 0.08)))
    stone = tex_mat("platstone", "brick", (0.32, 0.3, 0.28), (0.28, 0.26, 0.24), scale=3, rough=0.8, bump=0.05)
    box("platform", (0, 3.0, -0.05), (80, 6, 0.1), stone)                                         # platform top z=0, y 0..6
    box("platedge", (0, 0.1, -0.02), (80, 0.2, 0.06), M_("edgepaint", (0.75, 0.7, 0.55), 0.6))
    box("trackbed", (0, -2.0, -1.0), (80, 4.2, 0.2), tex_mat("ballast", "voronoi", (0.18, 0.16, 0.14), (0.1, 0.09, 0.08), scale=25, rough=0.95, bump=0.4))
    box("platwall", (0, -0.05, -0.5), (80, 0.1, 1.0), stone)
    for y in (-2.7, -1.3): box(f"rail{y}", (0, y, -0.83), (80, 0.07, 0.12), M_("railsteel", (0.4, 0.4, 0.42), 0.3, 1.0))
    # iron roof: columns and arched ribs, glass dark overhead
    iron = M_("stationiron", (0.1, 0.12, 0.12), 0.5, 0.6)
    for k in range(9):
        x = -24 + k * 6
        cyl(f"col{k}", (x, 5.4, 3.0), 0.12, 6.0, iron, v=10)
        bm = bmesh.new(); prev = None
        for j in range(17):
            a = math.pi * j / 16; y = 1.0 + 4.4 * math.cos(a); z = 6.0 + 3.0 * math.sin(a)
            ring = [bm.verts.new((x + dx, y, z + dz)) for dx, dz in ((-0.06, -0.12), (0.06, -0.12), (0.06, 0.12), (-0.06, 0.12))]
            if prev:
                for i in range(4): bm.faces.new((prev[i], prev[(i + 1) % 4], ring[(i + 1) % 4], ring[i]))
            prev = ring
        mesh_obj(f"rib{k}", bm, iron)
    # platform lamps (warm, dim, fixed) and a bench, a clock
    glass = emit("lampglass", (1.0, 0.8, 0.5), 4.0)
    for k, x in enumerate((-15, -3, 9, 21)):
        cyl(f"lp{k}", (x, 4.6, 1.6), 0.06, 3.2, iron, v=8); sphere(f"lg{k}", (x, 4.6, 3.3), 0.16, glass).visible_shadow = False
        light("POINT", (x, 4.4, 3.2), 420, (1.0, 0.78, 0.5), 0.3)
    box("bench", (3.5, 4.8, 0.45), (1.8, 0.45, 0.06), M_("benchw", (0.3, 0.18, 0.1), 0.6))
    box("benchb", (3.5, 5.0, 0.75), (1.8, 0.05, 0.5), M_("benchw", (0.3, 0.18, 0.1), 0.6))
    cyl("clock", (-6, 4.9, 4.2), 0.5, 0.12, M_("clockface", (0.92, 0.9, 0.82), 0.4), rot=(R(90), 0, 0), v=32)
    for k, (ln, a) in enumerate(((0.3, R(30)), (0.4, R(-60)))):    # the hands: 11:05 at night
        o = box(f"clh{k}", (-6 + math.sin(a) * ln / 2, 4.83, 4.2 + math.cos(a) * ln / 2), (0.03, 0.01, ln), M_("clockhand", (0.05, 0.05, 0.05), 0.5)); o.rotation_euler = (0, a, 0)
    sign = M_("signblue", (0.08, 0.15, 0.35), 0.6); white = M_("signwhite", (0.92, 0.92, 0.9), 0.5)
    box("namesign", (9, 5.3, 3.5), (3.0, 0.08, 0.6), sign); text3d("PARIS - EST", Vector((9, 5.25, 3.38)), 0.34, white, rot=(R(90), 0, R(180)))

def carriage(name="car"):
    """a dark green carriage, warm compartments, open windows on the platform side (y=0 side); floor z=0.3. Built along x at the origin,
    returns (root empty, list of seat x positions). Parent everything to the root so the train moves as one."""
    green = M_("cargreen", (0.12, 0.3, 0.19), 0.4); trim = M_("cartrim", (0.6, 0.48, 0.2), 0.3, 1.0); dark = M_("cardark", (0.05, 0.05, 0.05), 0.7)
    inside = M_("carinside", (0.45, 0.25, 0.14), 0.6); fab = M_("carseat", (0.45, 0.08, 0.08), 0.85)
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    objs = []; L = 20.0; y0 = -0.6           # near side wall at y=y0 (just off the platform edge), car 2.8 wide
    wins = [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5]; ww = 1.3; z0, z1 = 1.0, 2.1
    edges = [-L / 2]
    for c in wins: edges += [c - ww / 2, c + ww / 2]
    edges.append(L / 2)
    for i in range(0, len(edges), 2):
        a, b = edges[i], edges[i + 1]; objs.append(box(f"{name}s{i}", ((a + b) / 2, y0, 1.85), (b - a, 0.1, 3.1), green))
    for c in wins:
        objs.append(box(f"{name}lo{c}", (c, y0, 0.65), (ww, 0.1, 0.7), green)); objs.append(box(f"{name}hi{c}", (c, y0, 2.75), (ww, 0.1, 1.3), green))
        objs.append(box(f"{name}fr{c}", (c, y0 - 0.06, 2.12), (ww + 0.1, 0.04, 0.06), trim)); objs.append(box(f"{name}fs{c}", (c, y0 - 0.06, 0.98), (ww + 0.1, 0.04, 0.06), trim))
    objs.append(box(f"{name}far", (0, y0 - 2.8, 1.85), (L, 0.1, 3.1), inside))
    objs.append(box(f"{name}floor", (0, y0 - 1.4, 0.3), (L, 2.8, 0.06), inside))
    objs.append(box(f"{name}roof", (0, y0 - 1.4, 3.45), (L + 0.3, 3.1, 0.2), dark))
    objs.append(box(f"{name}under", (0, y0 - 1.4, -0.2), (L - 2, 2.4, 0.9), dark))
    for k in (-1, 1): objs.append(box(f"{name}end{k}", (k * L / 2, y0 - 1.4, 1.85), (0.1, 2.8, 3.1), green))
    objs.append(box(f"{name}stripe", (0, y0 - 0.06, 3.0), (L, 0.03, 0.06), trim))
    for k, c in enumerate(wins):    # compartment walls and benches facing each other, a warm lamp in each
        objs.append(box(f"{name}pw{k}", (c - 1.5, y0 - 1.6, 1.8), (0.06, 2.3, 3.0), inside))
        for s in (-1, 1):
            objs.append(box(f"{name}bs{k}{s}", (c + s * 0.55, y0 - 1.6, 0.8), (0.5, 2.2, 0.1), fab))
            objs.append(box(f"{name}bb{k}{s}", (c + s * 0.8, y0 - 1.6, 1.3), (0.1, 2.2, 1.0), fab))
        lmp = light("POINT", (c, y0 - 1.4, 2.9), 70, (1.0, 0.8, 0.5), 0.2); objs.append(lmp)
    plate = box(f"{name}plate", (0, y0 - 0.08, 2.65), (2.6, 0.04, 0.32), M_("plateblue", (0.08, 0.12, 0.3), 0.5)); objs.append(plate)
    objs.append(text3d("PARIS - VIENNE", Vector((0, y0 - 0.1, 2.57)), 0.2, M_("platetext", (0.95, 0.85, 0.5), 0.4), rot=(R(90), 0, 0), extrude=0.005))
    for k in range(4):
        for s in (-1, 1): objs.append(cyl(f"{name}wh{k}{s}", (s * (6 + k % 2 * 1.4), y0 - (0.1 if k < 2 else 2.7), -0.35), 0.45, 0.12, dark, rot=(R(90), 0, 0), v=16))
    for o in objs: o.parent = root
    return root, wins, y0
