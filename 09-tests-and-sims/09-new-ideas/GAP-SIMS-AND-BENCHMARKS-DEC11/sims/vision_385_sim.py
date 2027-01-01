#!/usr/bin/env python3
"""#385 change-driven visual perception: bandwidth, latency, compute, false-positive / false-negative sim
against frame-diff (RGB-diff), tile-diff and event-camera (DVS) emulation. Public physics/math only. No claims.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]."""
import math, json
import numpy as np
from scipy import stats
rng=np.random.default_rng(385)
R={}
H,W=90,160; N=H*W; CH=3
sigma=2.0            # [ASSUMED] per-pixel per-channel read noise, 8-bit gray levels
I0=128.0             # [ASSUMED] mean intensity
# ---- detectors: statistic under null (noise only) and with an appearing object of area fraction a, contrast C (gray levels)
def sim_stats(a,C,trials,ref_n=1,tile=(15,16),theta_list=(0.05,0.10,0.15,0.25),p_noise=0.0033):
    sd=sigma*math.sqrt(1+1.0/ref_n)           # difference noise std against a reference averaged over ref_n frames [DERIVED]
    A=int(round(a*N)); hh=int(round(math.sqrt(A*H/W))) or 1; ww=max(1,A//hh)
    out={"L1_global":[], "tile_max":[], **{f"dvs_{t}":[] for t in theta_list}}
    nulls={k:[] for k in out}
    th_,tw_=tile; ty,tx=H//th_,W//tw_
    def one(with_obj):
        d=rng.normal(0,sd,(H,W,CH)).astype(np.float32)
        if with_obj:
            y0=rng.integers(0,H-hh+1); x0=rng.integers(0,W-ww+1)
            d[y0:y0+hh,x0:x0+ww,:]+=C
        ad=np.abs(d)
        g=ad.mean()
        gray=ad.mean(axis=2)
        t=gray.reshape(ty,th_,tx,tw_).mean(axis=(1,3))
        res={"L1_global":g,"tile_max":t.max()}
        # DVS emulation: log-intensity change from the previous event level; one channel (gray) with noise on I
        Iprev=I0
        dg=d.mean(axis=2)   # noise reduces by sqrt(3) on gray
        lc=np.log((I0+dg)/I0)
        for th in theta_list:
            ev=int((np.abs(lc)>th).sum())
            ev+=rng.poisson(N*p_noise)           # background-activity noise events [ASSUMED rate p_noise per pixel per frame interval]
            res[f"dvs_{th}"]=ev
        return res
    return one
def threshold(null_vals, pfa, kind, sd_diff=None):
    if kind=="tile_max":
        # exact-Gaussian per-tile statistic: mean of 15*16*3 |d| values; family-wise Pfa over T tiles [DERIVED]
        T=(H//15)*(W//16); n=15*16*CH
        mt=sd_diff*math.sqrt(2/math.pi); st=sd_diff*math.sqrt(1-2/math.pi)/math.sqrt(n)
        p=1-(1-pfa)**(1.0/T)
        return mt+stats.norm.isf(p)*st
    v=np.array(null_vals,dtype=float)
    if kind.startswith("dvs"):
        lam=v.mean()
        return stats.poisson.isf(pfa,lam)
    if kind=="tile_max":
        # per-tile gaussian fit via the max: use empirical quantile for 1e-2, gaussian-tail extrapolation for 1e-3
        pass
    m,s=v.mean(),v.std()
    if pfa>=1e-2 and len(v)*pfa>=30: return np.quantile(v,1-pfa)
    return m+stats.norm.isf(pfa)*s
areas=[0.002,0.005,0.01,0.05]; contrasts=[8,16,32,64]
table=[]
NUL=6000; TR=800
for ref_n in (1,8):
    one0=sim_stats(0.01,16,0,ref_n)
    nulls={}
    for _ in range(NUL):
        r=one0(False)
        for k,v in r.items(): nulls.setdefault(k,[]).append(v)
    for pfa in (1e-2,1e-3):
        sd_ref=sigma*math.sqrt(1+1.0/ref_n)
        th={k:threshold(v,pfa,k,sd_ref) for k,v in nulls.items()}
        for a in areas:
            for C in contrasts:
                one=sim_stats(a,C,0,ref_n)
                hit={k:0 for k in th}
                for _ in range(TR):
                    r=one(True)
                    for k in th:
                        if r[k]>th[k]: hit[k]+=1
                row={"ref_frames":ref_n,"pfa_per_frame":pfa,"area_frac":a,"contrast_gray":C}
                for k in th: row[f"Pd_{k}"]=hit[k]/TR
                table.append(row)
R["detection_table"]=table
# analytic check: energy (L2) detector SNR = A C^2 / (sd^2 sqrt(2N3)) for N3 = N*CH, area counted in all channels
chk=[]
for a in areas:
    for C in contrasts:
        sd=sigma*math.sqrt(2.0)
        N3=N*CH; A3=a*N3
        snr=A3*C*C/(sd*sd*math.sqrt(2*N3))
        for pfa in (1e-2,1e-3):
            chk.append({"area_frac":a,"contrast":C,"pfa":pfa,"Pd_energy_detector_gaussian":float(stats.norm.sf(stats.norm.isf(pfa)-snr))})
R["analytic_energy_detector_check_160x90"]=chk
# scale with resolution: same area fraction and contrast, energy detector, N pixels
scale=[]
for Npix,lab in ((N,"160x90"),(1280*720,"1280x720"),(1920*1080,"1920x1080")):
    for a,C in ((0.002,16),(0.005,8),(0.01,8)):
        sd=sigma*math.sqrt(2.0); N3=Npix*CH; A3=a*N3
        snr=A3*C*C/(sd*sd*math.sqrt(2*N3))
        scale.append({"res":lab,"area_frac":a,"contrast":C,"Pd_at_pfa_1e-3":float(stats.norm.sf(stats.norm.isf(1e-3)-snr))})
R["resolution_scaling_energy_detector"]=scale
# ---- nuisance: global gain step g: L1 stat shift vs noise; DVS log step
nus=[]
for gstep in (0.01,0.03,0.10,0.20):
    shift=gstep*I0            # mean abs diff shift in gray levels (uncompensated)
    sd=sigma*math.sqrt(2.0); s_null=sd*math.sqrt(1-2/math.pi)/math.sqrt(N*CH); m0=sd*math.sqrt(2/math.pi)
    z=(shift)/s_null
    lc=math.log(1+gstep)
    nus.append({"gain_step":gstep,"L1_global_shift_gray":shift,"L1_z_scores_over_null_sd":z,"alarm_uncompensated":z>stats.norm.isf(1e-3),
                "dvs_log_change":lc,"dvs_events_fire_at_theta":{str(t):lc>t for t in (0.05,0.10,0.15,0.25)},
                "tile_with_median_gain_compensation_alarm":"see gain_step_with_median_compensation_simulated"})
R["global_illumination_step"]=nus
# ---- gain-step with median compensation (simulated)
comp=[]
sdn=sigma*math.sqrt(2.0)
for gstep in (0.01,0.03,0.10,0.20):
    vals=[];vals0=[]
    for _ in range(1500):
        d=rng.normal(0,sdn,(H,W))+gstep*I0
        vals.append(np.abs(d-np.median(d)).mean())
        d0=rng.normal(0,sdn,(H,W))
        vals0.append(np.abs(d0-np.median(d0)).mean())
    vals=np.array(vals);vals0=np.array(vals0)
    thr=vals0.mean()+stats.norm.isf(1e-3)*vals0.std()
    comp.append({"gain_step":gstep,"alarm_rate_with_median_compensation":float((vals>thr).mean()),"alarm_rate_null":float((vals0>thr).mean())})
R["gain_step_with_median_compensation_simulated"]=comp
# ---- tokens, bytes, compute  [PUBLISHED constants noted]
tok_llava=576                      # LLaVA-1.5 CLIP ViT-L/14-336: (336/14)^2 [PUBLISHED]
tok_gem_hi,tok_gem_lo=258,66       # Gemini API tokens per frame, high / low resolution [PUBLISHED, per search synthesis]
fps_sample=1.0
base={"fixed_1fps_llava_tokens_per_min":tok_llava*fps_sample*60,"fixed_1fps_gemini_hi_tokens_per_min":tok_gem_hi*fps_sample*60,
      "fixed_1fps_gemini_lo_tokens_per_min":tok_gem_lo*fps_sample*60,"naive_30fps_llava_tokens_per_min":tok_llava*30*60}
R["baseline_tokens"]=base
hold=[]
for duty in (0.02,0.05,0.10,0.15,0.40,1.0):          # fraction of time the scene is changing [ASSUMED sweep; 0.05 and 0.15 reproduce the Dec 2 run's 1,548 / 4,644 ratios]
    for f_sel in (1.0,5.0):
        for tile_share in (1.0,0.25,0.05):            # share of the frame's tiles forwarded when changed
            for pfa in (1e-2,1e-3,1e-4,1e-5):
                fa_per_min=pfa*30*60                 # false-alarm selections per minute at 30 fps checking [DERIVED]
                refresh_per_min=1.0                   # periodic refresh frame once a minute [ASSUMED]
                frames=duty*f_sel*60+fa_per_min+refresh_per_min
                tokens=frames*tok_llava*(tile_share if tile_share<1 else 1.0)+ (refresh_per_min*tok_llava*(1-tile_share) if tile_share<1 else 0)
                hold.append({"pfa_per_check":pfa,"duty":duty,"selected_fps_when_active":f_sel,"tile_share":tile_share,"tokens_per_min":tokens,
                             "ratio_to_fixed_1fps":tokens/base["fixed_1fps_llava_tokens_per_min"],
                             "ratio_to_naive_30fps":tokens/base["naive_30fps_llava_tokens_per_min"],"false_alarm_frames_per_min":fa_per_min})
R["hold_until_change_tokens"]=hold
# miss probability of fixed-rate sampling for a short event vs 30 fps change check
miss=[]
for d in (0.05,0.1,0.2,0.5,1.0,2.0):
    p_fixed1=max(0.0,1-d/1.0)           # event of duration d s, sample period 1 s: P(no sample lands inside) [DERIVED]
    p_fixed5=max(0.0,1-d/0.2)
    p_check30=max(0.0,1-d/(1/30))
    miss.append({"event_s":d,"missed_by_1fps_sampler":p_fixed1,"missed_by_5fps_sampler":p_fixed5,"missed_by_30fps_change_check_ignoring_noise":p_check30})
R["short_event_misses"]=miss
# ---- compute ops and latency
d=1024; L=24; Ntok=577
vit_flops=L*(24*Ntok*d*d+4*Ntok*Ntok*d)          # ViT-L/14-336 forward, multiply-add counted as 2 [DERIVED]
llm7=2*7e9*576                                    # 7B-parameter prefill over 576 tokens [DERIVED, 2 P T]
gpu=989e12*0.30                                   # H100 SXM BF16 dense 989 TFLOPS [PUBLISHED] x MFU 0.30 [ASSUMED]
ops={"vit_l14_336_gflops":vit_flops/1e9,"llm7b_prefill_576_tflops":llm7/1e12,"gpu_effective_tflops":gpu/1e12,
     "per_selected_frame_latency_ms":(vit_flops+llm7)/gpu*1e3,"vit_only_ms":vit_flops/gpu*1e3}
pix=1920*1080
ops["frame_diff_ops_per_s_1080p30_3ops_per_pixel"]=pix*3*30
ops["ratio_one_vlm_frame_per_s_to_diff_ops_per_s"]=(vit_flops+llm7)/(pix*3*30)
ops["capture_interval_ms_30fps"]=1000/30.0
ops["frame_cam_latency_to_first_check_ms_worst"]=1000/30.0
ops["dvs_pixel_latency_us_IMX636_1000lux_PUBLISHED"]=100.0
ops["dvs128_min_latency_us_PUBLISHED"]=15.0
R["compute_latency"]=ops
# ---- data rates
raw=1920*1080*3*8*30
ev=lambda mev: mev*1e6*32     # 32-bit events (EVT 2.1 format-like) [ASSUMED]
dr={"raw_1080p30_rgb8_bps":raw,"raw_1080p30_rgb8_Gbps":raw/1e9}
for mev in (0.1,1.0,10.0,100.0,1060.0):
    dr[f"event_stream_{mev:g}_Mev_s_Mbps"]=ev(mev)/1e6
    dr[f"event_over_raw_{mev:g}_Mev_s"]=ev(mev)/raw
dr["IMX636_peak_Gev_s_PUBLISHED"]=1.06
dr["note"]="Event data wins only when few pixels change; at the 1.06 Gev/s peak the 32-bit stream is {:.2f} times raw 1080p30 RGB8.".format(ev(1060)/raw)
R["data_rates"]=dr
# ---- selected-tile bandwidth reduction for the 385 scheme (raw tiles forwarded)
bw=[]
for duty in (0.05,0.15,0.40):
    for tile_share in (1.0,0.25,0.05):
        bw.append({"duty":duty,"tile_share":tile_share,"forwarded_over_raw":duty*tile_share,"reduction_x":1/(duty*tile_share)})
R["selection_bandwidth_reduction"]=bw
json.dump(R,open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/vision_385_results.json","w"),indent=1,default=float)
print("done")
