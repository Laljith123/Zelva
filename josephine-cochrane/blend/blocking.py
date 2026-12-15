"""Where everyone stands and walks (world metres, floor z=0). Shared by the scene files.
Walks follow a polyline at constant speed with eased starts and stops (trapezoid speed), so feet can stay planted."""
from mathutils import Vector

def walker(start, walks):
    """walks: [(t0, t1, [(x, y), ...])]; the first point of each walk is where the previous one ended"""
    segs = []
    pos = Vector((*start, 0))
    for t0, t1, pts in walks:
        P = [pos.copy()] + [Vector((x, y, 0)) for x, y in pts]
        L = [0.0]
        for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
        segs.append((t0, t1, P, L)); pos = P[-1].copy()

    def at(P, L, d):
        for i in range(len(P) - 1):
            if d <= L[i + 1] or i == len(P) - 2:
                k = 0 if L[i + 1] == L[i] else (d - L[i]) / (L[i + 1] - L[i])
                return P[i].lerp(P[i + 1], max(0, min(1, k)))

    def dist(T, total, u):
        # trapezoid speed: accelerate for a seconds, cruise, decelerate for a seconds
        a = min(0.38, T / 3); v = total / (T - a)
        t = u * T
        if t < a: return 0.5 * v / a * t * t
        if t > T - a: r = T - t; return total - 0.5 * v / a * r * r
        return 0.5 * v * a + v * (t - a)

    def path(t):
        p = Vector((*start, 0))
        for t0, t1, P, L in segs:
            if t < t0: return p
            if t <= t1: return at(P, L, dist(t1 - t0, L[-1], (t - t0) / (t1 - t0)))
            p = P[-1].copy()
        return p
    return path

# ---------------------------------------------------------------- scene A: house, yard and shed (0 s .. 41.9 s)
JO_A = walker((3.9, 1.55), [
    (3.4, 4.55, [(2.4, 1.55)]),                                    # hurries in at the crash
    (4.75, 5.9, [(1.3, 1.85)]),                                    # "No! That's the family china!"
    (9.2, 11.6, [(-0.4, 2.9), (-1.95, 3.55)]),                    # to the china dresser
    (13.45, 18.3, [(-0.6, 2.05), (3.0, 1.55), (4.3, 2.2)]),        # talks while she strides out to the hall portrait
    (20.3, 21.9, [(5.9, 2.2)]),                                    # to the hall table with the bills
    (23.7, 28.6, [(7.5, 1.55), (10.6, 1.55), (11.55, 2.85)]),      # out the back door, across the yard, into the shed
    (31.55, 32.6, [(12.55, 2.1)]),                                 # to the machine
])
MAID_A = walker((-0.3, 3.95), [])
GEORGE_A = walker((13.95, 2.3), [])

MACHINE_A = Vector((13.1, 2.45, 0))

# ---------------------------------------------------------------- scene B: the 1893 World's Fair hall (41.8 s .. end)
JO_B = walker((-1.05, 1.45), [
    (50.9, 51.7, [(-0.8, 1.3)]),                                  # steps forward with the chipped plate
])
JUDGE_B = walker((2.1, 0.6), [
    (45.9, 46.9, [(0.75, 1.2)]),                                  # walks up to the machine with the blue ribbon
    (48.0, 49.2, [(1.7, 2.75)]),                                   # steps back to clap
])
CHEF_B = walker((2.9, 1.0), [
    (48.15, 49.05, [(1.05, 1.4)]),                                 # hurries in, delighted
])
MACHINE_B = Vector((0.0, 2.1, 0.3))                               # the big fair machine stands on a low stage (top at z 0.3)
CROWD_B = [  # (x, y, variant, facing)  facing -1 = looks left, +1 = looks right
    (-2.3, 1.1, "gent", 1), (-2.9, 2.1, "lady", 1), (-2.0, 3.0, "gent2", 1), (-3.4, 3.4, "lady2", 1),
    (2.5, 2.2, "lady2", -1), (3.0, 3.2, "gent", -1), (2.2, 3.6, "lady", -1), (3.6, 1.6, "gent2", -1),
    (-1.0, 4.4, "lady", 1), (0.6, 4.6, "gent2", -1), (1.6, 4.3, "gent", -1), (-1.9, 4.9, "gent2", 1),
]
