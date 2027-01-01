"""Builds the generated markdown blocks for BASE-v6.md from results/*.json (so no table cell is typed by hand). Writes ../results/doc_blocks.json"""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
S=json.load(open(os.path.join(R,"choices_summary.json"))); C=json.load(open(os.path.join(R,"base_cells.json"))); BR=json.load(open(os.path.join(R,"board_tray_rack.json")))
RB=json.load(open(os.path.join(R,"rack_builds.json"))); X=json.load(open(os.path.join(R,"interference_v6.json"))); Y=json.load(open(os.path.join(R,"system_check_v6.json")))
old=json.load(open(os.path.join(R,"pre-choices","base_cells.json"))); oldbr=json.load(open(os.path.join(R,"pre-choices","board_tray_rack.json")))
f=lambda v:f"{v:,.1f}"; nm=lambda k:k.replace("|"," ").replace("Hyperscale","T4").replace(" T4 T4"," T4")
B={}
# package table
rows=["| Cell | Standard base (same towers, electrical) | Before choices (base-v6 first pass) | **After choices (preferred)** | Change | Package kW | Endpoint pitch / area | Sites (around + top) | C / M / P delivered |","|---|---|---|---|---|---|---|---|---|"]
for k,c in C["cells"].items():
    o=old["cells"][k]["v6"]["P"]["delivered_TBs"]; n=c["v6"]["P"]["delivered_TBs"]; kn=c["v6_knobs"]
    rows.append(f"| {k.replace('|',' ')} | {f(c['std_base_same_towers']['P'])} | {f(o)} | **{f(n)}** | {(n/o-1)*100:+.1f} % | {c['v6']['P']['pkg_kW_with_base']} | {kn['endpoint_pitch_um']} µm / {int(kn['io_area_frac']*100)} % | {kn['around']} + {kn['topP'] or 0} | {' / '.join(f(c['v6'][t]['delivered_TBs']) for t in 'CMP')} |")
B["pkg_table"]="\n".join(rows)
# embodiment tables (choices 1-3)
def emb_table(cols,title):
    r=[f"| Cell | "+" | ".join(t for _,t in cols)+" |","|---|"+"---|"*len(cols)]
    for k,v in S["cells"].items(): r.append(f"| {k.replace('|',' ')} | "+" | ".join((f"**{f(v[n])}**" if n=="pref" else f(v[n])) for n,_ in cols)+" |")
    return r
B["emb_base"]="\n".join(emb_table([("pref","Glass core + light tiles (PREFERRED)"),("base_B1","One large silicon light interposer"),("base_B0opt","CoWoS-L + light bridges")],""))
B["emb_tp"]="\n".join(emb_table([("pref","Every lane AND inside tiles (PREFERRED)"),("tp_lane","Every lane only"),("tp_tile","Inside tiles only")],""))
B["emb_latch"]="\n".join(emb_table([("pref","Receiving-end latches + hub tile (sim preferred)"),("latch_rx","Receiving end only"),("latch_both","Both ends of each lane")],""))
L=C["link"]; LE=C["link_embodiments"]
r=["| Base | Short/long paths | Latch | pJ/b today | pJ/b ceiling |","|---|---|---|---|---|"]
for key,v in LE.items():
    b,tp,la=key.split("|"); r.append(f"| {b} | {tp} | {la} | {v['today']} | {v['ceiling']} |")
B["link_emb"]="\n".join(r)
B["link_pref"]=dict(today=L["today"],ceiling=L["ceiling"],old=old["link"])
# board table
r=["| Cell | Network wanted (16 % of memory) | Fibre limit | Network power: always-on CPO → gated fibre lanes | Off-package laser (tower + base hop) |","|---|---|---|---|---|"]
for k in ("Gen-1|Value|T3 Datacentre","Gen-1|Middle|T4 Hyperscale","Gen-2|Value|T3 Datacentre","Gen-2|Best|T4 Hyperscale"):
    b=BR[k]["board"]["P"]; r.append(f"| {k.replace('|',' ')} | {f(b['net_want_TBs'])} TB/s | {f(b['fibre_cap_TBs'])} | {b['net']['cpo_always_on']['net_kW']} → **{b['net']['design_gated']['net_kW']} kW** | {b['laser_shelf_kW']} kW |")
