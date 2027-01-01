import json
r=json.load(open('effects.json'))
names=list(r['GLL1']['effects'])
print('%-48s'%'effect'+''.join('%11s'%n for n in r))
for k in names:
    print('%-48s'%k[:48]+''.join('%11.3e'%r[n]['effects'][k]['asym'] for n in r))
for key in ['prop_pointmass_dr_km','prop_pointmass_dv_mm_s','prop_pm+deg8+Sun+Moon+SRP_dr_km','prop_pm+deg8+Sun+Moon+SRP_dv_mm_s','horizons_vinf_change_mm_s']:
    print('%-48s'%key+''.join('%11.3f'%r[n][key] for n in r))
for k in ['Moon third-body','Sun third-body']:
    print('%-48s'%('trans '+k)+''.join('%11.3e'%r[n]['effects'][k]['trans'] for n in r))
