"""Scene G: the garden at Oakwood Grange, Roundhay, Leeds, 14 October 1888. Louis Le Prince cranks the camera he built;
his son Adolphe, his wife's parents Joseph and Sarah Whitley and their friend Harriet Hartley walk in circles on the lawn.
One camera move: the lens -> round to Louis cranking -> Louis shouts to them -> into the lens (the film) -> out wide ->
whip down into the open leather case; the lid shuts over us. Run: python garden.py (PLAN=1 writes card motion)."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
from lib import *
import lib
from blocking_lib import walker

T0, T1 = 5.0, 21.6
s = reset(T0, T1)
R = math.radians
random.seed(1888)

M = dict(
    lawn=tex_mat("lawn", "noise", (0.09, 0.16, 0.04), (0.2, 0.3, 0.08), scale=7, rough=0.9, bump=0.35, grime=0.3),
    gravel=tex_mat("gravel", "voronoi", (0.42, 0.38, 0.32), (0.6, 0.56, 0.5), scale=60, rough=0.9, bump=0.5),
    stone=tex_mat("stone", "brick", (0.58, 0.52, 0.42), (0.5, 0.45, 0.36), scale=2.2, rough=0.85, bump=0.25, grime=0.5),
    sill=tex_mat("sill", "noise", (0.62, 0.58, 0.5), (0.72, 0.68, 0.6), scale=6, rough=0.7, bump=0.1),
    slate=tex_mat("slate", "brick", (0.12, 0.13, 0.15), (0.16, 0.17, 0.19), scale=4, rough=0.6, bump=0.3),
    ivy=tex_mat("ivy", "voronoi", (0.04, 0.09, 0.03), (0.12, 0.2, 0.05), scale=18, rough=0.7, bump=0.8),
    win=pbr("gwin", (0.04, 0.05, 0.06), 0.08), frame=pbr("gframe", (0.85, 0.83, 0.78), 0.5),
    glass=pbr("cglass", (0.85, 0.9, 0.92), 0.05, **{"Transmission Weight": 1.0, "IOR": 1.45}),
    bark=tex_mat("bark", "wave", (0.12, 0.09, 0.07), (0.22, 0.17, 0.13), scale=12, rough=0.9, bump=0.6),
    hedge=tex_mat("hedge", "voronoi", (0.05, 0.12, 0.04), (0.11, 0.22, 0.06), scale=14, rough=0.8, bump=0.9),
    leafA=tex_mat("leafA", "voronoi", (0.55, 0.22, 0.04), (0.8, 0.45, 0.08), scale=10, rough=0.75, bump=0.8),
    leafB=tex_mat("leafB", "voronoi", (0.5, 0.38, 0.06), (0.75, 0.6, 0.12), scale=10, rough=0.75, bump=0.8),
    leafC=tex_mat("leafC", "voronoi", (0.18, 0.25, 0.06), (0.4, 0.42, 0.1), scale=10, rough=0.75, bump=0.8),
    wood=tex_mat("camwood", "wave", (0.32, 0.16, 0.06), (0.5, 0.28, 0.12), scale=9, rough=0.35, bump=0.05),
    darkwood=pbr("darkwood", (0.12, 0.07, 0.04), 0.5), brass=pbr("brass", (0.95, 0.75, 0.35), 0.22, 1.0),
    lensglass=pbr("lensglass", (0.02, 0.03, 0.04), 0.02, 0.0, **{"Coat Weight": 1.0}),
    leather=tex_mat("leather", "noise", (0.25, 0.12, 0.05), (0.36, 0.19, 0.09), scale=25, rough=0.55, bump=0.15),
    lining=tex_mat("lining", "noise", (0.25, 0.04, 0.05), (0.35, 0.07, 0.08), scale=40, rough=0.9, bump=0.2),
    iron=pbr("iron", (0.05, 0.06, 0.065), 0.4, 0.6), white=pbr("whitepaint", (0.85, 0.84, 0.8), 0.5),
    red=pbr("flowerred", (0.6, 0.06, 0.05), 0.6), yel=pbr("floweryel", (0.85, 0.65, 0.12), 0.6), pink=pbr("flowerpink", (0.8, 0.35, 0.45), 0.6),
    soil=tex_mat("soil", "noise", (0.08, 0.05, 0.03), (0.14, 0.1, 0.06), scale=20, rough=0.95, bump=0.4),
)

# ------------------------------------------------------------------ world: bright October afternoon, soft high sun
world((0.6, 0.62, 0.62), 0.7, sky=((0.92, 0.9, 0.85), (0.45, 0.6, 0.85)))
sun = light("SUN", (0, 0, 10), 3.6, (1.0, 0.9, 0.75), 2.0)
sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((-0.55, -0.45, -0.7)).to_track_quat("-Z", "Y")

# ------------------------------------------------------------------ lawn, gravel path, flower beds
box("lawn", (0, 2, -0.05), (40, 40, 0.1), M["lawn"])
box("path", (0, 6.3, 0.005), (16, 1.3, 0.02), M["gravel"])
box("path2", (-4.6, 0, 0.004), (1.2, 12, 0.02), M["gravel"])
for x0 in (-7.5, 2.0):
    box(f"bed{x0}", (x0 + 2.75, 7.25, 0.03), (5.5, 0.6, 0.08), M["soil"])
    for k in range(18):
        p = (x0 + 0.2 + k * 0.3 + random.uniform(-0.05, 0.05), 7.25 + random.uniform(-0.15, 0.15), 0.18 + random.uniform(0, 0.12))
        sphere(f"fl{x0}{k}", p, random.uniform(0.06, 0.1), random.choice((M["red"], M["yel"], M["pink"], M["hedge"])), sub=1)

# ------------------------------------------------------------------ Oakwood Grange: a stone house across the lawn (facade at y = 8)
YF = 8.0
box("house", (0, YF + 4, 4.0), (16, 8.0, 8.0), M["stone"], rot=(R(90), 0, 0))
box("plinth", (0, YF - 0.05, 0.3), (16.1, 0.2, 0.6), M["sill"])
box("string", (0, YF - 0.06, 3.7), (16.1, 0.16, 0.18), M["sill"])
box("eaves", (0, YF - 0.2, 8.05), (16.6, 0.5, 0.2), M["sill"])
for sgn in (1, -1): box(f"roof{sgn}", (0, YF + 4 + sgn * 2.3, 9.6), (16.8, 5.3, 0.15), M["slate"], rot=(R(-38 * sgn), 0, 0))
for x in (-6.5, 3.5, 6.8): box(f"chim{x}", (x, YF + 3.0, 10.4), (0.8, 1.2, 3.0), M["stone"])
def sash(name, x, z, w=1.0, h=1.9):
    box(name, (x, YF - 0.03, z), (w, 0.06, h), M["win"])
    box(name + "f", (x, YF - 0.05, z), (w + 0.16, 0.05, h + 0.16), M["frame"])
    box(name + "m", (x, YF - 0.08, z), (w, 0.04, 0.05), M["frame"]); box(name + "v", (x, YF - 0.08, z), (0.04, 0.04, h), M["frame"])
    box(name + "s", (x, YF - 0.12, z - h / 2 - 0.1), (w + 0.3, 0.22, 0.1), M["sill"])
    box(name + "l", (x, YF - 0.1, z + h / 2 + 0.12), (w + 0.25, 0.12, 0.2), M["sill"])
for x in (-6.0, -3.2, 3.2, 6.0):
    sash(f"gw{x}", x, 2.0); sash(f"uw{x}", x, 5.5, h=1.7)
sash("uwc", 0, 5.5, h=1.7)
# the porch and door in the middle, with steps down to the lawn (the family filmed in front of the house)
box("door", (0, YF - 0.02, 1.35), (1.2, 0.05, 2.5), M["darkwood"])
box("porch", (0, YF - 0.5, 2.95), (2.4, 1.0, 0.2), M["sill"])
for sgn in (1, -1): cyl(f"pcol{sgn}", (sgn * 1.0, YF - 0.9, 1.45), 0.11, 2.9, M["sill"], v=16)
for k in range(3): box(f"step{k}", (0, YF - 0.6 - k * 0.32, 0.08 + (2 - k) * 0.16), (2.6, 0.34, 0.16), M["sill"])
# ivy over the left of the front
for k in range(40):
    sphere(f"ivy{k}", (random.uniform(-8, -3.5), YF - 0.05, random.uniform(0.2, 6.5) * random.random() ** 0.3), random.uniform(0.3, 0.7), M["ivy"], sub=2).scale = (1, 0.25, 1)
# a glass conservatory on the right end
GX = 9.6
box("consbase", (GX, YF + 1.2, 0.35), (3.4, 3.6, 0.7), M["stone"])
box("consglass", (GX, YF + 1.2, 1.9), (3.3, 3.5, 2.4), M["glass"])
for k in range(8):
    box(f"cmul{k}", (GX - 1.65 + k * 3.3 / 7, YF - 0.57, 1.9), (0.05, 0.05, 2.4), M["white"])
box("consroof", (GX, YF + 1.2, 3.2), (3.5, 3.7, 0.12), M["glass"])
for k in range(5): sphere(f"palm{k}", (GX + random.uniform(-1, 1), YF + 1.2 + random.uniform(-1, 1), 1.4), 0.5, M["hedge"], sub=2)

# ------------------------------------------------------------------ trees and hedges round the lawn (autumn)
def tree(x, y, h, r, mats, seed):
    rr = random.Random(seed)
    cyl(f"trunk{x}{y}", (x, y, h * 0.4), 0.18 + h * 0.015, h * 0.8, M["bark"], v=12)
    for k in range(12):
        a = rr.uniform(0, 6.283); d = rr.uniform(0, r * 0.7)
        sphere(f"crown{x}{y}{k}", (x + math.cos(a) * d, y + math.sin(a) * d, h * 0.7 + rr.uniform(-0.2, 0.5) * r), rr.uniform(0.45, 0.75) * r, rr.choice(mats), sub=2)
tree(-6.5, 3.0, 7.5, 2.6, (M["leafA"], M["leafB"]), 1)
tree(7.0, 2.0, 8.5, 3.0, (M["leafB"], M["leafC"]), 2)
tree(-9.5, -4.0, 9, 3.2, (M["leafA"], M["leafC"]), 3)
tree(10.5, -5.5, 8, 3.0, (M["leafA"], M["leafB"]), 4)
tree(-3.0, -9.0, 9, 3.4, (M["leafC"], M["leafB"]), 5)
tree(4.0, -10.0, 8, 3.2, (M["leafA"], M["leafC"]), 6)
for k in range(30):
    a = k / 30 * 6.283
    p = (math.cos(a) * 11.5, 1.5 + math.sin(a) * 11.5, 0.7)
    if p[1] > 7.0: continue
    sphere(f"hedge{k}", p, random.uniform(1.0, 1.4), M["hedge"], sub=2).scale = (1, 1, 0.8)
# fallen leaves on the lawn
for k in range(160):
    o = box(f"fallen{k}", (random.uniform(-7, 7), random.uniform(-6, 6), 0.004), (0.06, 0.04, 0.003), random.choice((M["leafA"], M["leafB"])), rot=(0, 0, random.uniform(0, 3)))
    o.visible_shadow = False
# leaves drifting down from the trees all through the scene
leafmats = (M["leafA"], M["leafB"])
for k in range(45):
    o = box(f"drift{k}", (0, 0, 0), (0.05, 0.035, 0.002), random.choice(leafmats)); o.visible_shadow = False
    p = Vector((random.uniform(-5, 5), random.uniform(-4, 6), random.uniform(3.0, 6.5))); ts = random.uniform(T0 - 3, T1 - 3); life = random.uniform(5, 8)
    for i in range(10):
        t = ts + life * i / 9; dt = t - ts
        o.location = p + Vector((math.sin(dt * 1.7 + k) * 0.4 + dt * 0.25, math.cos(dt * 1.3 + k) * 0.3, -dt * 0.75))
        o.rotation_euler = (dt * 3 + k, dt * 2.2, dt * 1.6 + k); o.keyframe_insert("location", frame=F(t)); o.keyframe_insert("rotation_euler", frame=F(t))
    key_vis(o, max(T0, ts), min(T1 + 0.1, ts + life))

# a garden bench and a little table behind the camera, with his coat and a teapot
box("bench", (-2.6, -3.4, 0.45), (1.6, 0.45, 0.06), M["white"]); box("benchb", (-2.6, -3.6, 0.75), (1.6, 0.05, 0.5), M["white"])
for dx in (-0.7, 0.7):
    for dy in (-0.18, 0.18): box(f"bleg{dx}{dy}", (-2.6 + dx, -3.4 + dy, 0.22), (0.05, 0.05, 0.44), M["iron"])

# ------------------------------------------------------------------ Le Prince's single-lens camera on its tripod (lens toward +y)
CB = Vector((0.0, -1.4, 1.32))
cam_parts = []
cam_parts.append(box("cambody", CB, (0.34, 0.46, 0.4), M["wood"], bevel=0.012))
cam_parts.append(box("camtop", CB + Vector((0, 0, 0.21)), (0.3, 0.4, 0.03), M["darkwood"]))
cam_parts.append(cyl("lens", CB + Vector((0, 0.28, 0.02)), 0.07, 0.12, M["brass"], rot=(R(90), 0, 0), v=32))
cam_parts.append(cyl("lensglass", CB + Vector((0, 0.341, 0.02)), 0.055, 0.005, M["lensglass"], rot=(R(90), 0, 0), v=32))
cam_parts.append(cyl("lenshood", CB + Vector((0, 0.36, 0.02)), 0.08, 0.04, M["darkwood"], rot=(R(90), 0, 0), v=32, caps=False))
for dy in (-0.12, 0.12): cam_parts.append(cyl(f"spool{dy}", CB + Vector((0, dy, 0.26)), 0.1, 0.06, M["darkwood"], rot=(0, R(90), 0), v=24))
for c in ((-0.172, 0.18), (0.172, -0.18)):
    for dz in (-0.17, 0.17): cam_parts.append(box(f"corner{c}{dz}", CB + Vector((c[0], c[1], dz)), (0.01, 0.06, 0.06), M["brass"]))
# the crank on the right side turns about twice a second while he films
crank = bpy.data.objects.new("crank", None); s.collection.objects.link(crank); crank.location = CB + Vector((0.19, -0.05, 0.0))
arm = box("crankarm", (0, 0, 0.06), (0.02, 0.025, 0.14), M["brass"]); arm.parent = crank
knob = cyl("crankknob", (0.05, 0, 0.13), 0.015, 0.08, M["darkwood"], rot=(0, R(90), 0), v=12); knob.parent = crank
cyl("crankhub", CB + Vector((0.18, -0.05, 0.0)), 0.025, 0.03, M["brass"], rot=(0, R(90), 0), v=16)
CRANK = [(T0, 10.2), (12.9, 17.7)]     # he cranks in these spans
ang = 0.0; t = T0; prev = T0
while t <= T1 + 0.05:
    on = any(a <= t <= b for a, b in CRANK); ang += (2 * math.pi * 2.0 if on else 0) * (t - prev); prev = t
    crank.rotation_euler = (ang, 0, 0); crank.keyframe_insert("rotation_euler", frame=F(t)); t += 0.04
for fc in crank.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
# tripod
for k in range(3):
    a = R(90 + k * 120); foot = Vector((math.cos(a) * 0.45, -1.4 + math.sin(a) * 0.45, 0)); top = CB - Vector((0, 0, 0.22))
    mid = (foot + top) / 2; d = top - foot
    o = cyl(f"leg{k}", mid, 0.022, d.length, M["darkwood"], v=8); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")
box("tripodhead", CB - Vector((0, 0, 0.22)), (0.26, 0.3, 0.05), M["darkwood"])
# whips down to the case while the camera is lifted off: it leaves the tripod in that blur
for o in cam_parts + [arm, knob, crank]: key_vis(o, None, 18.2)
bpy.data.objects["crankhub"].hide_render = False; key_vis(bpy.data.objects["crankhub"], None, 18.2)

# ------------------------------------------------------------------ the open leather case on the lawn, the camera packed inside
CC = Vector((-0.8, -2.35, 0.0))
CW, CL, CH = 0.62, 0.5, 0.34          # width (x), depth (y), height
box("case_floor", CC + Vector((0, 0, 0.02)), (CW, CL, 0.04), M["leather"])
for sgn in (1, -1):
    box(f"case_x{sgn}", CC + Vector((sgn * CW / 2, 0, CH / 2)), (0.03, CL, CH), M["leather"])
    box(f"case_y{sgn}", CC + Vector((0, sgn * CL / 2, CH / 2)), (CW, 0.03, CH), M["leather"])
    box(f"case_strap{sgn}", CC + Vector((sgn * 0.18, CL / 2 + 0.02, CH / 2)), (0.05, 0.012, CH + 0.01), M["darkwood"])
box("case_lin", CC + Vector((0, 0, 0.045)), (CW - 0.04, CL - 0.04, 0.01), M["lining"])
for sgn in (1, -1):   # brass-edged rim round the opening
    box(f"case_rimx{sgn}", CC + Vector((sgn * CW / 2, 0, CH)), (0.045, CL + 0.03, 0.02), M["darkwood"])
    box(f"case_rimy{sgn}", CC + Vector((0, sgn * CL / 2, CH)), (CW + 0.03, 0.045, 0.02), M["darkwood"])
# the camera lying in the case, lens up at us
pc = CC + Vector((0.04, -0.1, 0.13))
box("pcam", pc, (0.34, 0.27, 0.2), M["wood"], bevel=0.012)
cyl("plens", pc + Vector((0, -0.02, 0.13)), 0.07, 0.06, M["brass"], v=32)
cyl("plensg", pc + Vector((0, -0.02, 0.161)), 0.055, 0.005, M["lensglass"], v=32)
cyl("pspool", pc + Vector((-0.23, 0.0, -0.02)), 0.08, 0.06, M["darkwood"], rot=(0, R(90), 0), v=24)
# the lid: hinged on the far (-y) edge, open back flat on the lawn, swings shut over the lens at the end
lid = bpy.data.objects.new("lidhinge", None); s.collection.objects.link(lid); lid.location = CC + Vector((0, -CL / 2, CH))
lp = [box("lid_top", (0, CL / 2, 0.02), (CW + 0.01, CL + 0.01, 0.03), M["leather"]),
      box("lid_lin", (0, CL / 2, 0.0), (CW - 0.04, CL - 0.04, 0.01), M["lining"]),
      box("lid_handle", (0, CL / 2, 0.06), (0.16, 0.03, 0.04), M["darkwood"])]
for sgn in (1, -1): lp.append(box(f"lid_side{sgn}", (sgn * CW / 2, CL / 2, -0.04), (0.03, CL, 0.08), M["leather"]))
for o in lp: o.parent = lid
SHUT = 21.25
for t, a in ((T0, -178), (20.55, -178), (20.8, -150), (SHUT - 0.06, -25), (SHUT, 0), (SHUT + 0.05, -3), (SHUT + 0.1, 0)):
    lid.rotation_euler = (R(a), 0, 0); lid.keyframe_insert("rotation_euler", frame=F(t))
for c in lid.animation_data.action.fcurves:
    for kp in c.keyframe_points: kp.interpolation = "BEZIER"

# ------------------------------------------------------------------ the family walking in circles (centre (0.3, 3.0), radius 1.15), counter-clockwise
CEN, RAD = Vector((0.3, 3.0)), 1.15
def circler(a0, t0, t1, rad=RAD, speed=0.85):
    n = int((t1 - t0) * speed / (2 * math.pi * rad) * 24) + 2
    pts = [(CEN.x + math.cos(a0 + k * 2 * math.pi / 24) * rad, CEN.y + math.sin(a0 + k * 2 * math.pi / 24) * rad) for k in range(1, n + 1)]
    return walker((CEN.x + math.cos(a0) * rad, CEN.y + math.sin(a0) * rad), [(t0, t1, pts)])
ADOLPHE = circler(R(0), T0 - 1.5, T1 + 0.5, speed=0.95)
SARAH = circler(R(95), T0 - 1.5, T1 + 0.5, rad=1.05, speed=0.8)
JOSEPH = circler(R(185), T0 - 1.5, T1 + 0.5, rad=1.2, speed=0.85)
HARRIET = circler(R(275), T0 - 1.5, T1 + 0.5, rad=1.1, speed=0.9)
# Louis: behind the camera cranking; steps out to call to them; back to the crank; then to the case
LOUIS = walker((0.12, -2.0), [(10.15, 10.55, [(0.62, -1.75)]), (12.55, 12.95, [(0.12, -2.0)]), (17.75, 18.6, [(-0.45, -2.7), (-0.8, -3.3)])])

CS = {"louis": 1.06, "adolphe": 0.97, "sarah": 0.9, "joseph": 0.95, "harriet": 0.92}
card("louis_G", path=LOUIS, scale=CS["louis"], t0=T0, t1=T1, emis=0.4)
card("adolphe_G", path=ADOLPHE, scale=CS["adolphe"], t0=T0, t1=T1, emis=0.4)
card("sarah_G", path=SARAH, scale=CS["sarah"], t0=T0, t1=T1, emis=0.4)
card("joseph_G", path=JOSEPH, scale=CS["joseph"], t0=T0, t1=T1, emis=0.4)
card("harriet_G", path=HARRIET, scale=CS["harriet"], t0=T0, t1=T1, emis=0.4)

# ------------------------------------------------------------------ camera
cam, E = camera()
LP = lambda t: LOUIS(t) + Vector((0, 0, 1.6))
FAM = Vector((0.3, 3.0, 1.05))
LENS = CB + Vector((0, 0.36, 0.02))
cam_keys(cam, E, [
    (5.0, (0.03, -0.62, 1.36), LENS, LENS, 30, 2.0),                                        # the lens, out of the white
    (6.1, (0.75, -0.75, 1.48), CB + Vector((0, 0.05, 0.05)), CB, 26, 2.4),                    # round the right side: the wood, the crank
    (7.3, (1.45, -2.15, 1.62), Vector((0.1, -1.75, 1.45)), LP(7.3), 26, 2.6),                 # Louis cranking, side on
    (8.7, (0.95, -3.55, 1.85), Vector((0.25, 0.2, 1.25)), LP(8.7), 24, 3.2),                  # over his shoulder: the family on the lawn
    (9.9, (0.8, -3.35, 1.8), Vector((0.25, 1.2, 1.15)), FAM, 26, 3.5),
    (10.55, (1.75, -0.55, 1.6), Vector((0.55, -1.75, 1.55)), LP(10.6), 30, 2.4),              # he steps out and shouts to them
    (11.5, (1.6, -0.45, 1.58), Vector((0.55, -1.8, 1.6)), LP(11.5), 32, 2.4),
    (11.85, (1.45, -0.6, 1.5), FAM + Vector((0.2, 0, 0.1)), FAM, 30, 3.0, 2),                 # whip to them: Harriet looks right at us
    (12.45, (1.25, -0.5, 1.45), FAM + Vector((0, 0, 0.1)), FAM, 32, 3.2),
    (13.05, (0.6, -2.35, 1.85), FAM + Vector((0, 0, 0.0)), FAM, 30, 4.0),
    (13.4, (0.25, -1.4, 1.66), FAM + Vector((0, 0, -0.05)), FAM, 30, 5.0),                   # over the camera...
    (13.7, (0.0, -0.95, 1.36), FAM + Vector((0, 0, -0.1)), FAM, 30, 6.0),                     # ...into its lens: the film
    (16.5, (0.0, -0.85, 1.36), FAM + Vector((0, 0, -0.1)), FAM, 31, 6.0),
    (17.3, (1.3, -2.9, 1.95), Vector((0.15, -0.6, 1.25)), CB, 24, 4.0),                       # out wide: Louis cranking the last turns
    (17.95, (1.9, -4.0, 2.1), Vector((-0.1, -1.4, 1.1)), CB, 22, 4.0),
    (18.18, (0.9, -2.3, 1.0), Vector((-0.8, -3.15, 1.25)), LP(18.4), 18, 3.0, -4),             # swing round in front of the case, clear of Louis
    (18.4, (-0.82, -2.15, 0.31), Vector((-0.8, -3.15, 0.95)), LP(18.6), 16, 3.0, -8),          # whip down into the case, looking up at him
    (19.6, (-0.81, -2.16, 0.3), Vector((-0.8, -3.15, 1.0)), LP(19.6), 16, 3.0, -4),
    (20.6, (-0.8, -2.17, 0.29), Vector((-0.8, -3.15, 1.02)), LP(20.6), 16, 3.0, -2),
    (21.6, (-0.8, -2.18, 0.28), Vector((-0.8, -3.15, 1.02)), LP(21.0), 16, 3.0, 0),
])
shake(E, 18.35, 18.75, 0.03, scale=1.2)
shake(E, SHUT - 0.02, SHUT + 0.25, 0.03, scale=0.8)
veil(cam, [(5.0, 1.0), (5.12, 1.0), (5.55, 0.0)], col=(0.98, 0.97, 0.94))       # out of the white film flash
for tt, v in ((17.98, 0.4), (18.06, 0.12), (18.28, 0.12), (18.32, 0.0), (18.46, 0.0), (18.52, 0.12), (18.58, 0.4)):                   # short shutter through the whip: no smeared double face
    bpy.context.scene.render.motion_blur_shutter = v; bpy.context.scene.keyframe_insert("render.motion_blur_shutter", frame=F(tt))
finalize(cam, E, "G", samples=8, res=(432, 768), exposure=0.3, glare=1.0)