B["board_table"]="\n".join(r)
# rack table
r=["| Cell (Private) | Before choices: TB/s per kW | S0 (54 V, package-only links, shelf, no signal) | **After choices: preferred, TB/s per kW** (unfloored) | Packages per rack | Rack memory TB/s | **× Vera Rubin NVL72 per kW** (6.2) |","|---|---|---|---|---|---|---|"]
for k,v in S["rack"].items():
    nw=v["new"]; tag=""
    if k in RB:
        ro=RB[k]["rack_optimal"]
        if ro["rack"]["TBs_per_kW_unfloored"]>nw["TBs_per_kW_unfloored"]+1e-9: nw=ro["rack"]; tag=f" (rack-optimal build: {ro['around']} sites)"
    r.append(f"| {k.replace('|',' ')}{tag} | {v['old_best']} | {v['s0']['TBs_per_kW']} | **{nw['TBs_per_kW']}** ({nw['TBs_per_kW_unfloored']}) | {nw['pkgs']} | {nw['rack_mem_TBs']:,} | **{nw['x_VR_NVL72_per_kW']}×** |")
B["rack_table"]="\n".join(r)
# rack embodiment rows (choices 4-6)
r=["| Cell | Light: shelf only | Light: tray only | **Light: tray + shelf backup (PREFERRED)** | Links: package-only, standard optics outside | **Links: methods over fibre (PREFERRED)** | Signal: none | L1 coolant+power | L2 +storage/grid | **L3 +routing/jobs (PREFERRED)** |","|---|---|---|---|---|---|---|---|---|---|"]
for k,v in S["rack"].items():
    e=v["emb"]; g=lambda grp,n:e[grp][n][1]
    sig=list(e["signal"])
    r.append(f"| {k.replace('|',' ')} | {g('light','shelf')} | {g('light','tray')} | **{g('light','tray+backup')}** | {g('links','package_only')} | **{g('links','fibre_gated')}** | "+" | ".join((f"**{g('signal',s)}**" if "PREFERRED" in s else str(g('signal',s))) for s in sig)+" |")
B["rack_emb"]="\n".join(r)
B["rack_loop_example"]={k:v["loop"] for k,v in S["rack"].items()}
B["light_rel"]=S["light_reliability"]
B["rack_builds"]={k:[(x["around"],x["delivered_TBs"],x["built_TBs"],x["pkg_kW"],x["rack"]["TBs_per_kW"],x["rack"]["TBs_per_kW_unfloored"],x["rack"]["pkgs"]) for x in v["rows"]] for k,v in RB.items()}
# interference
r=["| Step | Embodiment combos failing (of %d) | Checks still failing |"%X["n_embodiment_combos"],"|---|---|---|"]
for name,n,fl in X["loop"]:
    if fl is None: continue
    r.append(f"| {name} | {n} | {', '.join(fl) if fl else 'none'} |")
B["xt_loop"]="\n".join(r)
r=["| Choice | Embodiment | Combos passing | Worst total penalty (dB) | Worst same-wavelength total (dB) | Worst WDM total (dB) | Worst reflection at laser (dB) |","|---|---|---|---|---|---|---|"]
names={"base":"1 base","tp":"2 short/long paths","latch":"3 latch","light":"4 light","links":"5 links"}
for g,d in X["summary"].items():
    for e,s in d.items(): r.append(f"| {names[g]} | {e} | {s['ok']}/{s['n']} | {s['worst_pp']} | {s['worst_inband']} | {s['worst_wdm']} | {s['worst_refl']} |")
B["xt_summary"]="\n".join(r)
B["xt_pref"]=X["preferred_rows"]; B["xt_tp"]=X["twinpath_physics"]; B["xt_worst"]=X["worst"]
# system check
r=["| Area | Check | Result | Target | Pass | Lab demo needed | Fix applied (implementation option) |","|---|---|---|---|---|---|---|"]
for sec,Lc in Y["sections"].items():
    for c in Lc: r.append(f"| {sec} | {c['check']} | {c['value']} | {c['target']} | {'yes' if c['ok'] else '**NO**'} | {'LAB' if c['lab'] else ''} | {c['fix'] or ''} |")
B["sys_table"]="\n".join(r); B["sys_fails"]=Y["fails"]
json.dump(B,open(os.path.join(R,"doc_blocks.json"),"w"),indent=1)
print(B["pkg_table"]); print(B["rack_table"]); print(B["rack_emb"]); print("sys fails",Y["fails"])
