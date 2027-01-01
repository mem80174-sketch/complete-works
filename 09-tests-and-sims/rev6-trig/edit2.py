
s=open('trig.py').read()
a=s.index('def normal_c_center')
b=s.index('def trigger(')
s=s[:a]+'''def bez(p0, p1, p2, p3, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return [tuple(x) for x in ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)]

def chain(segs, n=20):
    out = []
    for k, sg in enumerate(segs):
        pts = bez(*sg, n)
        out += pts if k == 0 else pts[1:]
    return out

# edge curves in (f, h). Back = rear spine (grip side), front = finger face.
NORMAL = dict(
    back=chain([((0.0, 79.0), (0.2, 74.5), (1.2, 69.0), (2.6, 63.5))]),
    front=chain([((7.2, 79.5), (5.6, 75.5), (5.4, 70.0), (7.4, 64.5)),
                 ((7.4, 64.5), (8.2, 62.2), (6.4, 60.6), (4.4, 60.2)),
                 ((4.4, 60.2), (3.6, 60.0), (2.9, 60.8), (2.6, 63.5))]),
)
REVERSE = dict(
    back=chain([((0.0, 79.0), (-0.6, 74.0), (-0.2, 69.0), (1.2, 64.5)),
                ((1.2, 64.5), (1.8, 62.6), (3.2, 61.6), (4.6, 61.8)),
                ((4.6, 61.8), (5.6, 62.0), (6.4, 62.8), (6.8, 64.2))]),
    front=chain([((7.2, 79.5), (11.0, 76.0), (11.4, 69.0), (6.8, 64.2))]),
)

def trigger(kind="normal"):
    d = NORMAL if kind == "normal" else REVERSE
    return None, d["front"], d["back"]

def rib_line(bk, kind="normal"):
    pts = np.array(bk, float)
    out = []
    m = len(pts)
    for i in range(2, m - 2):
        t = pts[min(i + 1, m - 1)] - pts[max(i - 1, 0)]
        t /= np.hypot(*t)
        n = np.array([-t[1], t[0]])
        if n[0] > 0: n = -n
        out.append(tuple(pts[i] + n * 1.5))
    return out

'''+s[b:]
# drop old trigger definition if duplicated
i=s.index('def trigger(kind="normal"):', s.index('def rib_line'))
open('trig.py','w').write(s)
print(s[i:i+400])
