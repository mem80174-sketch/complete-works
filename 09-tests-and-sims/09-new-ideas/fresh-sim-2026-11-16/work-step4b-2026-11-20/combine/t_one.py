import sys,time,os
sys.argv=["x","12","f1"]; os.environ["NRAND"]="3"
sys.path.insert(0,os.getcwd())
import s4b_combine as C
print("OPTM",C.OPTM)
t=time.time()
k,o=C.task(("decode-70B-b256-8k","m up to 8 (free)","energy"))
print(time.time()-t)
for c in C.M.CASES: print(c,{x:o[c][x] for x in ("addon_prism","addon_subset","addon_factor","sec","x_vs_baseline","tps","P","eff_P","today_tps","today_P","ept_gain_vs_today")}, o[c]["best"])
