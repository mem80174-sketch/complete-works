
s=open('trig.py').read().split('\n')
s = s[:79] + s[94:]
open('trig.py','w').write('\n'.join(s))
