# SAFE-SUMMARY-2026-11-19.md/.pdf (/): one line per item, generic labels, no explanations, no secrets. usage: make_safe.py <final combine round>
import json, sys, os, re, subprocess, statistics as st, markdown
CF=sys.argv[1]; FS=".."; L=lambda p: json.load(open(p))
rows=L(f"ck/combine_f1_r{CF}.json")["rows"]; CMP=L("ck/g2L_compare.json"); G=L("ck/g2_f1C_r22.json")["items"]; FAM=L("ck/fam_r12.json")["rows"]
VS=L("../work-vsms-2026-11-19/ck/vsms_results.json"); V2=L("../work-v2-2026-11-19/ck/v2_results.json"); lt=L("ck/lock_truth_r1_share0.4.json"); lk=L("ck/lock_r4_share0.4.json")
def N(d,i): c=d[i]["cases"]; return (c.get("mid") or c.get("middle"))["numbers"]
def fx(r):  # ratio -> words
    if abs(r-1)<0.0049: return "equal to today's best"
    return (f"{r:.2f}x better" if r>=1 else f"{1/r:.2f}x worse")+" than today's best"
def pct(p): return fx(1+p/100)
out=[]; cnt=collections=None
def add(cat,text): out.append((cat,text))
k=lambda wl,o="speed": rows[f"{wl}|m up to 8 (free)|{o}"]["mid"]
for wl in ("decode-70B-b256-8k","decode-405B-b256-8k","decode-MoE671B-b1024-8k","train-70B"):
    r=k(wl); add("AI speed",fx(r["x_vs_baseline"]/r["today_x"]))
add("AI energy",fx(1+k("decode-70B-b256-8k","energy")["ept_gain_vs_today"])); add("AI energy",fx(1+rows["train-70B|m up to 2|energy"]["mid"]["ept_gain_vs_today"]))
for it in ("M1-coolant","M2-heatstore","M3-cover","M4-surface","M5-structural","M6-baseplate","M7-superconductor-link","PPA-1","PPA-2","PPA-3","PPA-4","PPA-5","PPA-6"):
    key=it+"|middle"; g=G.get(key)
    if g is None: continue
    add("Materials",fx(g["exh_J"]/g["base_J"]) if g["base_J"]>0 else "works where today's best does not")
F={}
for kk,v in FAM.items():
    c=kk.split("|")[0]
    if c in("cold","qmem","link2","photon2") and v["start_J"]>0: F.setdefault(c,[]).append(v["exh_J"]/v["start_J"])
