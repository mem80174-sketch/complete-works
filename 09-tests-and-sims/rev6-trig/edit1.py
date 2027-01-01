
s=open('trig.py').read()
a=s.index('def normal_c_center')
b=s.index('def half_t')
s=s[:a]+'''def normal_c_center():
    return bez((4.0, 80.0), (8.0, 76.0), (8.5, 69.0), (7.5, 63.5), 40)

def reverse_c_center():
    return bez((4.0, 80.0), (8.0, 76.0), (8.5, 69.0), (7.5, 63.5), 40)

'''+s[b:]
s=s.replace('def blade(center, half_t, rib=0.0):','def blade(center, half_t, rib=0.0, kind="normal"):')
old_start=s.index('    fr, bk = [], []')
old_end=s.index('    return fr, bk')+len('    return fr, bk')
s=s[:old_start]+'''    fr, bk = [], []
    N = len(center) - 1
    for i, p in enumerate(center):
        n = normal_at(center, i)   # points to the back (grip) side
        u = i / N
        if kind == "normal":
            back_off = 2.2 + 1.8 * math.sin(math.pi * u)
            front_off = 3.2 - 0.6 * u
        else:
            back_off = 2.4 - 0.5 * u
            front_off = 2.4 + 2.6 * math.sin(math.pi * u)
        bk.append(tuple(np.array(p) + n * back_off))
        fr.append(tuple(np.array(p) - n * front_off))
    return fr, bk'''+s[old_end:]
s=s.replace('fr, bk = blade(c, half_t)','fr, bk = blade(c, half_t, kind=kind)')
open('trig.py','w').write(s)
