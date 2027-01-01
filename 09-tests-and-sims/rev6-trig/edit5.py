
s = open('trig.py').read()
s = s.replace("hub = _hub_arc(-40, -210, 30)", "hub = _hub_arc(-40, -151, 30)")
s = s.replace("hub = _hub_arc(-38, -210, 30)", "hub = _hub_arc(-38, -151, 30)")
open('trig.py','w').write(s)
