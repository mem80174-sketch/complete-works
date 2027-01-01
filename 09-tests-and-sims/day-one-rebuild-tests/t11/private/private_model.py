import json, os, sys, math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
import water as Wt, wellspring as Ws
R={'087':{},'071':{}}
R['087']['LEVER-MATS']=dict(note='lining kill rate needed to hold regrowth',jacket=Wt.regrowth(1,'jacket')['mu'],headspace=Wt.regrowth(1,'headspace',o2=Wt.o2_eq(5))['mu'])
R['087']['059']=dict(note='sealed control layer on the reserve controller; power budget W',W=10)
R['087']['161']=dict(note='stretch-bond mat as a vacuum-evacuated bladder; strain for 10% volume swing',strain=0.1/3)
R['087']['137']=dict(note='protective vessel field water store; m3 per 100 people for 14 days',m3=100*3.785*14/1000)
b=Ws.dispatch(); tgt=Ws.btm_base(dc=True)['usd_per_MWh_IT']
R['071']['LEVER-MATS']=dict(note='cooling loop wall conductivity needed for under 1 K drop at 5 kW/m2 and 5 mm',k=5000*0.005/1)
R['071']['059']=dict(note='sealed control layer; value of 0.5 point lower loss',delta=Ws.dispatch(dc_gain=Ws.P['dc_gain']+0.005)['usd_per_MWh_IT']-b['usd_per_MWh_IT'])
R['071']['127']=dict(note='civilian nuclear firm supply; delivered price to match on-site gas',usd_MWh=tgt/b['pue'])
R['071']['176']=dict(note='fusion firm supply; delivered price to match on-site gas',usd_MWh=tgt/b['pue'])
R['071']['172']=dict(note='low-cost conductors; value of halving a 1% distribution loss',delta=Ws.dispatch(dc_gain=Ws.P['dc_gain']+0.005)['usd_per_MWh_IT']-b['usd_per_MWh_IT'])
R['071']['171']=dict(note='superconductor bus; value of removing a 1% distribution loss before cooling cost',delta=Ws.dispatch(dc_gain=Ws.P['dc_gain']+0.01)['usd_per_MWh_IT']-b['usd_per_MWh_IT'])
R['071']['169']=dict(note='coated channels; value of 10% lower pump power',delta=Ws.dispatch(pump=0.0135)['usd_per_MWh_IT']-b['usd_per_MWh_IT'])
json.dump(R,open(H+'/private_results.json','w'),indent=1,default=float)
print(json.dumps(R,default=float))
