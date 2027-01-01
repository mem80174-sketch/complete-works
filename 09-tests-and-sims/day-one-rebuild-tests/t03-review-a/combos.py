import json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import model as M, solar as SO
from scipy.optimize import brentq
S = M.Stage()
base = M.evaluate('gg2', S)['dv']
ref = M.evaluate('two', S)
C = {}
def put(k, note, **res): C[k] = dict(note=note, **res)

# 111 hybrid store: energy cell plus capacitor for the spin-up surge
def hybrid_store(cell='50E', surge=1.5, t=2.0):
    def f(P, E):
        mb = M.battery(P, E, cell)
        mc = 1.58*max(P*(surge-1)*t/3600/13.0, P*(surge-1)/3000)
        return mb + mc + 0.1*P*(surge-1)/1000
    return f
put('111', 'battery and capacitor store on the pump drive',
    dv_50E=M.evaluate('two', S, store=hybrid_store())['dv'],
    dv_Si=M.evaluate('two', S, store=hybrid_store('Si450'))['dv'],
    dv_P45B=M.evaluate('two', S, store=hybrid_store('P45B'))['dv'],
    dv_P45B_surge=M.evaluate('two', S, store=lambda P,E: M.battery(1.5*P, E))['dv'])

# 116 super-battery cascade: fuel cell trickle plus Al-S
def cascade(wkg=130, als=dict(wh=300, c=2, loss=0.1)):
    def f(P, E):
        return M.battery(P, E, als) + 0.05*P/wkg
    return f
put('116', 'Super-battery cascade driving the pump',
    dv=M.evaluate('two', S, store=cascade())['dv'],
    dv_als5C=M.evaluate('two', S, store=cascade(als=dict(wh=300, c=5, loss=0.1)))['dv'],
    als_breakeven_whkg=brentq(lambda x: M.evaluate('two', S, cell=dict(wh=x, c=10, loss=0.1))['dv']-base, 50, 1e4))

# 126 fuel mixes
fuels = {}
for fu in ('methane','hydrogen','propane','ammonia','ethanol'):
    T = M.Stage(fuel=fu, dryf=0.10*(833/M.prop(fu,3e6,100)[0]['rho_bulk'])**0.5)
    fuels[fu] = dict(isp=T.isp, gg2=M.evaluate('gg2',T)['dv'], two=M.evaluate('two',T)['dv'], P_kW=M.evaluate('two',T)['P']/1e3)
def fc(wkg):
    return lambda P,E: P/wkg + E*3600/(0.5*120e6)*1.15
put('126', 'fuel and power mixes for the propellant and pump power', fuels=fuels,
    fc_130=M.evaluate('two', S, store=fc(130))['dv'], fc_2000=M.evaluate('two', S, store=fc(2000))['dv'],
    fc_breakeven_wkg=brentq(lambda x: M.evaluate('two', S, store=fc(x))['dv']-base, 50, 1e6))

# 103 my engine: cluster and battery speeding the flow
put('103', 'My engine cluster fed by the hybrid drives',
    cluster4=M.evaluate('cluster', S, ncl=4)['dv'], base4=M.evaluate('ggN', S, ncl=4)['dv'],
    boost=M.evaluate('boost', S, share=0.3)['dv'],
    electric_boost_isp_gain_s=(lambda P: (math.sqrt((S.isp*M.G0)**2 + 2*P/S.mdot)/M.G0 - S.isp))(ref['P']))

# 106 hull nozzle: larger expansion
T = M.Stage(eps=300.0)
put('106', 'hull nozzle with a larger expansion ratio', isp=T.isp, two=M.evaluate('two',T)['dv'], gg2=M.evaluate('gg2',T)['dv'])

# 107 pods: drop spent battery and empty tank sections
r = M.evaluate('two', S)
m0 = r['m0']; d1 = M.dv(m0, S.prop/2, r['isp']); d2 = M.dv(m0-S.prop/2-r['mb']/2, S.prop/2, r['isp'])
put('107', 'spacecraft pods dropping spent battery sections', dv=d1+d2, gain=d1+d2-r['dv'])

# 108 drop pods: feed on a landing pod
D = M.Stage(F=5e3, prop=600, payload=300)
put('108', 'hybrid feed on a drop pod landing burn', two=M.evaluate('two',D)['dv'], gg2=M.evaluate('gg2',D)['dv'], rel=M.evaluate('two',D)['rel'])

# 109 waste routing: tug hauling canisters
W = M.Stage(F=20e3, prop=4000, payload=2000)
put('109', 'hybrid tug hauling waste canisters', two=M.evaluate('two',W)['dv'], gg2=M.evaluate('gg2',W)['dv'], two4=M.evaluate('two',W,burns=4)['dv'])

# 110 mission: refuel at tanker and recharge
put('110', 'refueling at the orbiting tanker and recharging between legs', legs=3, recharge_h=SO.recharge_h(ref['Ewh'], 5000))

# 100 HelioMesh beamed power
put('100', 'HelioMesh beamed power recharging the battery', recharge_h_20kW=ref['Ewh']/(20000*0.5), receiver_kg=20000/225)

# 006 control layer: throttle scheduling across burns
put('006', 'control layer splitting burns around recharge', dv=M.evaluate('two',S,burns=4)['dv'])

# 046 Syldrun: fault watch on the feed
put('046', 'Syldrun watching the feed for faults before ignition', rel=M.evaluate('M',S,diag=True,catch=0.95)['rel'], rel_plain=M.evaluate('M',S)['rel'])

