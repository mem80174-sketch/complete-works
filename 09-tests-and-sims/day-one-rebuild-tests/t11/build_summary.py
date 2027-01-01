import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('raw/water.json')); S=json.load(open('raw/wellspring.json')); Y=json.load(open('raw/system.json'))
path=os.path.abspath('RESULT.md')
c=W['cases']; b=c['baseline_vented_chlorine']['cost']['annual']
ph=S['phoenix']; C=Y['ws_combined']
f=lambda x:f'{x:.0f}'
WN='Water reserve and decontamination'; SN='Wellspring'
rows=[
('087',WN,'Vacuum jacket around a sealed lined container, fixed at a site','depends on an unmeasured property',
 f"USD {c['jacket']['cost']['annual']/1000:.0f}k a year for 1,000 m3; leak of 0.1 Pa m3/s seen in {W['leak_detect_10Pa_h']['0.1']:.1f} h",
 f"Vented steel tank with chlorine, USD {b/1000:.0f}k a year",f"Lining must kill {W['regrowth_kill_need']['jacket']:.2f} per day in the bulk water",'Assumed size, regrowth rate and costs'),
('087',WN,'Vacuum pulled on the water itself, fixed at a site','mixed',
 f"Oxygen falls to {c['headspace']['o2']:.2f} mg/L; aerobic regrowth delayed to {W['regrowth']['headspace']['exceed_day']:.0f} days, but E. coli dies off about 5 times slower",
 f"Vented steel tank with chlorine, USD {b/1000:.0f}k a year",f"Lining must kill {W['regrowth_kill_need']['headspace']:.2f} per day",'Two organism types only'),
('087',WN,'Shipped-out vacuum container','mixed',
 f"Jacket version hauls {W['ship']['jacket']['water_L']/1000:.1f} m3 at USD {W['ship']['jacket']['haul_usd_per_L']:.3f} per liter over 200 miles",
 f"ISO potable tank {W['ship']['vented']['water_L']/1000:.1f} m3 at USD {W['ship']['vented']['haul_usd_per_L']:.3f} per liter",'Worth it only if the trip or storage would otherwise spoil the water','Road weight limit assumed'),
('087',WN,'Combined latest reserve with the water plan','depends on an unmeasured property',
 f"Four sections, desalination fill, USD {Y['water_combined']['headspace']['annual']/1000:.0f}k a year",f"Vented steel tank USD {b/1000:.0f}k a year",'Lining kill of 0.3 to 0.6 per day holds a year','Lining material unnamed'),
('087',WN,'Decontamination with cleaners and vortex bath','depends on an unmeasured property',
 'Mixing in about 20 s at 165 W; published enzyme cleaners give 0.5 to 4 log','EPA bleach decontamination, 60 min','Adds about 1.3 log ahead of the standard step for 0.04 kWh','Cleaner unnamed'),
('087',WN,'Ion decontamination','mixed',f"Electrolyzed water about 4 log in 5 min for {W['decon']['ions_electrolyzed']['kWh']:.2f} kWh",'EPA bleach decontamination','Needs a bench test on the actual hazard','Ion source unnamed'),
('071',SN,'Base sizing','mixed',f"USD {f(ph['base']['usd_per_MWh_IT'])} per MWh of IT in Phoenix; {ph['base']['co2_Mt']:.1f} Mt CO2",
 f"Grid USD {f(ph['grid']['usd_per_MWh_IT'])}; on-site gas USD {f(ph['btm']['usd_per_MWh_IT'])} and {ph['btm']['co2_Mt']:.1f} Mt",f"Matches gas at USD {Y['gas_breakeven']:.1f}/MMBtu or USD {Y['carbon_breakeven_usd_t']:.0f}/t CO2",'One weather year, flat load'),
('071',SN,'Redundant sizing','mixed',f"USD {f(ph['n1']['usd_per_MWh_IT'])} per MWh of IT; {S['ride']['n1']['stress_h']:.0f} h of stress export at night",f"On-site gas USD {f(ph['btm']['usd_per_MWh_IT'])}",'Same gas and carbon break-even range','No unit outage simulation'),
('071',SN,'Solar and batteries only','loses',f"USD {f(ph['solar_only']['usd_per_MWh_IT'])} per MWh of IT; {ph['solar_only']['unmet_GWh']:.0f} GWh short in stress hours",f"Grid USD {f(ph['grid']['usd_per_MWh_IT'])}",f"Best searched USD {f(Y['solar_only_best']['usd'])} with stress off",'Grid backup assumed available'),
('071',SN,'With the two-store pack','loses',f"USD {f(ph['two_store']['usd_per_MWh_IT'])} per MWh of IT",f"Base sizing USD {f(ph['base']['usd_per_MWh_IT'])}",'Iron-air helps only with far more solar','Sodium-ion cost assumed'),
('071',SN,'With the later cooling','mixed',f"Water use {ph['later_cooling']['wue']:.2f} L/kWh in Phoenix; USD {f(ph['later_cooling']['usd_per_MWh_IT'])} per MWh",f"Base sizing {ph['base']['wue']:.2f} L/kWh",'Loop wall needs about 25 W/mK','Loop material unmeasured'),
('071',SN,'Combined latest design','mixed',f"USD {f(C['phoenix']['usd_per_MWh_IT'])} per MWh of IT in Phoenix and USD {f(C['ashburn']['usd_per_MWh_IT'])} in Ashburn; {C['phoenix']['co2_Mt']:.1f} Mt CO2",
 f"On-site gas with the same cooling USD {f(C['phoenix_btm_fair']['usd_per_MWh_IT'])}; grid USD {f(C['phoenix_grid_fair']['usd_per_MWh_IT'])}",'Beats grid; trails gas on cost but cuts CO2 about 28%','Partner gains are sensitivity values'),
]
with open('SUMMARY.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['n','name','version','outcome','key_result','baseline','break_even','limits','path'])
    for r in rows: w.writerow(list(r)+[path])
print(len(rows))
