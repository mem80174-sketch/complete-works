import json
R=json.load(open('sims/SIMS--RESULTS.json'))
wall={c:R['S6_cost'][c]['depth_20m']['usd_M_per_km'] for c in ('best','mid','worst')}
wec={c:R['S4_daily_wave'][c]['wec_capex_usd_per_km']/1e6 for c in ('best','mid','worst')}
gwh={c:R['S4_daily_wave'][c]['GWh_per_yr_per_km'] for c in ('worst','mid','best')}
pill=(241,342)
sizes=[('S0 single module (1 hex caisson, ~30 m)',0.03),('S1 point asset',0.2),('S2 small harbor',1),('S3 port / bay mouth',5),('S4 large bay',10),('S5 regional multi-bay',50)]
rows=[]
for n,km in sizes:
    lo=km*(wall['best']+wec['best']); hi=km*(wall['worst']+wec['worst']+pill[1])
    rows.append(dict(size=n,km=km,cost_lo_usd_M=round(lo,1),cost_hi_usd_M=round(hi,1),GWh_yr=[round(km*gwh[c],1) for c in ('worst','mid','best')]))
json.dump(rows,open('sims/OPTIONS-.json','w'),indent=1)
for r in rows: print(r)