# 011 crystal unit: edge optics and PIN diodes, onboard compute mass
def kgcost(kg): return ref['dv']-M.evaluate('two',S,extra=kg)['dv']
put('011', 'crystal unit as the flight computer, mass budget', dv_cost_2kg=kgcost(2))
put('014', 'HyperID gel computing running the valve diagnostics, mass budget', dv_cost_5kg=kgcost(5))
put('015', 'standalone HyperID module on the feed controller, mass budget', dv_cost_2kg=kgcost(2))
put('016', 'GEM as a structural battery carrier, storage it would need', needed_whkg=brentq(lambda x: M.evaluate('two',S,cell=dict(wh=x,c=10,loss=0.08))['dv']-base,50,1e4))
put('104', 'ground test stand for the dual feed, energy per test', test_energy_kWh=ref['Ewh']/1e3)
loss = ref['P']*(1-0.93*0.92)
put('LEVER-REUSE', 'recovering motor and battery waste heat', waste_kW=loss/1e3, recoverable_kW=loss/1e3*(1-250/350)*0.3,
    dv_if_reused=M.evaluate('two',S,store=lambda P,E: M.battery(P, E*(1-(1-0.93*0.92)*(1-250/350)*0.3)))['dv'])
put('122', 'ceramic panels lightening the chamber', dv_per_10pct_chamber=M.evaluate('two',S,extra=-0.1*M.engine(S))['dv']-ref['dv'])
put('124', 'radiation shielding over concentrator cells instead of a flat array', saved_kg_m2=0.5*(1-1/20))
put('112', 'interlocking layers holding the battery with less pack mass', dv=M.evaluate('two',S,store=lambda P,E: M.battery(P,E)*1.15/1.25)['dv'])
wall = 0.005*S.mdot*50e6/4.6
put('021', 'heat-activated split cells on chamber wall heat', wall_kW=wall/1e3, elec_kW=0.1*wall/1e3,
    dv=M.evaluate('two',S,store=lambda P,E: M.battery(max(P-0.1*wall,1), E*max(P-0.1*wall,1)/P)+0.1*wall/130)['dv'])
put('013', 'cooling fin block on the pump motor', motor_heat_kW=ref['P']*0.07/1e3, dv_cost=kgcost(ref['P']*0.07/2000))
put('020', 'chaos cooling on the battery pack', batt_heat_kW=ref['P']*0.08/1e3, dv_cost=kgcost(ref['P']*0.08/2000))
put('065', 'grappler arms deploying the solar panels', arm_kg=3.0+0.0003*5000, dv_cost=kgcost(4.5))
X = M.Stage(F=2e3, prop=400, payload=100)
put('062', 'space spider using the hybrid feed', two=M.evaluate('two',X)['dv'], gg2=M.evaluate('gg2',X)['dv'])
Y = M.Stage(F=50e3, prop=3000, payload=1000)
put('105', 'landing burn into the catcher with the hybrid feed', two=M.evaluate('two',Y)['dv'], gg2=M.evaluate('gg2',Y)['dv'])
put('120', 'Hexformer converting array power to the pump bus', loss_kW=ref['P']*0.03/1e3, dv=M.evaluate('two',S,store=lambda P,E: M.battery(P/0.97,E/0.97)+0.1*P/1000)['dv'])
put('010', 'cable from battery to motor', cable_kg=8960*0.0001*3, dv_cost=kgcost(8960*0.0001*3))
put('058', 'safety module on the ignition interlock', rel=M.evaluate('M',S,diag=True)['rel'])
put('023', 'boron arsenide spreader under the cells', dT=SO.spreader(20, 1300, 0.02e-3), dT_diamond=SO.spreader(20, 2000, 0.02e-3))
put('028', 'shoulder lane as the backup feed path', dv=M.evaluate('M',S)['dv'])
put('070', 'lightweight hull for the tanks', dv_gain_10pct=M.evaluate('two',S,extra=-0.1*S.dry)['dv']-ref['dv'])
put('069', 'Pykrete-X counter agent absorbing battery heat', kg=ref['P']*0.08*S.tb/0.33e6)
put('101', 'Sun Ring as a far-future power source', recharge_h_100kW=ref['Ewh']/(1e5*0.5))

# best combination search
best = []
for k in ('two','cofeed','M'):
    for sh in ((0.55,0.6,0.7) if k!='M' else (0.6,)):
        for b in (1,2,3,4):
            for pc in (1.5e6,2e6,3e6,4e6,6e6):
                T = M.Stage(pc=pc)
                for eps in (100.0, 300.0):
                    U = M.Stage(pc=pc, eps=eps)
                    rr = M.evaluate(k, U, share=sh, burns=b, diag=True, extra=2500/260+3.75)
                    best.append(dict(k=k, sh=sh, b=b, pc=pc, eps=eps, dv=rr['dv'], rel=rr['rel']))
best.sort(key=lambda x: -x['dv'])
U = M.Stage(eps=300.0)
base300 = M.best_pressure('gg2', U, extra=1667/225+3.5)
b100 = [x for x in best if x['eps']==100.0][:3]
json.dump(dict(best100=b100, base=base, ref=ref['dv'], combos=C, best=best[:10], base300=base300), open('raw/combos.json','w'), indent=1, default=float)
for k,v in C.items(): print(k, {a:(round(b,4) if isinstance(b,float) else b) for a,b in v.items() if a!='note'})
print(best[:5]); print(base300)
print(b100)
