"""The PLM compartment coach from the station scene, shared by the train (T) and Paris (P) scenes. Set coachlib.M first."""
import bpy, math
from mathutils import Vector
from lib import box, cyl, sphere, emit
R = math.radians
M = {}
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

