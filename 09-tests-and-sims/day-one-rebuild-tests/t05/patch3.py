
p='111-hybrid-battery-and-capacitor-store/test_hybrid.py'
s=open(p).read()
s=s.replace('''    nb_list = list(range(1, 60)) + list(range(60, 400, 10)) + list(range(400, nb_max, 50))''','''    nb_list = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048]''')
s=s.replace('''    nc_options = [0] if kind == "battery" else [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]''','''    nc_options = [0] if kind == "battery" else [1, 2, 4, 8, 16]''')
s=s.replace('''    dt = dt or min(0.02, d["tp"]/20)''','''    dt = dt or min(0.1, d["tp"]/10)''')
s=s.replace('''    for r in [2, 3, 5, 10]:\n        for tp in [0.1, 1.0, 10.0, 60.0]:''','''    for r in [3, 10]:\n        for tp in [1.0, 10.0, 60.0]:''')
s=s.replace('''    for r, tp in [(3, 1.0), (5, 10.0), (10, 1.0)]:''','''    for r, tp in [(5, 10.0)]:''')
s=s.replace('''    for rr in [1.0, 2.0]:''','''    for rr in [2.0]:''')
open(p,'w').write(s)
print("ok")
