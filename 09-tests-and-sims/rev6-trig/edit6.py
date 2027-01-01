
s=open('trig.py').read()
old=s[s.index('    a_front = ang(front[-1])'):s.index('    return back + tip + front + hub')]
new='''    a_front = ang(front[-1]) % 360
    a_back = ang(back[0]) % 360
    # sweep from the front root counter-clockwise over the top of the hub to the back root
    end = a_back if a_back > a_front else a_back + 360
    hub = hub_arc(a_front, end, 36)
'''
s=s.replace(old,new)
s=s.replace("return chain([((1.6, 76.6), (1.2, 72.4), (1.6, 68.0), (2.6, 64.2))])", "return chain([((0.9, 76.4), (0.5, 72.4), (0.8, 68.2), (1.8, 64.4))])")
s=s.replace("return chain([((1.6, 76.6), (1.0, 72.2), (1.4, 68.0), (2.6, 64.6))])", "return chain([((0.9, 76.4), (0.3, 72.2), (0.6, 68.0), (1.8, 64.8))])")
open('trig.py','w').write(s)
