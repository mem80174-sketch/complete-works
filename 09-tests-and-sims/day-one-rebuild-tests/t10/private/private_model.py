import json, math, os, sys
PH=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(PH))
import numpy as np
from phys import *
from sched import seq, mobius, G
O={}
TM=json.load(open(os.path.dirname(PH)+"/raw/timing.json"))
O['059']=dict(golden_predictable=TM['predictable']['golden'],keyed=TM['predictable']['keyed golden'])
O['174']=dict(mobius_growing=TM['growing']['mobius'],mobius_spur=TM['spur_interval_dB']['mobius'],all4_3d=TM['place3d']['all4'])
# 183: multi-wave sensing asked in ; mass and density sensing limits
# gravity of a 1e-27 kg mass at 1 nm
Gm=6.674e-11
O['183']=dict(gravity_accel_1nm=Gm*1.67e-27/1e-18, radio_spot_m=0.15)
# materials break-even: coating loss needed to reach 1e-19 at 1 kHz with 1 mm beam
O['LEVER-MATS']=dict(loss_needed=4e-4*(1e-19/coating())**2)
json.dump(O,open(PH+"/private_results.json",'w'),indent=1)
print(O)
