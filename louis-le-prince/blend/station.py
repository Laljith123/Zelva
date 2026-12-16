"""Sample S: Dijon station, 16 September 1890. Louis Le Prince walks along the Paris train with his brother,
tips his hat, steps up into a compartment, the door slams. One camera move: station clock -> whip down ->
tracking beside him -> push into the compartment window. Run: python station.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib
from blocking import LOUIS, ALBERT, PORTER, LADY

T0, T1 = 0.0, 4.98
s = reset(T0, T1)
R = math.radians
random.seed(1890)

M = dict(
    stone=tex_mat("stone", "noise", (0.42, 0.38, 0.32), (0.58, 0.53, 0.45), scale=3, rough=0.8, bump=0.15),
    coping=tex_mat("coping", "noise", (0.55, 0.52, 0.47), (0.7, 0.67, 0.6), scale=6, rough=0.7, bump=0.2),
    paving=tex_mat("paving", "brick", (0.3, 0.27, 0.23), (0.22, 0.2, 0.17), scale=3.2, rough=0.85, bump=0.3, grime=0.6),
    brick=tex_mat("brick", "brick", (0.45, 0.2, 0.13), (0.38, 0.17, 0.11), scale=3.5, rough=0.8, bump=0.3),
    ashlar=tex_mat("ashlar", "brick", (0.7, 0.64, 0.53), (0.64, 0.58, 0.48), scale=0.9, rough=0.8, bump=0.2, grime=0.35),
    ballast=tex_mat("ballast", "voronoi", (0.12, 0.11, 0.1), (0.3, 0.28, 0.25), scale=40, rough=0.9, bump=0.6),
    sleeper=pbr("sleeper", (0.12, 0.08, 0.05), 0.85), rail=pbr("rail", (0.35, 0.33, 0.32), 0.3, 1.0),
    green=pbr("coachgreen", (0.035, 0.09, 0.06), 0.32, **{"Coat Weight": 0.5}), maroon=pbr("coachred", (0.2, 0.035, 0.03), 0.35, **{"Coat Weight": 0.5}),
    gold=pbr("gold", (0.85, 0.62, 0.25), 0.28, 1.0), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0),
    roof=pbr("coachroof", (0.18, 0.17, 0.16), 0.7), under=pbr("under", (0.05, 0.045, 0.04), 0.6, 0.3),
    iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), ironp=pbr("ironpaint", (0.1, 0.17, 0.15), 0.45, 0.2),
    glass=pbr("glass", (0.85, 0.9, 0.95), 0.03, **{"Transmission Weight": 1.0, "IOR": 1.45}),
    darkglass=pbr("darkglass", (0.03, 0.035, 0.04), 0.08), cloth=pbr("cloth", (0.22, 0.05, 0.06), 0.9), cloth2=pbr("cloth2", (0.12, 0.1, 0.2), 0.9),
    wood=pbr("wood", (0.25, 0.13, 0.06), 0.5), leather=pbr("leather", (0.28, 0.14, 0.07), 0.55),
    enamel=pbr("enamel", (0.06, 0.12, 0.32), 0.25), white=pbr("whiteenamel", (0.9, 0.88, 0.82), 0.3), black=pbr("black", (0.02, 0.02, 0.02), 0.4),
    poster1=pbr("poster1", (0.75, 0.55, 0.2), 0.8), poster2=pbr("poster2", (0.55, 0.15, 0.1), 0.8), poster3=pbr("poster3", (0.2, 0.35, 0.45), 0.8),
    lampglow=emit("lampglow", (1, 0.72, 0.4), 6), winglow=emit("winglow", (1.0, 0.7, 0.4), 0.9), coachlamp=emit("coachlamp", (1, 0.75, 0.45), 4),
)

# ------------------------------------------------------------------ world: warm afternoon, low sun across the tracks
world((0.55, 0.5, 0.45), 0.55, sky=((1.0, 0.78, 0.55), (0.42, 0.55, 0.78)))
sun = light("SUN", (0, 0, 10), 4.5, (1.0, 0.8, 0.58), 1.0)          # afternoon sun over the station roof, through the glass, across the train
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.5, 0.75, -0.68)).to_track_quat("-Z", "Y")
fill = light("AREA", (-3.0, 0, 4.6), 600, (0.75, 0.82, 1.0), 6.0); fill.data.shape = "RECTANGLE"; fill.data.size_y = 40; fill.visible_camera = False   # sky bounce under the canopy

# ------------------------------------------------------------------ platform
box("platform", (-2.05, -12, -0.5), (6.0, 60, 1.0), M["stone"])
box("paving", (-2.15, -12, 0.0), (5.8, 60, 0.02), M["paving"])
box("coping", (0.82, -12, 0.0), (0.26, 60, 0.05), M["coping"], bevel=0.01)
box("whiteline", (0.62, -12, 0.012), (0.06, 60, 0.008), pbr("line", (0.7, 0.68, 0.6), 0.7))
# track bed and rails
box("ballast", (3.0, -12, -1.0), (5.0, 60, 0.3), M["ballast"])
for y in range(-42, 19):
    box(f"sl{y}", (2.45, y * 0.75, -0.83), (2.6, 0.22, 0.12), M["sleeper"])
for x in (1.72, 3.18):
    box(f"rail{x}", (x, -12, -0.71), (0.07, 60, 0.13), M["rail"])
# far side: a second platform wall and the next tracks, mostly in shadow
box("farwall", (6.2, -12, -0.2), (0.5, 60, 1.6), M["ashlar"])
# across the tracks: a brick goods shed, and the town's tall houses behind it (closes the sky over the train)
win_d = pbr("farwin", (0.05, 0.06, 0.07), 0.25)
box("shed", (11.5, -14, 3.0), (3.0, 64, 6.0), M["brick"])
box("shedcornice", (9.95, -14, 6.05), (0.2, 64, 0.25), M["ashlar"])
for sgn in (1, -1):
    box(f"shedroof{sgn}", (11.5 + sgn * 0.85, -14, 6.75), (1.95, 64.2, 0.12), M["roof"], rot=(0, R(-38 * sgn), 0))
for k in range(-21, 7):
    y = k * 2.2
    box(f"shedwin{k}", (9.98, y, 3.9), (0.08, 1.1, 1.9), win_d)
    box(f"shedarch{k}", (9.96, y, 4.95), (0.06, 1.3, 0.18), M["ashlar"])
    box(f"shedpier{k}", (9.95, y + 1.1, 3.0), (0.12, 0.35, 6.0), M["brick"])
import random as _r
_r.seed(7)
y = -50.0
while y < 12:
    w = _r.uniform(5.5, 8.5); h = _r.uniform(11.5, 16.0); x0 = _r.uniform(15.5, 17.5)
    m = M["ashlar"] if _r.random() < 0.55 else M["brick"]
    box(f"house{y:.0f}", (x0 + 3, y + w / 2, h / 2), (6, w - 0.15, h), m)
    box(f"mansard{y:.0f}", (x0 + 3.2, y + w / 2, h + 0.9), (5.2, w - 0.3, 1.8), M["roof"])
    for fl in range(int((h - 2) // 2.6)):
        for c in range(int((w - 1) // 1.6)):
            box(f"hw{y:.0f}_{fl}_{c}", (x0 - 0.02, y + 1.0 + c * 1.6, 2.0 + fl * 2.6), (0.08, 0.75, 1.4), win_d)
    for c in range(_r.randint(1, 3)):
        box(f"chim{y:.0f}_{c}", (x0 + _r.uniform(1.5, 4.5), y + _r.uniform(0.8, w - 0.8), h + 2.2), (0.5, 0.9, 1.6), M["brick"])
    y += w

# ------------------------------------------------------------------ station building along the back (x = -5)
box("building", (-5.4, -12, 2.75), (0.6, 60, 5.5), M["ashlar"])
box("plinth", (-5.05, -12, 0.35), (0.12, 60, 0.7), M["stone"])
for k in range(-6, 3):
    y = k * 5.0 + 1.0
    box(f"win{k}", (-5.09, y, 2.2), (0.04, 1.5, 2.6), M["winglow"])                  # tall warm windows (waiting rooms)
    for dz in (1.2, 2.2, 3.2): box(f"wb{k}{dz}", (-5.06, y, dz), (0.04, 1.56, 0.05), M["iron"])
    box(f"wm{k}", (-5.06, y, 2.2), (0.04, 0.05, 2.6), M["iron"])
    box(f"wf{k}", (-5.05, y, 2.2), (0.08, 1.7, 2.75), M["stone"]).scale = (1, 1, 1)
    bpy.context.active_object.location.x -= 0.03
    box(f"arch{k}", (-5.04, y, 3.65), (0.1, 1.8, 0.3), M["stone"])
    if k % 2 == 0:   # posters between the windows
        for j, pm in enumerate((M["poster1"], M["poster2"], M["poster3"])):
            if (k + j) % 3: continue
            box(f"post{k}{j}", (-5.07, y + 2.5, 1.7), (0.02, 0.8, 1.15), pm)
            box(f"postf{k}{j}", (-5.075, y + 2.5, 1.7), (0.02, 0.88, 1.23), M["black"])
# benches
for y in (-7.5, -2.5, 4.0):
    box(f"bench{y}", (-4.55, y, 0.45), (0.45, 1.8, 0.06), M["wood"]); box(f"benchb{y}", (-4.78, y, 0.75), (0.05, 1.8, 0.45), M["wood"])
    for dy in (-0.8, 0.8): box(f"bl{y}{dy}", (-4.6, y + dy, 0.22), (0.4, 0.06, 0.44), M["iron"])

# ------------------------------------------------------------------ canopy: iron columns, trusses, glazed roof (sun comes through in stripes)
for k in range(-8, 4):
    y = k * 6.0
    cyl(f"col{k}", (-2.6, y, 2.6), 0.11, 5.2, M["ironp"], v=16)
    cyl(f"colb{k}", (-2.6, y, 0.25), 0.18, 0.5, M["ironp"], v=16)
    cyl(f"colc{k}", (-2.6, y, 5.1), 0.17, 0.18, M["ironp"], v=16)
    box(f"truss{k}", (-1.8, y, 5.35), (6.6, 0.12, 0.22), M["ironp"])
    for dx in (-1.6, 0.2):   # curved bracket arms (two struts each)
        box(f"br{k}{dx}", (-2.6 + dx * 0.5 + 0.35, y, 4.75), (0.9, 0.06, 0.06), M["ironp"], rot=(0, R(35 if dx > 0 else -35), 0))
for x in (-4.8, -3.4, -1.0, 0.6):
    box(f"purlin{x}", (x, -12, 5.5), (0.1, 60, 0.12), M["ironp"])
def roofglass():
    m, n, l = new_mat("roofglass"); b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.8, 0.82, 0.78, 1); b.inputs["Roughness"].default_value = 0.6
    tr = n.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (0.92, 0.9, 0.85, 1); mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.25
    l.new(tr.outputs[0], mx.inputs[1]); l.new(b.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0]); return m
box("roofglass", (-1.8, -12, 5.62), (6.6, 60, 0.02), roofglass())
for j in range(-110, 40):
    box(f"gb{j}", (-1.8, j * 0.4, 5.6), (6.6, 0.03, 0.05), M["iron"])        # glazing bars throw stripes of shadow
box("valance", (1.45, -12, 5.2), (0.03, 60, 0.6), M["ironp"])                 # canopy edge over the train
# station clock hanging from a truss, double faced
CLK = Vector((-0.4, -2.6, 4.35))
box("clkrod", (CLK.x, CLK.y, 4.85), (0.04, 0.04, 0.6), M["iron"])
cyl("clkbody", CLK, 0.42, 0.18, M["ironp"], rot=(R(90), 0, 0), v=40)
for sgn in (1, -1):
    cyl(f"clkface{sgn}", CLK + Vector((0, sgn * 0.093, 0)), 0.36, 0.01, M["white"], rot=(R(90), 0, 0), v=40)
    for h in range(12):
        a = R(h * 30); box(f"tick{sgn}{h}", CLK + Vector((math.sin(a) * 0.31, sgn * 0.1, math.cos(a) * 0.31)), (0.02, 0.005, 0.06), M["black"], rot=(0, a, 0))
    hand_h = box(f"hh{sgn}", (0, 0, 0), (0.025, 0.006, 0.19), M["black"]); hand_h.location = CLK + Vector((0, sgn * 0.108, 0))
    for v in hand_h.data.vertices: v.co.z += 0.08
    hand_h.rotation_euler = (0, R(-80 * sgn), 0)                                  # about twenty to three
    hand_m = box(f"hm{sgn}", (0, 0, 0), (0.016, 0.006, 0.29), M["black"]); hand_m.location = CLK + Vector((0, sgn * 0.112, 0))
    for v in hand_m.data.vertices: v.co.z += 0.12
    hand_m.rotation_euler = (0, R(120 * sgn), 0); hand_m.keyframe_insert("rotation_euler", frame=1)
    hand_m.rotation_euler = (0, R(126 * sgn), 0); hand_m.keyframe_insert("rotation_euler", frame=F(0.5))   # the minute jumps, like a station clock
for sgn in (1, -1): box(f"clkrim{sgn}", CLK + Vector((0, sgn * 0.096, 0)), (0.76, 0.01, 0.02), M["brass"]).hide_render = True
# enamel name board across the platform, facing both ways
box("signboard", (-1.2, -7.5, 4.4), (2.4, 0.06, 0.55), M["enamel"], bevel=0.01)
text3d("DIJON", (-1.2, -7.5 - 0.035, 4.29), 0.34, M["white"], rot=(R(90), 0, 0), extrude=0.006)
text3d("DIJON", (-1.2, -7.5 + 0.035, 4.29), 0.34, M["white"], rot=(R(90), 0, R(180)), extrude=0.006)
for dx in (-1.0, 1.0): box(f"sigrod{dx}", (-1.2 + dx, -7.5, 4.95), (0.03, 0.03, 0.55), M["iron"])
# gas lanterns on the columns
for k in range(-8, 4):
    y = k * 6.0
    p = Vector((-2.35, y, 3.3)); box(f"lbr{k}", (-2.47, y, 3.55), (0.25, 0.04, 0.04), M["ironp"])
    sphere(f"lglass{k}", p, 0.1, M["lampglow"], sub=2).visible_shadow = False
    cyl(f"lcap{k}", p + Vector((0, 0, 0.13)), 0.12, 0.06, M["ironp"])
    light("POINT", p, 6, (1, 0.7, 0.4), 0.1)

# ------------------------------------------------------------------ the train: compartment coaches (doors every 2 m), the open door at y = 0
XS, XF, ZF, ZT = 1.15, 3.75, 0.42, 2.75          # side face, far side, floor, top of the side
def coach(y0, y1, door_open=None):
    L = y1 - y0; yc = (y0 + y1) / 2
    box(f"floor{y0}", ((XS + XF) / 2, yc, ZF - 0.06), (XF - XS, L, 0.12), M["under"])
    box(f"frame{y0}", ((XS + XF) / 2, yc, 0.1), (XF - XS - 0.3, L - 0.6, 0.35), M["under"])
    for yy in (y0 + 1.4, y1 - 1.4):    # wheels
        for xx in (1.72, 3.18):
            cyl(f"wh{y0}{yy}{xx}", (xx, yy, -0.18), 0.48, 0.1, M["under"], rot=(0, R(90), 0), v=32)
            cyl(f"hub{y0}{yy}{xx}", (xx - 0.06 if xx < 2 else xx + 0.06, yy, -0.18), 0.12, 0.06, M["iron"], rot=(0, R(90), 0), v=16)
    box(f"step{y0}", (XS - 0.05, yc, 0.16), (0.12, L - 0.4, 0.04), M["wood"])
    box(f"far{y0}", (XF, yc, (ZF + ZT) / 2), (0.06, L, ZT - ZF), M["green"])
    for yy in (y0, y1): box(f"end{y0}{yy}", ((XS + XF) / 2, yy, (ZF + ZT) / 2), (XF - XS, 0.08, ZT - ZF), M["green"])
    # roof: a shallow arch from 3 boxes
    box(f"roofm{y0}", ((XS + XF) / 2, yc, ZT + 0.22), (1.6, L + 0.12, 0.08), M["roof"])
    for sgn in (1, -1): box(f"roofs{y0}{sgn}", ((XS + XF) / 2 + sgn * 1.05, yc, ZT + 0.1), (0.62, L + 0.12, 0.07), M["roof"], rot=(0, R(-16 * sgn), 0))
    box(f"cornice{y0}", (XS - 0.03, yc, ZT), (0.07, L + 0.1, 0.08), M["gold"])
    # buffers
    for yy, sgn in ((y0, -1), (y1, 1)):
        for xx in (1.6, 3.3): cyl(f"buf{y0}{yy}{xx}", (xx, yy + sgn * 0.25, 0.2), 0.13, 0.5, M["iron"], rot=(R(90), 0, 0), v=16)
    # side: doors every 2 m with drop windows, quarter lights between, gold lining, brass handles
    nd = round(L / 2.0); holes = []
    for i in range(nd):
        c = y0 + (i + 0.5) * L / nd
        if door_open is not None and abs(c - door_open) < 0.01: holes.append((c - y0 - 0.4, c - y0 + 0.4, ZF, 2.6))
        else: holes.append((c - y0 - 0.3, c - y0 + 0.3, 1.5, 2.2))
        for q in (-0.72, 0.72):   # quarter lights either side of each door
            holes.append((c - y0 + q - 0.2, c - y0 + q + 0.2, 1.62, 2.2))
        if door_open is None or abs(c - door_open) >= 0.01:
            dc = Vector((XS - 0.035, c, 0))
            for dz0, dz1 in ((ZF + 0.05, 1.45), ):
                box(f"dpan{y0}{i}", (dc.x, c, (dz0 + dz1) / 2), (0.02, 0.62, dz1 - dz0), M["maroon"])
            for zz in (ZF + 0.05, 1.47, 2.24, 2.55): box(f"dl{y0}{i}{zz}", (dc.x - 0.012, c, zz), (0.012, 0.8, 0.018), M["gold"])
            for yy in (-0.4, 0.4): box(f"dv{y0}{i}{yy}", (dc.x - 0.012, c + yy, 1.5), (0.012, 0.018, 2.15), M["gold"])
            cyl(f"dh{y0}{i}", (dc.x - 0.05, c - 0.3, 1.35), 0.018, 0.12, M["brass"], rot=(R(90), 0, 0), v=10)
            box(f"dglass{y0}{i}", (XS + 0.01, c, 1.85), (0.01, 0.6, 0.7), M["glass"])
        for q in (-0.72, 0.72): box(f"qg{y0}{i}{q}", (XS + 0.01, c + q, 1.91), (0.01, 0.4, 0.58), M["glass"])
        box(f"part{y0}{i}", ((XS + XF) / 2, c + L / nd / 2, 1.5), (XF - XS - 0.1, 0.05, 2.1), M["wood"])     # compartment partitions
        for sgn in (1, -1):   # benches facing each other, headrests
            box(f"seat{y0}{i}{sgn}", ((XS + XF) / 2, c + sgn * 0.72, 0.86), (XF - XS - 0.2, 0.5, 0.12), M["cloth"] if i % 2 else M["cloth2"], bevel=0.03)
            box(f"back{y0}{i}{sgn}", ((XS + XF) / 2, c + sgn * 0.93, 1.35), (XF - XS - 0.2, 0.1, 0.85), M["cloth"] if i % 2 else M["cloth2"], bevel=0.03)
            box(f"rack{y0}{i}{sgn}", ((XS + XF) / 2, c + sgn * 0.8, 2.15), (XF - XS - 0.3, 0.3, 0.02), M["brass"])
        sphere(f"clamp{y0}{i}", ((XS + XF) / 2, c, ZT - 0.05), 0.08, M["coachlamp"], sub=2).visible_shadow = False
        box(f"fw{y0}{i}", (XF - 0.04, c, 1.9), (0.02, 0.8, 0.6), emit(f"farwin{y0}{i}", (0.95, 0.85, 0.7), 1.2))      # bright far window
    wall_side(f"side{y0}", y0, y1, holes)
    for zz in (ZF + 0.08, 1.5, 2.25, 2.62): box(f"lin{y0}{zz}", (XS - 0.035, yc, zz), (0.012, L - 0.1, 0.02), M["gold"])

def wall_side(name, y0, y1, holes):
    """the carriage side at x = XS with rectangular holes [(u0, u1, z0, z1)] measured from y0"""
    cuts = sorted(holes); L = y1 - y0
    # split into vertical strips at every hole edge, fill each strip except where a hole is
    edges = sorted({0.0, L} | {u for h in cuts for u in h[:2]})
    for a, b in zip(edges, edges[1:]):
        if b - a < 0.004: continue
        mid = (a + b) / 2; hs = sorted([(h[2], h[3]) for h in cuts if h[0] <= mid <= h[1]])
        z = ZF
        for hz0, hz1 in hs + [(ZT, ZT)]:
            if hz0 - z > 0.004: box(f"{name}{a:.2f}{z:.2f}", (XS, y0 + mid, (z + hz0) / 2), (0.05, b - a, hz0 - z), M["green"])
            z = max(z, hz1)

coach(-7.0, 7.0, door_open=0.0)
coach(-21.6, -7.6)
coach(-36.2, -22.2)
box("gangway", (2.45, -7.3, 1.5), (1.2, 0.6, 2.0), M["under"])
box("gangway2", (2.45, -21.9, 1.5), (1.2, 0.6, 2.0), M["under"])

# the open door: hinged on its +y edge, swung out over the platform; slams shut at 4.38 s
hinge = bpy.data.objects.new("hinge", None); s.collection.objects.link(hinge)
parts = []
parts.append(box("door_lo", (0, -0.4, (ZF + 1.45) / 2 - 0.0), (0.05, 0.8, 1.45 - ZF), M["maroon"]))
parts.append(box("door_hi", (0, -0.4, 2.45), (0.05, 0.8, 0.3), M["maroon"]))
parts.append(box("door_l", (0, -0.74, 1.9), (0.05, 0.12, 0.8), M["maroon"]))
parts.append(box("door_r", (0, -0.06, 1.9), (0.05, 0.12, 0.8), M["maroon"]))
for zz in (ZF + 0.05, 1.47, 2.3): parts.append(box(f"dgl{zz}", (-0.03, -0.4, zz), (0.012, 0.78, 0.018), M["gold"]))
parts.append(cyl("door_handle", (-0.06, -0.72, 1.35), 0.018, 0.12, M["brass"], rot=(R(90), 0, 0), v=10))
parts.append(box("door_strap", (0.0, -0.4, 1.53), (0.06, 0.5, 0.05), M["leather"]))   # the leather window strap
for o in parts: o.parent = hinge
hinge.location = (XS, 0.4, 0)
SLAM = 4.38
for t, a in ((0, -104), (4.22, -104), (SLAM - 0.04, -30), (SLAM, 0), (SLAM + 0.05, -4), (SLAM + 0.1, 0)):
    hinge.rotation_euler = (0, 0, R(a)); hinge.keyframe_insert("rotation_euler", frame=F(t))
fc = hinge.animation_data.action.fcurves
for c in fc:
    for kp in c.keyframe_points: kp.interpolation = "BEZIER"
    c.keyframe_points[2].interpolation = "QUAD"; c.keyframe_points[2].easing = "EASE_IN"
light("POINT", (2.4, 0.0, 2.4), 25, (1, 0.72, 0.42), 0.3)                         # the compartment's oil lamp
light("POINT", (2.4, -2.0, 2.4), 10, (1, 0.72, 0.42), 0.3)

# ------------------------------------------------------------------ platform clutter: trunks, a trolley, a porter's barrow
def trunk(loc, sz, m, rz=0):
    box(f"trunk{loc[0]}{loc[1]}", (loc[0], loc[1], loc[2] + sz[2] / 2), sz, m, bevel=0.02, rot=(0, 0, rz))
    box(f"tband{loc[0]}{loc[1]}", (loc[0], loc[1], loc[2] + sz[2] / 2), (sz[0] + 0.01, 0.04, sz[2] + 0.01), M["brass"], rot=(0, 0, rz))
box("trolley", (-3.5, -4.6, 0.38), (0.9, 1.6, 0.06), M["wood"])
for dy in (-0.6, 0.6):
    for dx in (-0.35, 0.35): cyl(f"tw{dy}{dx}", (-3.5 + dx, -4.6 + dy, 0.17), 0.17, 0.05, M["iron"], rot=(0, R(90), 0))
trunk((-3.55, -4.9, 0.41), (0.75, 0.9, 0.45), M["leather"]); trunk((-3.5, -4.25, 0.41), (0.55, 0.5, 0.35), M["wood"], 0.2); trunk((-3.55, -4.85, 0.86), (0.5, 0.6, 0.3), M["leather"], -0.1)
trunk((0.25, -10.3, 0.0), (0.55, 0.8, 0.5), M["leather"]); trunk((-0.3, -10.0, 0.0), (0.5, 0.55, 0.42), M["wood"], 0.4)
# hanging lantern near the door (foreground interest in the push-in)
for y in (-3.8, 3.8):
    box(f"hl{y}", (0.3, y, 4.95), (0.02, 0.02, 0.5), M["iron"])
    sphere(f"hlg{y}", (0.3, y, 4.6), 0.12, M["lampglow"], sub=2).visible_shadow = False

# ------------------------------------------------------------------ air: steam under the coaches and from the engine, dust in the sun, pigeons
for k in range(10):
    smoke((1.0 + random.uniform(-0.2, 0.4), random.uniform(-6, 4), random.uniform(-0.1, 0.5)), random.uniform(1.0, 1.8), (0.85, 0.85, 0.85), 0.35,
          drift=(random.uniform(-0.25, -0.05), random.uniform(-0.1, 0.1), 0.12), grow=0.06)
for k in range(8):
    smoke((random.uniform(0.5, 3.5), random.uniform(-48, -38), random.uniform(3.0, 6.5)), random.uniform(3, 5), (0.9, 0.88, 0.85), 0.55, drift=(0.2, 0.3, 0.4), grow=0.04)
steam_t = SLAM + 0.02          # a breath of steam pushed out when the door slams
for k in range(4):
    smoke((0.95 + random.uniform(-0.1, 0.1), random.uniform(-0.4, 0.5), random.uniform(0.2, 0.7)), random.uniform(0.5, 0.9), (0.9, 0.9, 0.9), 0.3,
          drift=(-0.5, random.uniform(-0.2, 0.2), 0.2), grow=0.6, t_on=steam_t)
motes((-0.8, -2.0, 2.2), (2.2, 5.0, 1.8), n=90, col=(1, 0.86, 0.62), es=2.5, r=0.005)
birds((-1.0, -14, 7.5), n=4, radius=5, spread=0.6, speed=1.2, span=0.32, seed=4)

# ------------------------------------------------------------------ the people
CS = {"louis": 1.06, "albert": 0.98, "porter": 0.96, "lady": 0.92}
card("louis_S", path=LOUIS, scale=CS["louis"], t0=T0, t1=T1, emis=0.4)
card("albert_S", path=ALBERT, scale=CS["albert"], t0=T0, t1=T1, emis=0.4)
card("porter_S", path=PORTER, scale=CS["porter"], t0=T0, t1=T1, emis=0.4)
card("lady_S", path=LADY, scale=CS["lady"], t0=T0, t1=T1, emis=0.4)

# ------------------------------------------------------------------ camera: clock -> whip down -> track beside him -> push into the window
cam, E = camera()
LP = lambda t: LOUIS(t) + Vector((0, 0, 1.25))
cam_keys(cam, E, [
    (0.0, (-1.75, 1.6, 3.25), (-0.45, -2.6, 3.95), CLK, 30, 2.8),
    (0.55, (-1.7, 1.25, 3.05), (-0.45, -2.6, 3.85), CLK, 31, 2.8),
    (1.3, (-2.15, -1.5, 1.55), (0.45, -2.95, 1.2), LP(1.3), 28, 2.2, -3),
    (2.2, (-2.05, -0.7, 1.5), (0.45, -1.55, 1.2), LP(2.2), 29, 2.2),
    (3.0, (-1.95, -0.5, 1.5), (0.3, -0.95, 1.25), LP(3.0), 30, 2.4),
    (3.55, (-1.85, -0.35, 1.55), (0.35, -0.75, 1.35), LP(3.4), 31, 2.4),
    (4.1, (-1.5, -0.12, 1.66), (1.3, 0.0, 1.62), Vector((1.6, 0.03, 1.9)), 33, 2.6),
    (4.5, (-0.75, -0.02, 1.8), (1.5, 0.03, 1.85), Vector((1.7, 0.05, 1.95)), 36, 2.6),
    (4.98, (-0.5, 0.03, 1.9), (1.8, 0.05, 1.9), Vector((1.72, 0.05, 1.96)), 36, 2.8),
])
shake(E, SLAM - 0.02, SLAM + 0.3, 0.035, scale=0.8)
shake(E, 0.6, 1.25, 0.03, scale=2.0)      # a touch of handheld energy in the whip
finalize(cam, E, "S", samples=8, res=(432, 768), exposure=0.35, glare=1.0)
