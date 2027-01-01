"""Rev 4 controller geometry (pure math, shared by CAD plates and Blender). All lengths mm.
Frame: x lateral (right +), y forward (toward screen), z up (face normal). Grips hang below the pods like handles,
raked back toward the player by 19.0 deg and splayed outward by 12.5288 deg (inverted V in front elevation).
"""
import math, json
C = json.load(open("/workspace/legal/private-concepts/rev4-precision-cad-2026-12-12/rev4_coords.json"))["controller"]
PHI = math.radians(C["splay_deg"]); RHO = math.radians(C["rake_deg"])
STICK_X = C["stick_spacing"] / 2.0
THIN, STD = C["thin"], C["std"]; A0, B0 = C["core_a"], C["core_b"]
CLIP = {"S": 0.0, "M": C["clipM"], "L": C["clipL"]}
W_TOP, W_BOT = 8.0, 113.0          # grip tube extent along the axis from the pod center
W_BUMP, W_TRIG, W_UP = -3.0, 13.0, 26.0
W_LOWER = [W_UP + C["btn_pitch"] * k for k in (1, 2, 3)]
THETA = C["pointer_angle_deg"]
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def mul(a, k): return tuple(x * k for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def unit(a):
    n = math.sqrt(dot(a, a)); return tuple(x / n for x in a)
def grip_frame(s):
    d = unit((s * math.tan(PHI), -math.tan(RHO), -1.0))
    vf = unit(sub((0, 1, 0), mul(d, dot((0, 1, 0), d))))
    uo = unit(cross(vf, d))
    if uo[0] * s < 0: uo = mul(uo, -1)
    return d, vf, uo
def axis_pt(s, w):
    d, _, _ = grip_frame(s); return add((s * STICK_X, 0.0, 0.0), mul(d, w))
def swell(w):
    t = (w - W_TOP) / (W_BOT - W_TOP)
    return 1.0 + 0.06 * math.sin(math.pi * min(max(t, 0), 1)) - 0.10 * max(0.0, t - 0.8) / 0.2
def axes_at(w, clip="M", panel=THIN):
    k = swell(w)
    return (A0 + panel + CLIP[clip]) * k, (B0 + CLIP[clip]) * k
def radial(s, c_deg):
    d, vf, uo = grip_frame(s); c = math.radians(c_deg)
    return add(mul(uo, math.sin(c)), mul(vf, math.cos(c)))
def surf_pt(s, w, c_deg, clip="M", panel=THIN, lift=0.0):
    d, vf, uo = grip_frame(s); c = math.radians(c_deg)
    a, b = axes_at(w, clip, panel)
    x, y = a * math.sin(c), b * math.cos(c)
    n = math.hypot(x / a ** 2, y / b ** 2)
    nx, ny = x / a ** 2 / n, y / b ** 2 / n
    p = add(axis_pt(s, w), add(mul(uo, x + nx * lift), mul(vf, y + ny * lift)))
    nrm = add(mul(uo, nx), mul(vf, ny))
    return p, nrm
def pod_frame(s):
    n = unit((-s * math.tan(math.radians(C["pod_vcant_deg"])), -math.tan(math.radians(C["pod_tilt_deg"])), 1.0))
    ex = unit(sub((1, 0, 0), mul(n, dot((1, 0, 0), n))))
    ey = cross(n, ex)
    return (s * STICK_X, 0.0, 0.0), ex, ey, n

TRIG_R, BUMP_R = 34.0, 31.0
def trig_center(s): return add(axis_pt(s, W_TRIG), mul(radial(s, THETA), TRIG_R))
def bump_center(s): return add(add(axis_pt(s, W_BUMP), mul(radial(s, THETA), BUMP_R)), (0, 0, 5.0))
def cluster_frame(s):
    d, vf, uo = grip_frame(s); c = math.radians(THETA)
    r = unit(add(mul(uo, math.sin(c)), mul(vf, math.cos(c)))); t = unit(cross(d, r))
    if t[0] * s < 0: t = mul(t, -1)
    return t, r, d
def bridge_z(x): return -14.0 + 12.0 * (1.0 - (x / STICK_X) ** 2)
