import json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import model as M, solar as SO
md = 26000/(343*M.G0); of=2.3; mf=md/(1+of); mo=md-mf
Pr = (mf*1.3*5e6/810 + mo*1.3*5e6/1141)/0.6
p, isp = M.prop('methane', 9.7e6, 16); mdm = 9e5/(311*M.G0)
mm = M.KCH*M.chamber_mass(p, mdm, 9.7e6, 16)+M.turbopump_mass(p, mdm, 9.7e6)
h, hi = M.prop('hydrogen', 20.6e6, 69)
S = M.Stage(); e = M.elec(S)
sol = SO.run()
V = dict(rutherford_kW=Pr/1e3, rutherford_published=74, merlin_class_kg=mm, merlin_published=470,
         rs25_isp=hi, rs25_published=452.3, sla_W_m2=sol['sla']['W_m2'], sla_published_room=375,
         energy_check=e['Ewh']*3600/(e['P']*S.tb), diamond_T=SO.fresnel(2.42), flat_W_kg=sol['rows'][0]['W_kg'])
assert abs(V['energy_check']-1)<1e-9
json.dump(V, open('raw/validation.json','w'), indent=1); print(V)
