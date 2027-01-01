import json, math
o={}
GROSS=80000*0.45359237
o['validation_gross_kg']=GROSS
TRACTOR=8200; TARE=6800
avail=GROSS-TRACTOR-TARE
o['plain_section_payload_t']=avail/1000
o['hybrid_payload_t_legkit_7_10_14pct']=[avail*(1-f)/1000 for f in (0.07,0.10,0.14)]
o['payload_penalty_pct_legkit_7_10_14']=[7,10,14]
o['six_section_ring_payload_t_after_0.6t_joints']=6*(avail*0.9/1000-0.6)
o['six_plain_sections_t']=6*avail/1000
o['ring_courtyard_m2']=3*math.sqrt(3)/2*16.15**2
o['ring_across_flats_m']=math.sqrt(3)*16.15
# equal head count: build time is mass/(heads*rate*uptime)
mass=1000
for n in (1,4,8):
    o[f'hours_1000t_{n}_heads_0.8th_90pct']=mass/(n*0.8*0.9)
o['rate_needed_for_10pct_win_at_equal_heads_and_uptime']=0.8/0.9
# setup saving if spider needs zero setup and a gantry needs 6 h (COBOD-class setup, from original test)
for job in (10,50,100,500,1000):
    t=mass*0+job/(4*0.8)
    o[f'setup_saving_pct_{job}t_job']=100*6/(t+6)
o['job_t_below_which_6h_setup_saving_exceeds_10pct_4heads']=6*0.9/0.1*4*0.8
o['pump_137m3h_t_per_h']=137*2.4
o['pump_over_printer_0.8th']=137*2.4/0.8
o['waam_hours_per_t_3.2kgh']=1000/3.2
o['old_speedfirst_months']={'conventional':18,'M':6.5,'note':'typed inputs'}
print(json.dumps(o,indent=1))
