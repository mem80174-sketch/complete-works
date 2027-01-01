
s=open('trig.py').read()
a=s.index('def bumper(')
b=s.index('def draw_trigger')
s=s[:a]+'''def bumper(hc, proud):
    # curved bumper in side profile: upper end follows the shoulder outline,
    # the face rounds forward then curves down and back toward the handle.
    top = hc + 4.0
    face = chain([((proud - 6.0, top), (proud - 1.0, top + 0.2), (proud + 0.6, hc - 0.5), (proud - 2.4, hc - 4.2)),
                  ((proud - 2.4, hc - 4.2), (proud - 4.0, hc - 6.2), (proud - 6.4, hc - 6.6), (proud - 7.6, hc - 5.2))])
    rear = chain([((proud - 8.2, hc - 4.6), (proud - 7.2, hc - 1.0), (proud - 6.8, top - 2.0), (proud - 8.4, top - 0.6))])
    return face + rear

'''+s[b:]
open('trig.py','w').write(s)
f=open('fig3.py').read()
f=f.replace("for hc_, pr_ in ((96.8, 6.4), (88.2, 8.0)):", "for hc_, pr_ in ((97.4, 7.2), (88.6, 8.6)):")
open('fig3.py','w').write(f)
