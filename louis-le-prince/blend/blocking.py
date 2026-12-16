"""Where everyone stands and walks in the Dijon station sample (world metres, platform z=0).
Platform edge at x=0.95, carriage side at x=1.15, carriage floor z=0.42, the open door at y=0."""
from mathutils import Vector
from blocking_lib import walker

def lifted(path, steps):
    """steps: [(t0, t1, z0, z1)] eased height changes on top of a flat walk (stepping up into the carriage)"""
    def p(t):
        v = path(t).copy(); z = 0.0
        for t0, t1, z0, z1 in steps:
            if t >= t1: z = z1
            elif t > t0: u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u); z = z0 + (z1 - z0) * u
        v.z = z; return v
    return p

LOUIS = lifted(walker((0.45, -5.3), [
    (-0.6, 3.0, [(0.45, -0.55)]),                                   # strides along the train with his case
    (3.62, 4.22, [(0.88, -0.08), (1.12, 0.0), (1.72, 0.05)]),       # up the step and into the compartment
]), [(3.88, 3.98, 0.0, 0.18), (4.02, 4.14, 0.18, 0.42)])
ALBERT = walker((0.0, -6.1), [(-0.6, 3.1, [(-0.05, -1.5)])])          # his brother walks him to the train
PORTER = walker((0.55, -9.6), [])
LADY = walker((-1.3, -8.2), [(-0.6, 5.2, [(-1.5, -14.5)])])           # a passenger walking away down the platform
