
import math
import numpy as np

def bez(p0, p1, p2, p3, n=24):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return [tuple(x) for x in ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)]

def chain(segs, n=22):
    out = []
    for k, sg in enumerate(segs):
        pts = bez(*sg, n)
        out += pts if k == 0 else pts[1:]
    return out

HUB = (1.2, 79.6)
HUB_R = 5.0
PIN_D = 3.0
RIB_T = 1.6
BOSS_R = 3.5

def hub_arc(a0, a1, n=28):
    t = np.radians(np.linspace(a0, a1, n))
    return [(HUB[0] + HUB_R * math.cos(u), HUB[1] + HUB_R * math.sin(u)) for u in t]

def ang(p):
    return math.degrees(math.atan2(p[1] - HUB[1], p[0] - HUB[0]))

def trigger_outline(kind="normal"):
    if kind == "normal":
        # back spine: from hub lower-back, down, slightly toward the grip, then rounded tip curling back
        back = chain([((0.0, 76.0), (-0.6, 71.5), (-0.2, 66.0), (1.2, 61.6))])
        tip = chain([((1.2, 61.6), (1.8, 59.2), (4.2, 58.4), (6.2, 59.2)),
                     ((6.2, 59.2), (7.4, 59.8), (7.6, 61.2), (7.2, 62.400000000000006))])
        # finger face concave toward the finger, lower end curling back toward the handle
        front = chain([((7.2, 62.400000000000006), (5.6, 67.0), (5.8, 71.6), (8.0, 76.2))])
    else:
        # reverse-C: belly toward the finger, tip curling back toward the grip
        back = chain([((0.0, 76.0), (-0.8, 71.0), (-0.4, 66.0), (1.4, 62.2)),
                      ((1.4, 62.2), (2.2, 60.2), (4.4, 59.4), (6.2, 60.2))])
        front = chain([((6.2, 60.2), (10.4, 64.4), (10.6, 71.2), (7.8, 76.4))])
        tip = []
    a_front = ang(front[-1]) % 360
    a_back = ang(back[0]) % 360
    # sweep from the front root counter-clockwise over the top of the hub to the back root
    end = a_back if a_back > a_front else a_back + 360
    hub = hub_arc(a_front, end, 36)
    return back + tip + front + hub

def rib(kind="normal"):
    if kind == "normal":
        return chain([((0.9, 74.4), (0.5, 70.4), (0.8, 66.2), (1.8, 62.400000000000006))])
    return chain([((0.9, 74.4), (0.3, 70.2), (0.6, 66.0), (1.8, 62.8))])

def bumper(hc, proud):
    # curved bumper side profile, stair-stepped like the shoulder: the upper part sits
    # forward, and the face rounds down and back toward the handle at its lower end.
    top = hc + 3.4
    face = chain([((proud - 5.5, top), (proud - 1.2, top + 0.1), (proud + 0.4, hc + 0.6), (proud - 0.4, hc - 2.2)),
                  ((proud - 0.4, hc - 2.2), (proud - 1.2, hc - 4.0), (proud - 3.4, hc - 5.2), (proud - 5.2, hc - 4.6))])
    bot = chain([((proud - 5.2, hc - 4.6), (proud - 6.6, hc - 4.2), (proud - 7.2, hc - 3.2), (proud - 7.0, hc - 2.0))])
    rear = chain([((proud - 7.0, hc - 2.0), (proud - 6.6, hc + 0.8), (proud - 6.4, top - 1.2), (proud - 7.4, top - 0.2))])
    return face + bot + rear

def draw_trigger(S, M, kind="normal", sc=1.0, rib_on=True, bosses=True):
    """M maps (f, h) to sheet coords. sc = sheet px per mm, used for circles."""
    o = trigger_outline(kind)
    S.poly([M(f, h) for f, h in o], fc="white", lw=2.2, z=5)
    hx, hy = M(*HUB)
    if bosses:
        S.circ(hx, hy, sc * BOSS_R, fc="none", lw=1.3, z=5.4)
    S.circ(hx, hy, sc * PIN_D / 2, fc="white", lw=1.6, z=5.5)
    # pin center mark
    S.line([(hx - sc * 2.2, hy), (hx + sc * 2.2, hy)], lw=0.8, z=5.6)
    S.line([(hx, hy - sc * 2.2), (hx, hy + sc * 2.2)], lw=0.8, z=5.6)
    if rib_on:
        rl = rib(kind)
        S.line([M(f, h) for f, h in rl], lw=1.4, z=5.6)
        S.line([M(f - RIB_T, h) for f, h in rl], lw=1.4, z=5.6)
    return (hx, hy)

def draw_stop(S, M, kind="normal"):
    """hard over-travel stop: a block on the grip side behind the back spine, with a lug on the trigger."""
    if kind == "normal":
        pts = [(-4.6, 68.5), (-1.2, 68.0), (-1.0, 65.2), (-4.4, 65.6)]
    else:
        pts = [(-4.8, 68.5), (-1.4, 68.0), (-1.2, 65.2), (-4.6, 65.6)]
    S.poly([M(f, h) for f, h in pts], fc="white", lw=1.8, z=5.2, hatch="////")
    return M(-2.8, 66.8)

def draw_bumper(S, M, hc, proud):
    S.poly([M(f, h) for f, h in bumper(hc, proud)], fc="white", lw=1.9, z=4.5)