for c in ("cold","qmem","link2","photon2"): add("Materials",fx(st.median(F[c])))
add("Security",fx(1+st.median(lt[x]["truth_J"]/lk[x]["J_saved"]-1 for x in lk if x.endswith("|mid"))))
n=N(VS,"VAC-1"); add("Design idea",fx(1/n["leak_vs_aerogel_same_thickness"]))
n=N(VS,"VAC-2"); add("Design idea",fx(1+n["saved_share_of_message_time"]))
n=N(VS,"VAC-3"); add("Design idea",fx(1/n["vacuum_gap_conducts_x_less"]*1) if False else fx(1/80.0))
n=N(VS,"SND-1"); add("Design idea",fx(1+n["tower_heat_gain"]))
n=N(VS,"SND-2"); add("Design idea",fx(n["cop_ratio"]))
add("Design idea","not comparable (no standard to compare with)")  # SND-3
add("Design idea","not comparable (new capability)")              # SND-4
n=N(VS,"MAG-1"); add("Design idea",fx(n["cop_ratio"]))
add("Design idea","not comparable (no standard to compare with)")  # MAG-2
n=N(VS,"MAG-3"); add("Design idea",fx(1/n["battery_over_field_x"]))
n=N(VS,"MAG-4"); add("Design idea",fx(n["flywheel_over_battery"]))
n=N(VS,"MAG-5"); add("Design idea",fx(n["natural_convection_h_vs_1g"]))
n=N(VS,"SHP-1"); add("Design idea",pct(n["hexagon_wall_saving_vs_square_pct"]))
n=N(VS,"SHP-2"); add("Design idea",fx(1/(1+n["sphere_vs_cylinder_mass_pct"]/100)))
n=N(VS,"SHP-3"); add("Design idea",pct(n["net_gain_at_equal_pumping_power_pct"]))
n=N(VS,"SHP-4"); add("Design idea",fx(1.0))
n=N(VS,"SHP-5"); add("Design idea",fx(10.0/15.7))
n=N(VS,"SHP-6"); add("Design idea",fx(1/n["hex_fits_more_pins_at_same_min_spacing_x"]))
n=N(V2,"NAT-1"); add("Design idea",pct(n["mean_curvature_heat_gain_pct"]))
n=N(V2,"NAT-2"); add("Design idea",fx(n["heat_engine_covers_pump_x"]))
n=N(V2,"NAT-3"); add("Design idea",fx(0.74/0.524))
n=N(V2,"PUL-1"); add("Design idea",fx(1/n["message_path_power_multiplier"]))
n=N(V2,"PUL-2"); add("Design idea",fx(n["sustained_gain_vs_average_power_cap"]))
n=N(V2,"CHIP-1"); add("Software",fx(100.0/(100.0-n["plain_float32_would_overflow_or_flush_pct"])))
n=N(V2,"CHIP-2"); add("Software",fx(1.0))
n=N(V2,"CHIP-3"); add("Software",fx(n["vote_over_none_x"]))
add("Method","equal result with 200x fewer tests")
n=N(V2,"EYE-2"); add("Method",f"worse (finds the best {n['found_within_0_1_of_best_pct']:.0f}% of the time with noise)")
cnt={}; lines=[]
for cat,t in out:
    cnt[cat]=cnt.get(cat,0)+1; lines.append(f"- {cat} {cnt[cat]}: {t}")
md="# SAFE SUMMARY (19 Nov 2026)\n\nModel estimates, middle case. Compared with today's best (or the plain standard option where there is no best).\n\n"+"\n".join(lines)+"\n- Some items are kept in separate secure files.\n"
BAN=r"nuclear|reactor|mwt|fission|fusion|prism|laser|lane|graphite|diamond|aerograph|aerogel|superconduct|[REDACTED media A]|basalt|vacuum|sound|magnet|hexagon|helix|nautilus|egg|golden|pulse|phoropter|eye|lens|syldrun|starhitch|lifehaven|cybertrailer|wellspring|sunreach|swiftforge|gleiryn|twinpath|holdgate|qubit|patent|claim|lawyer|trade|sealed|passphrase|secret|thermo|gadolin|tower|chip|hbm|ceramic|nitride|alumina|sodium|naion|gate|latch|vip|shell|vault|invent"
bad=[m.group(0) for m in re.finditer(BAN,md,re.I)]
# allowed: 'secret' appears only in 'secure files' line? it does not; 'chip' not used
if bad: print("LEAK-SCAN HITS:",bad); sys.exit(1)
open(FS+"/SAFE-SUMMARY-2026-11-19.md","w").write(md)
html='<html><head><meta charset="utf-8"><style>body{font-family:Helvetica,Arial,sans-serif;font-size:12px;line-height:1.4;margin:24px}</style></head><body>'+markdown.markdown(md)+"</body></html>"
open(FS+"/SAFE-SUMMARY-2026-11-19.html","w").write(html)
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--print-to-pdf="+os.path.abspath(FS)+"/SAFE-SUMMARY-2026-11-19.pdf","--no-pdf-header-footer","file://"+os.path.abspath(FS)+"/SAFE-SUMMARY-2026-11-19.html"],capture_output=True,timeout=170)
for f in os.listdir(FS):
    if f.startswith("SAFE-SUMMARY"): os.chmod(FS+"/"+f,0o600)
print("ok",len(lines),"lines")
