"""Builds the timeline values every part needs from its scene list."""
import os
FPS = int(os.environ.get('FPS', 30))
def seg(scenes):
    return [(n, round(a * FPS) + 1, round(b * FPS)) for n, a, b in scenes]
def dark(scenes, end, extra=()):
    """a quick dip to black at every cut, a fade out at the end"""
    D = []
    for (n0, a0, b0), (n1, a1, b1) in zip(scenes, scenes[1:]):
        D += [(b0 - 0.3, b0, 0.3, 0.0), (a1, a1 + 0.3, 0.0, 0.3)]
    D += list(extra) + [(end - 0.45, end + 1, 0.45, 0.0)]
    return D
