
s=open('trig.py').read()
s=s.replace('''    if rib_on:
        S.line([M(f, h) for f, h in rib(kind)], lw=1.4, z=5.6)''', '''    if rib_on:
        rl = rib(kind)
        S.line([M(f, h) for f, h in rl], lw=1.4, z=5.6)
        S.line([M(f - RIB_T, h) for f, h in rl], lw=1.4, z=5.6)''')
s=s.replace("PIN_D = 3.0", "PIN_D = 3.0\nRIB_T = 1.6")
open('trig.py','w').write(s)
