"""Rev 7 controller geometry (numpy port of the frame math in rev7_controller_blender.py)."""
import math, numpy as np
rad = math.radians
CANT, RAKE, TWIST, FACE_IN, FACE_BACK = 25.0, 19.0, 8.0, 25.0, 16.0
GRIP_L, H_HEAD, HEAD_FWD, FACE_X, TRIM = 100.0, 17.0, 4.0, 43.0, 0.956
FL_R, FL_W, FL_F = 4.6, 3.4, 1.6
FS_H = [57.0, 40.0, 23.0]
def gauss(x, m, s): return math.exp(-((x - m) / s) ** 2)
def flg(h): return gauss(h, 2.2, 4.2)
def hw(h): return TRIM * (13.0 + 0.9 * gauss(h, 52, 20) - 1.3 * gauss(h, 96, 8)) + FL_W * flg(h)
def rb(h): return TRIM * (19.0 + 1.5 * gauss(h, 52, 20) - 2.6 * gauss(h, 95, 8)) + FL_R * flg(h)
def rf(h): return TRIM * (17.4 - 2.0 * sum(gauss(h, c, 5.2) for c in FS_H) - 1.8 * gauss(h, 90, 8)) + FL_F * flg(h)
def cl(h): return (-5.0 * (h / GRIP_L) ** 2, -2.5 * math.sin(math.pi * h / GRIP_L))
def sec2(h, th):
    k = 1.0
    if h < 2.6: k = (1 - ((2.6 - h) / 2.6) ** 2.2) ** (1 / 2.2)
    c = math.cos(th)
    return (k * hw(h) * math.sin(th), k * (rf(h) if c > 0 else rb(h)) * c)
V = np.array
def nrm(v): return v / np.linalg.norm(v)
a = nrm(V([-math.tan(rad(CANT)), math.tan(rad(RAKE)), 1.0]))
f0 = nrm(V([0, 1, 0]) - a * a[1])
inw = np.cross(a, f0)
tw = rad(TWIST)
fw = nrm(f0 * math.cos(tw) + inw * math.sin(tw))
o = np.cross(fw, a)
def face_frame(fi, fb):
    n_ = nrm(V([-math.tan(rad(fi)), -math.tan(rad(fb)), 1.0]))
    Y_ = nrm(V([0, 1, 0]) - n_ * n_[1]); return n_, Y_, np.cross(Y_, n_)
n5, Yf5, Xf5 = face_frame(20.0, 14.0)
n, Yf, Xf = face_frame(FACE_IN, FACE_BACK)
B = V([0.0, 0.0, 0.0])
def gw(lx, ly, h): return B + o * lx + fw * ly + a * h
def C_at(h): cx, cy = cl(h); return gw(cx, cy, h)
Pf5_0 = C_at(100.0) + a * 24.0 + Yf5 * 4.0
B = V([48.0 - Pf5_0[0], -Pf5_0[1], 0.0])
Pf_ = C_at(100.0) + a * H_HEAD + Yf * HEAD_FWD
Pf = V([FACE_X, Pf_[1], Pf_[2]])
def F(x, y, z=0.0): return Pf + Xf * x + Yf * y + n * z
def ring(h, N=48):
    return [gw(*(lambda c, s: (c[0] + s[0], c[1] + s[1]))(cl(h), sec2(h, 2 * math.pi * t / N)), h) for t in range(N)]
def hull(pts):
    pts = sorted(set(map(tuple, np.round(pts, 4)))); 
    def cr(o_, a_, b_): return (a_[0] - o_[0]) * (b_[1] - o_[1]) - (a_[1] - o_[1]) * (b_[0] - o_[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
HS = np.arange(0, 80.01, 2.0)
RINGS = {h: ring(h) for h in HS}
HEAD_PTS = []
for t in range(48):
    p = 2 * math.pi * t / 48
    HEAD_PTS.append(F(34.5 * math.cos(p), 42.0 * math.sin(p), 0.0))
    HEAD_PTS.append(F(34.5 * math.cos(p), 42.0 * math.sin(p), -4.0))
    HEAD_PTS.append(F(0.78 * 34.5 * math.cos(p), 0.78 * 42.0 * math.sin(p), -17.0))
HEAD_PTS += RINGS[80.0]
ZMIN = min(min(p[2] for r in RINGS.values() for p in r), 0)
def edge_poly(i, j):
    """grip silhouette in projection coords (i horizontal, j vertical) using per-slab extremes"""
    L, R = [], []
    for h in HS:
        pts = RINGS[h]; lo = min(pts, key=lambda p: p[i]); hi = max(pts, key=lambda p: p[i])
        L.append((lo[i], lo[j])); R.append((hi[i], hi[j]))
    return L + R[::-1]
def flat(pts, i, j): return [(p[i], p[j]) for p in pts]
if __name__ == "__main__":
    allp = [p for r in RINGS.values() for p in r] + HEAD_PTS
    print("B", B, "Pf", Pf, "zmin", ZMIN)
    print("x", min(p[0] for p in allp), max(p[0] for p in allp), "y", min(p[1] for p in allp), max(p[1] for p in allp), "z", min(p[2] for p in allp), max(p[2] for p in allp))
