
s=open('trig.py').read()
s += '''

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
        S.line([M(f, h) for f, h in rib(kind)], lw=1.4, z=5.6)
    return (hx, hy)

def draw_stop(S, M, kind="normal"):
    """hard over-travel stop: a block on the grip side behind the back spine, with a lug on the trigger."""
    if kind == "normal":
        pts = [(-4.6, 70.5), (-1.2, 70.0), (-1.0, 67.2), (-4.4, 67.6)]
    else:
        pts = [(-4.8, 70.5), (-1.4, 70.0), (-1.2, 67.2), (-4.6, 67.6)]
    S.poly([M(f, h) for f, h in pts], fc="white", lw=1.8, z=5.2, hatch="////")
    return M(-2.8, 68.8)

def draw_bumper(S, M, hc, proud):
    S.poly([M(f, h) for f, h in bumper(hc, proud)], fc="white", lw=1.9, z=4.5)
'''
open('trig.py','w').write(s)
