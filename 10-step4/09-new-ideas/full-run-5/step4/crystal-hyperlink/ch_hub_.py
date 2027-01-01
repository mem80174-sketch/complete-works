""" WASTE-TO-ENERGY: HUB model as the near-term primary case (the words : practical, faster - deliver to hubs that convert it all straight to
energy / fuel / power) plus MOBILE conversion units (7:17 PM), with the Nov 26 hexagon-spider family (self-driving factory; large and small; garbage collection and quick
attachments; garbage tax and delivery to space; rescue and power spiders) kept as the later upgrade path, its own options. Waste arrives by existing means (municipal trucks,
rail, barge, sewer, transfer stations). Routes and yields from WASTE-.json. PUBLIC sources:
EREF 2024 MSW landfill tipping fee $62.28/t national mean (+-$35.98; large landfills $70.62; WTE states $71.28) (EREF 2025 report via WasteOptima / Recycling Monster);
WTE capital ~$650 per annual ton (recent Florida plant) to ~$240 (modern Chinese plants); ~60 staff per 1,000 t/d; construction ~24-30 months after site and contracts;
most US plants 500-3,000 t/d (WtERT FAQ); AD food-waste capital $455-608 per annual ton, O&M $34-91/t, AD gate fees ~$30-50/t, AD electricity cost $0.06-0.23/kWh
(Ohio State FABE-6611, 2018); mobile: ALL Power Labs PP30 ~25 kg/h woody biomass, 25 kWe + 40 kWth (1 kg per kWh), dual PP30 in a 20 ft container 50 kWe, CharTainer 250 kg/h
-> 500 kWth + 40 kg/h biochar (APL datasheets); PyroGenesis PRRS plasma 1-100 t/d per module; transportable 10.5 t/d unit on ISO-container skids at Hurlburt Field
(USAF), 850 Sm3/h syngas with 15 % H2 / 14 % CO (Rao, Carabin, Holcroft 2010); BESI gasifier 2-10 t/d, 200-300 kW net, $6.8 M demonstration at JB Pearl Harbor-Hickam
(DVIDS 2016). Power price walk $0.04-0.10/kWh is a SWEEP across PUBLIC US wholesale-to-industrial levels (EIA order). Annual capital charge: CRF 7 %, 25 y = 0.0858 (SWEEP).
Writes WASTE-HUB-.json (new). No packet."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
CRF=0.07/(1-1.07**-25)
def hubs:
    out=[]
    for nm,people in (('neighborhood (10,000 people)',1e4),('city (1 M)',1e6),('regional (5 M)',5e6)):
        t=2.2e-3*people
        out.append(dict(hub=nm,MSW_t_per_day=round(t,1),incineration_net_MW_at_158kWh_t=round(t*158/24/1e3,3),organics_AD_SOFC_net_MW=round(t*0.3*427/24/1e3,3),
                        fits='WTE plants run 500-3,000 t/d (PUBLIC): a neighbourhood hub is too small for incineration - AD / pyrolysis / gasifier modules fit; city and regional hubs fit WTE + AD + HTL'))
    out.append(dict(hub='port / vessel hub',MSW_t_per_day='SWEEP 1-100 (ship and port waste)',note='barge-fed; plasma or gasifier modules (1-100 t/d PRRS class); clean-water output matters most'))
    out.append(dict(hub='space',MSW_t_per_day='kg per crew-day (SWEEP)',note='closed-loop water / oxygen recovery first; no launching of waste (energy cost ~3.5x the waste fuel value, WASTE file)'))
    return out
def siting:
    return {'next to landfills':'landfill gas (~50 % CH4, PUBLIC) already collected: swap engines for SOFC (50-65 % vs ~35 %); incoming trucks already arrive there',
            'next to wastewater plants':'sludge and digesters already there: add HTL (25-53 % biocrude, -94-99 % solids) and SOFC on digester gas; effluent water treated on site',
            'next to transfer stations':'sorting point: metals, plastics and tires pulled out for recovery / pyrolysis before the rest moves on'}
def economics:
    rows=[]
    for route,capex_t_yr,om_t,kwh_t,gate in (('WTE incineration',650,'~16+ (staff only; ash and supplies extra)',158,62.28),('WTE incineration (China-class capital)',240,'~16+',158,62.28),
                                           ('AD food waste, engine',455,34,227,40),('AD food waste, engine (high)',608,91,227,40),('AD food waste, SOFC (SOFC capital not included)',455,34,427,40)):
        cap=capex_t_yr*CRF
        for price in (0.04,0.07,0.10):
            rows.append(dict(route=route,capital_charge_per_t=round(cap,1),O_and_M_per_t=om_t,net_kWh_per_t=kwh_t,power_price=price,power_revenue_per_t=round(kwh_t*price,1),gate_fee_per_t=gate,
                             note='gate fee (tipping) carries most of the revenue; power alone covers %.0f-%.0f %% of the capital charge'%(100*kwh_t*0.04/cap,100*kwh_t*0.10/cap)))
    return rows
def mobile:
    prrs_kw=850*(0.15*10.8+0.14*12.6)/3.6
    return [dict(format='small portable / disaster relief',baseline='ALL Power Labs PP30 (pallet)',t_per_day=0.6,elec_kW=25,heat_kW=40,kWh_per_t=1000,feed='dry woody biomass / sorted dry waste only'),
            dict(format='shipping container 20 ft',baseline='dual PP30 container 50 kWe; CharTainer 6 t/d -> 500 kWth + biochar',t_per_day=[1.2,6],elec_kW=50,heat_kW=[100,500]),
            dict(format='container skids (several ISO containers)',baseline='PyroGenesis PRRS transportable 10.5 t/d plasma (unsorted MSW, medical and hazardous waste)',t_per_day=10.5,syngas_chem_kW=round(prrs_kw),
                 syngas_chem_kWh_per_t=round(prrs_kw*24/10.5),note='net electricity after plasma torch power not given in the source'),
            dict(format='trailer / truck-mounted',baseline='BESI-class gasifier 2-10 t/d, 200-300 kW net',t_per_day=[2,10],elec_kW=[200,300],kWh_per_t_at_10tpd=[480,720],capital_per_annual_t=round(6.8e6/3650),
                 note='demonstration cost; ~3x the per-ton capital of a large WTE plant'),
            dict(format='rail car',baseline='container skids on flat cars (PRRS / gasifier modules)',t_per_day='per car: as container skids',note='moves to rail-served transfer points'),
            dict(format='barge / vessel',baseline='plasma or gasifier modules on deck; port hub feeder',t_per_day='1-100 (module range)',note='water output and pathogen kill first')]
def his_methods:
    return {'smart substance / fluid rack':'HTL and AD loops as the pumped substance domains; Pascal-held 20 MPa HTL; ER/MR lock for mobile mounts',
            'orb':'plasma arc as the orb source in PRRS-class units; UV orb for water polishing',
            'crystals':'SOFC / SOEC ceramic stacks; crystal heat spreaders on reactors and gensets',
            'superlink':'equal-length gas / heat / power tree to many stacks; links between mobile units and a hub',
            '#382 interlock':'quick-assemble interlocked container modules (field set-up)',
            'the batteries / fuel items':'buffer the SOFC / genset output; make H2 by SOEC from surplus',
            'vessel flood-layer filter / reuse':'layered water polishing on every unit',
            'spider family (later)':'collection and quick attachments feed hubs and mobile units; rescue and power spiders as the mobile power role'}
def compare:
    return {'fixed hub (city / regional)':dict(throughput='500-3,000 t/d per WTE line (PUBLIC); AD / HTL alongside',energy='158 kWh/t net (one WTE plant) to ~427 kWh/t net (AD + SOFC on organics)',cost='$21-56/t capital charge (WTE $240-650 per annual t) + O&M; gate fee ~$62/t',
                deploy='~24-30 months construction after site and contracts (PUBLIC)'),
            'mobile units':dict(throughput='0.6-10.5 t/d per unit',energy='480-1,000 kWh/t on sorted dry feed (gasifier / PP30); plasma takes unsorted waste',cost='~$1,860 per annual t (BESI demonstration) - higher per ton',deploy='ship as built units (container / trailer); weeks to set up (no sourced figure)'),
            'spider path (the, later)':dict(throughput='the-OPEN',energy='same conversion routes once built',cost='the-OPEN (no build exists)',deploy='adds design, prototype, test and certification stages before any of the above; no time number is assumed'),
            'order':'hubs at landfills / wastewater plants / transfer stations first, mobile units for remote / disaster / port / base sites, spiders as the later collection and quick-attachment upgrade'}
def tiers:
    return {'C':'hubs and mobile units on proven routes','M':'generic expeditionary / base units (the PUBLIC PRRS baseline was a USAF base unit); dual-use, flagged for counsel','P':'tightest-held best mix with the methods','best':'the pick; ties stay ties'}
a=dict(hubs=hubs,siting=siting,economics=economics,mobile=mobile,his_methods=his_methods,compare=compare,tiers=tiers,
       options_kept=['hub: neighborhood / city / regional / port-vessel / space','hub sited at landfill / wastewater plant / transfer station','mobile: portable, 20/40 ft container, container skids, trailer / truck, rail car, barge / vessel','spider collection and quick attachments (later)','garbage tax per nation (policy, the)','space leg (the; energy cost noted)'],
       candidates=[dict(item='landfill-gas and digester-gas SOFC retrofit hub with HTL on sludge and superlink-fed stacks',sealed=False),dict(item='interlocked container waste-to-power train (sort, pyrolyse / gasify, SOFC, water polish)',sealed=False)])
b=json.dumps(dict(hubs=hubs,economics=economics,mobile=mobile),sort_keys=True)
out=dict(what=__doc__,**a,pass2=('unchanged' if b==json.dumps(dict(hubs=a['hubs'],economics=a['economics'],mobile=a['mobile']),sort_keys=True) else 'moved')+' (deterministic re-run)')
fd=os.open(H+'WASTE-HUB-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for r in a['economics'][::3]: print(r['route'],r['capital_charge_per_t'],r['power_revenue_per_t'],r['note'])
print(a['mobile'][2]); print(out['pass2'])
