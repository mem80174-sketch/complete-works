import sys, os, json, csv
os.umask(0o077)
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H,'..','116-super-battery'))
from more import *
t=mission('truck')
M0=best_mix(t,P,'ALS'); D0=diesel_hybrid(t,P)
o=dict(sofc_heat_kW=M0['sofc_heat_kW'], diesel_heat_kW=D0['sofc_heat_kW'],
       als_surface_loss_kW=M0['standby_kW'], gem_break_even_Whkg=chem('ALS',P)['cell']*0.73)
json.dump(o, open(os.path.join(H,'private.json'),'w'), indent=1)
R='/workspace/legal/day-one-rebuild-2026-12-29/'
rows=[]; owed=[]
for it in csv.DictReader(open(R+'tests/all-things/ITEMS.csv')):
    if it['kind'] not in ('dossier','candidate'): continue
    k=it['id']
    if it['weapon_excluded']=='yes':
        rows.append((k,it['name'],'names only','Weapon-adjacent; names only')); continue
    if it['private']!='yes' and it['weapon_excluded']=='no': continue
    if k=='139': rows.append((k,it['name'],'modeled','Heat signature of SOFC versus diesel and Al-S surface loss'))
    elif k=='181': rows.append((k,it['name'],'modeled','Break-even storage Wh/kg for the GEM craft'))
    elif k=='059': rows.append((k,it['name'],'modeled','Control layer preheat scheduling as in combos.py 006'))
    elif k in ('127','176','138'): rows.append((k,it['name'],'conceptual','Conceptual power source; storage would buffer its output'))
    elif k in ('137','140','172','171','146','147','148','149','150','151','152','153','154','155','156','157','158','159','160','161','182'):
        rows.append((k,it['name'],'owed','Possible material or power-user pairing'))
        owed.append(('Super-battery',it['name'],'both','Possible material or power-user pairing','private'))
    else: rows.append((k,it['name'],'not modeled','No storage link found for '+it['name']))
with open(os.path.join(H,'combination-screen-private.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['n','name','status','reason']); w.writerows(rows)
with open(os.path.join(H,'COMBOS-OWED-private.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','partner','direction','why_relevant','source']); w.writerows(owed)
print(o, len(owed))
