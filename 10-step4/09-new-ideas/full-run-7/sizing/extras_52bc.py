import sys, json; sys.path.insert(0,'../sims'); import q68_physics as P
g=9.80665; c=P.c
out={}
# 52b gravity
per_m=g/c**2
mF=[1/(2944*3000),1/(5153*3000)]   # linewidth as share of frequency, band ends, finesse 3000
out['52b']={'shift_per_m':per_m,'shift_1mm':per_m*1e-3,'shift_10cm':per_m*0.1,
            'linewidth_share_of_freq':mF,'shift_10cm_in_linewidths':[per_m*0.1/x for x in mF],
            'closed_loop_net':0.0}
# 52c magneto-optic
base=P.tau_from_loss(0.060,1.455)   # Si3N4 loop, Puckett 2021
seg=1e-4; L=1e-3                    # 100 um garnet = 45 deg at 4500 deg/cm (Huang/Pintus 2016); 1 mm loop
def hold(extra_dB_per_m): return P.tau_from_loss(0.060+extra_dB_per_m*seg/L,1.455)
ceyig=60*100                        # 60 dB/cm at 1550 (Huang 2016)
bi_lo,bi_hi=4.343*1100*100,4.343*5000*100   # Bi:IG 1100-5000 /cm at ~633 nm (ECU composite films) -> dB/m
out['52c']={'hold_no_garnet':base,'hold_CeYIG_in_loop_1550':hold(ceyig),
            'hold_BiIG_in_loop_633_best':hold(bi_lo),'hold_BiIG_in_loop_633_worst':hold(bi_hi),
            'faraday_len_45deg_um':45/4500*1e4,
            'iso_best_dB':32,'il_best_dB':2.3,'iso_worst_dB':19.5,'il_worst_dB':18.8,
            'yig_bulk_1300':{'rot_deg_cm':222,'alpha_cm':0.27,'IL_dB':1.4,'iso_dB':33},
            'ndfeb_mass_mg_per_mm3':7.5}
for k,v in out.items(): print(k,{a:(P.fmt_t(b) if a.startswith('hold') else b) for a,b in v.items()})
json.dump(out,open('extras_52bc.json','w'),indent=1)
