s = open('test_vehicle.py').read()
s = s.replace('''def veh_sofc(E, P, eta=0.55, fuel="efuel", buffer_frac=0.05, sofc_kwkg=0.10):
    f = E / (eta * LHV[fuel])''', '''def veh_sofc(E, P, eta=0.55, fuel="efuel", buffer_frac=0.05, sofc_kwkg=0.10, avg_frac=1.0):
    """avg_frac: fuel cell sized to this fraction of peak power P; the battery buffer takes the peaks."""
    f = E / (eta * LHV[fuel])''')
s = s.replace('return dict(mass=store + P / sofc_kwkg + buf', 'return dict(mass=store + P * avg_frac / sofc_kwkg + buf')
s = s.replace('"carrier_1200km": dict(E=1200 * 3.0, P=3000.0),', '"carrier_1200km": dict(E=1200 * 3.0, P=1500.0),')
s = s.replace('for P in [20, 50, 200, 1000, 3000]:', 'for P in [20, 50, 200, 1000, 1500]:')
extra = '''
avg = {}
for nm, c in cases.items():
    avg[nm] = {af: veh_sofc(c["E"], c["P"], avg_frac=af)["mass"] for af in [0.25, 0.5, 0.75, 1.0]}
    avg[nm]["LFP"] = veh_battery(c["E"], c["P"])["mass"]; avg[nm]["diesel"] = veh_diesel(c["E"], c["P"])["mass"]
out["sofc_avg_fraction_sweep"] = avg
ces = {}
for kpk in [1.0, 2.0, 3.0, 5.0]:
    E = 1200 * kpk; P = 1500.0
    ces[kpk] = dict(diesel=veh_diesel(E, P)["mass"], LFP=veh_battery(E, P)["mass"], sofc=veh_sofc(E, P, avg_frac=0.5)["mass"], lh2=veh_lh2_pem(E, P)["mass"], al_air=veh_al_air(E, P)["mass"])
out["carrier_kwh_per_km_sweep"] = ces
'''
s = s.replace('json.dump(out, open("results_vehicle.json"', extra + 'json.dump(out, open("results_vehicle.json"', 1)
s = s.replace('print(json.dumps(cost))', 'print(json.dumps(cost))\nprint(json.dumps(avg))\nprint(json.dumps(ces))')
open('test_vehicle.py', 'w').write(s)
print(s.count('avg_frac'))
