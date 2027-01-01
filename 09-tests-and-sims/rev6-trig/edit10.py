
s=open('trig.py').read()
s=s.replace("HUB = (1.2, 83.2)", "HUB = (1.2, 81.6)")
s=s.replace("HUB_R = 5.8", "HUB_R = 5.0")
a=s.index('def bumper(')
b=s.index('def draw_trigger')
s=s[:a]+'''def bumper(hc, proud):
    # curved bumper side profile, stair-stepped like the shoulder: the upper part sits
    # forward, and the face rounds down and back toward the handle at its lower end.
    top = hc + 3.4
    face = chain([((proud - 5.5, top), (proud - 1.2, top + 0.1), (proud + 0.4, hc + 0.6), (proud - 0.4, hc - 2.2)),
                  ((proud - 0.4, hc - 2.2), (proud - 1.2, hc - 4.0), (proud - 3.4, hc - 5.2), (proud - 5.2, hc - 4.6))])
    bot = chain([((proud - 5.2, hc - 4.6), (proud - 6.6, hc - 4.2), (proud - 7.2, hc - 3.2), (proud - 7.0, hc - 2.0))])
    rear = chain([((proud - 7.0, hc - 2.0), (proud - 6.6, hc + 0.8), (proud - 6.4, top - 1.2), (proud - 7.4, top - 0.2))])
    return face + bot + rear

'''+s[b:]
open('trig.py','w').write(s)
