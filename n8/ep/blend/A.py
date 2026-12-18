"""Scene A: the sky over the rainforest, Christmas Eve 1971 (0-6.75 s, then 14.3-18.65 s).
A girl still strapped into a row of three plane seats falls through storm clouds, spinning slowly. Lightning.
Later the canopy rushes up and she drops into a great tree. The camera falls with her the whole way."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector, Matrix
from lib import *
from eset import *
T0, T1 = 0.0, 18.65
s = reset(T0, T1); R = math.radians
AX = Vector((0, 0, 0))
sky((0, 0))
LAND = 18.2
def Z(t):          # the row's height: 14 m/s down through the clouds, into the tree at LAND, a short sink in the branches
    if t < LAND: return 27.0 + 14.0 * (LAND - t)
    return 27.0 - 1.1 * (1 - math.exp(-(t - LAND) / 0.18))
def CAMA(t):       # the camera's angle round her (degrees): it orbits as they fall
    return -55 + 14 * t if t < 10 else 40 + 10 * (t - 14.3)
def YAW(t):        # the row rocks and spins, but keeps her turned toward the lens (within about 55 degrees) so her face stays in view
    if t < 10: return CAMA(t) + 90 + 50 * math.sin(2 * math.pi * t / 5.5)
    return CAMA(t) + 90 + 55 * math.sin(2 * math.pi * (t - 14.3) / 3.2)
def ROT(t): return (R(5 * math.sin(t * 1.3)), R(4 * math.sin(t * 0.9 + 1)), R(YAW(min(t, LAND))))
row = seat_row("fallrow", belts=(0, 1, 2))
for k in range(int(T1 * FPS) + 3):
    t = (k) / FPS; f = k + 1
    row.location = (AX.x, AX.y, Z(t)); row.rotation_euler = ROT(t)
    row.keyframe_insert("location", frame=f); row.keyframe_insert("rotation_euler", frame=f)
SEAT = Vector((-0.47, -0.08, 0.0))     # her place in the row (window seat), feet on the row's floor line
def GIRL(t):
    yw = R(YAW(min(t, LAND))); c, s_ = math.cos(yw), math.sin(yw)
    return Vector((AX.x + c * SEAT.x - s_ * SEAT.y, AX.y + s_ * SEAT.x + c * SEAT.y, Z(t)))
card("girl_A", path=GIRL, scale=0.92, t0=T0, t1=T1, emis=0.35, face=lambda t: YAW(min(t, LAND)) - 90, ride=True)
HEAD = lambda t: GIRL(t) + Vector((0, 0, 1.15))
# the camera falls with her: wide at first, rushing in, orbiting slowly; after the break-up it looks down at the canopy
def OFF(t):
    if t < 7:
        a = R(CAMA(t)); d = 8.0 - 5.6 * min(1, t / 1.6) ** 0.7 - 0.0; h = 2.2 - 1.8 * min(1, t / 1.6)
        return Vector((math.cos(a) * d, math.sin(a) * d, h))
    u = min(1, (t - 14.3) / 3.0); a = R(CAMA(t)); d = 2.6 + 1.2 * u; h = 1.6 + 0.6 * u
    return Vector((math.cos(a) * d, math.sin(a) * d, h))
def CAMZ(t, base):                     # near the end the camera stops above the trees and she drops away from it
    if t < 16.8: return base
    lo = 32.5; return max(base, lo) if t > 17.6 else base + (max(base, lo) - base) * (t - 16.8) / 0.8
K = []
for k in range(0, int(T1 * 10) + 1):
    t = k / 10
    if 6.8 < t < 14.25: continue
    hz = HEAD(t); cp = hz + OFF(t); cp.z = CAMZ(t, cp.z)
    aim = hz.copy() if t < 17.6 else hz.lerp(Vector((0.4, 0.3, 24.0)), min(1, (t - 17.6) / 0.6))
    lens = 20 if t < 0.2 else (26 if t < 7 else 24)
    K.append((t, cp, aim, hz, lens, 4.0))
cam, E = camera(); cam_keys(cam, E, K)
# rain streaks hanging in the air all down the fall line: she drops past them, so they rush upward and the fall reads at once.
# One mesh, fixed in the world for the whole scene; none within 1.2 m of the camera's path, so none sweeps across the lens.
import bmesh
CP = [Vector(k[1]) for k in K]
def near_cam(p):
    for a, b in zip(CP, CP[1:]):
        ab = b - a; u = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9)))
        if (a + ab * u - p).length < 1.2: return True
    return False
random.seed(5); bm = bmesh.new(); placed = 0
while placed < 2600:
    a = random.uniform(0, 2 * math.pi); d = random.uniform(2.2, 13); z = random.uniform(23, Z(0) + 6)
    p = Vector((math.cos(a) * d, math.sin(a) * d, z))
    if near_cam(p): continue
    L = random.uniform(0.9, 1.6); w = 0.012
    vs = [bm.verts.new(p + Vector((dx, dy, dz))) for dz in (0, L) for dx, dy in ((-w, 0), (w, 0), (0, -w), (0, w))]
    bm.faces.new((vs[0], vs[1], vs[5], vs[4])); bm.faces.new((vs[2], vs[3], vs[7], vs[6])); placed += 1
me = bpy.data.meshes.new("rain"); bm.to_mesh(me); bm.free(); rain = bpy.data.objects.new("rain", me); bpy.context.collection.objects.link(rain)
rm = M_("rainm", (0.62, 0.66, 0.72), 0.3); rm.blend_method = "BLEND" if hasattr(rm, "blend_method") else None
rain.data.materials.append(rm); rain.visible_shadow = False
# lightning: a bolt behind her as the camera sees it, the clouds lit up
def campos(t): hz = HEAD(t); return hz + OFF(t)
for tb, seed in ((3.55, 3), (5.4, 7)):
    hz = HEAD(tb); dv = (hz - campos(tb)); dv.z = 0; dv.normalize(); far = hz + dv * 42 + Vector((dv.y, -dv.x, 0)) * (12 if seed == 3 else -16)
    bolt(f"bolt{seed}", far + Vector((0, 0, 70)), far + Vector((0, 0, -90)), tb, 0.18, seed)
    flash(far + Vector((0, 0, 10)), tb, energy=4.0e7, col=(0.8, 0.86, 1.0), dur=0.35, size=6)
# break-up: pieces of the plane tumbling just behind her as the camera sees it (3-7 m past her, never between her and the lens),
# drifting apart from her, so "the plane rips apart" is plain to see. World-fixed offsets, so the slow orbit gives parallax, not popping.
alu = M_("debrisalu", (0.78, 0.79, 0.82), 0.35, 0.8)
paint = M_("debrispaint", (0.75, 0.2, 0.15), 0.5, 0.2)
random.seed(9)
for k in range(9):
    tr = 14.6 + 0.35 * k                      # each piece is placed behind her as seen at its own moment
    dv = HEAD(tr) - campos(tr); dv.z = 0; dv.normalize(); side = Vector((-dv.y, dv.x, 0))
    d = random.uniform(3.2, 6.5); lat = random.uniform(-2.2, 2.2); dz = random.uniform(-1.6, 0.6)
    size = (random.uniform(0.9, 2.2), 0.05, random.uniform(0.5, 1.2))
    o = box(f"piece{k}", (0, 0, 0), size, paint if k % 3 == 0 else alu)
    sp = Vector((random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5)))
    drift = dv * random.uniform(0.3, 0.8) + side * (0.6 if lat > 0 else -0.6) + Vector((0, 0, random.uniform(0.6, 1.4)))
    for j in range(45):
        t = 14.3 + j * 0.1; base = GIRL(min(t, LAND)); base.z = 27.0 + 14.0 * (LAND - t)   # keeps falling into the canopy, no stop
        o.location = base + dv * d + side * lat + Vector((0, 0, dz)) + drift * (t - 14.3); o.rotation_euler = sp * (t - 14.3)
        o.keyframe_insert("location", frame=F(t)); o.keyframe_insert("rotation_euler", frame=F(t))
    key_vis(o, 14.3)
# the landing: leaves and twigs burst up, the camera jolts
debris(Vector((0.2, 0.1, 27.5)), LAND, n=26, speed=5.0, dirv=(0, 0, 1), col=(0.1, 0.25, 0.06), life=1.0, size=0.12)
shake(E, 3.5, 4.2, 0.05); shake(E, 14.3, 16.0, 0.06); shake(E, LAND - 0.05, LAND + 0.4, 0.12)
planned(17.8, 18.65)    # she drops into the leaves
finalize(cam, E, "A", samples=8, res=(288, 512), exposure=0.2)
