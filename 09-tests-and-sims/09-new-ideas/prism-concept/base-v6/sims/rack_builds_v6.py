"""Fix-check (choices pass): for uncapped T4 Best cells the package loop maximises package TB/s, which can add towers whose traffic the endpoint
layer cannot carry (powered but not delivered). Here each rack cell's preferred build is also tried with fewer around-sites, and the rack uses
the build with the best TB/s per kW. Writes ../results/rack_builds.json and updates board_tray_rack.json['<cell>']['rack']['rack_optimal_build']."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import base_v6 as B
R=os.path.join(H,"..","results"); cells=json.load(open(os.path.join(R,"base_cells.json"))); BR=json.load(open(os.path.join(R,"board_tray_rack.json")))
out={}
for k in ("Gen-1|Best|T4 Hyperscale","Gen-2|Best|T4 Hyperscale"):
    gen,lv,tier=k.split("|"); c=cells["cells"][k]; kn=dict(c["v6_knobs"]); ep=(kn.pop("endpoint_pitch_um"),kn.pop("io_area_frac")); h=c["horizon"]
    rows=[]
    for n in range(12,kn["around"]+1,4):
        ex=dict(kn,around=n); K,f,_,_=B.run(gen,lv,tier,ex); bc=B.base_check(tier,h,K,f,ep)
        if not bc["order_ok"]: continue
        c2=dict(c,v6=bc); r=B.rack(c2,tier,B.PREF_LEV)
        rows.append(dict(around=n,delivered_TBs=bc["P"]["delivered_TBs"],built_TBs=bc["P"]["TBs"],pkg_kW=bc["P"]["pkg_kW_with_base"],order=[bc[t]["delivered_TBs"] for t in "CMP"],rack=r))
        print(k,n,rows[-1]["delivered_TBs"],rows[-1]["built_TBs"],rows[-1]["pkg_kW"],r["TBs_per_kW"],r["TBs_per_kW_unfloored"],r["pkgs"],flush=True)
    best=max(rows,key=lambda x:x["rack"]["TBs_per_kW_unfloored"]); out[k]=dict(rows=rows,rack_optimal=best)
    BR[k]["rack"]["rack_optimal_build"]=best
json.dump(out,open(os.path.join(R,"rack_builds.json"),"w"),indent=1)
json.dump(BR,open(os.path.join(R,"board_tray_rack.json"),"w"),indent=1,default=str)
