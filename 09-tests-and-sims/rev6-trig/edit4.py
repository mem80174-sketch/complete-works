
s = open('trig.py').read()
a = s.index('def outline')
b = s.index('def rib')
s = s[:a] + '''def outline(kind="normal"):
    if kind == "normal":
        back = chain([((-4.6, 80.4), (-5.2, 75.0), (-4.4, 69.0), (-3.0, 63.5))])
        tip = chain([((-3.0, 63.5), (-2.6, 60.8), (-0.4, 59.6), (1.8, 60.0)),
                     ((1.8, 60.0), (3.6, 60.4), (4.6, 61.6), (4.4, 63.4))])
        front = chain([((4.4, 63.4), (3.4, 68.0), (3.0, 73.0), (5.4, 78.6))])
        hub = _hub_arc(-40, -210, 30)
        return back + tip + front[::-1] + hub
    else:
        back = chain([((-4.6, 80.4), (-5.4, 75.0), (-5.0, 69.5), (-3.6, 65.0)),
                      ((-3.6, 65.0), (-2.8, 62.6), (-0.8, 61.2), (1.4, 61.4)),
                      ((1.4, 61.4), (3.0, 61.6), (4.2, 62.6), (4.6, 64.0))])
        front = chain([((4.6, 64.0), (9.0, 68.0), (9.4, 74.0), (5.6, 78.8))])
        hub = _hub_arc(-38, -210, 30)
        return back + front[::-1] + hub

def trigger_outline(kind="normal"):
    return outline(kind)

''' + s[b:]
open('trig.py','w').write(s)
