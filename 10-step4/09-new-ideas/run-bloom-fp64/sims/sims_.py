#!/usr/bin/env python3
""" sims. Every input is either (public, sourced) or (ASSUMPTION, labeled). Outputs worst/mid/best where it makes sense."""
import json
out = {}

# ---------- PUBLIC inputs (Bloom Energy Server 6.5 datasheet Feb 2026, doc 1016932-20260204; 10-K FY2025) ----------
B = dict(kw=325, eff_new=0.65, eff_eol=0.53, eff_avg=0.54, heat_rate_hhv_btu_kwh=(5811, 7127),
         therm_eff_gt=0.36, total_eff_gt=0.90, weight_kg=13000, dim_m=(9.0, 1.3, 2.5),
         nox_kg_mwh=0.001, co2_kg_mwh=(308, 378), water="none in normal operation",
         chp_block_footprint_m2={1.3: 358, 10.4: 1691, 41.6: 7878})
# S1 Bloom derived (DERIVED from datasheet)
skid_m2 = B['dim_m'][0]*B['dim_m'][1]
n_units = 4.3e6/ B['kw']
S1 = dict(
  skid_area_m2=round(skid_m2,2), kw_per_m2_skid=round(B['kw']/skid_m2,1), w_per_kg=round(B['kw']*1000/B['weight_kg'],1),
  kw_per_m2_with_chp_cooling_1p3MW=round(1300/358,2), kw_per_m2_with_chp_cooling_10p4MW=round(10400/1691,2),
  units_for_4p3GW=round(n_units), skid_area_acres_4p3GW=round(n_units*skid_m2/4046.86,1),
  weight_kt_4p3GW=round(n_units*B['weight_kg']/1e6,1),
  years_of_factory_output_at_2GW_yr=round(4.3/2.0,2), years_at_5GW_yr=round(4.3/5.0,2),
  gas_input_GW_thermal_at_54pct=round(4.3/0.54,2),
  co2_Mt_per_yr_at_100pct_CF=[round(4.3e3*8760*c/1e9,1) for c in B['co2_kg_mwh']],
  note="DERIVED from datasheet; 4.3 GW is a permit ceiling, not an order; 100% capacity factor is an upper bound")
# fuel cost per MWh at gas price (ASSUMPTION worst/mid/best = $6/$4/$3 per MMBtu; heat rate from datasheet)
S1['fuel_cost_usd_per_MWh'] = {f"${p}/MMBtu": [round(p*h/1000,1) for h in B['heat_rate_hhv_btu_kwh']] for p in (3,4,6)}
S1['fuel_cost_note']="heat rate 5.811-7.127 MMBtu/MWh (datasheet) x ASSUMED gas price; fuel only"
out['bloom_derived_']=S1

# ---------- S2 the heat-recapture loop (#106/#26/#119) bottoming over Bloom exhaust (SIM) ----------
# exhaust heat available = 36% of fuel input LHV (datasheet '>36%', treated as a floor). TEG efficiency = ASSUMPTION worst/mid/best 3/5/8% (public single-digit class, the HHARV1 note)
# ORC (PUBLIC) 10/15/20% of >350 C heat = ASSUMPTION public class, not the.
S2={}
for name,effs in (('TEG_his_loop_class',(0.03,0.05,0.08)),('ORC_PUBLIC',(0.10,0.15,0.20))):
    gain=[0.36*e for e in effs]
    S2[name]={'added_points_of_electrical_eff':[round(100*g,2) for g in gain],
              'system_elec_eff_pct_from_54':[round(54+100*g,2) for g in gain]}
S2['CHP_use_heat_directly_total_eff']= "datasheet: total >90% (heat capture), >82.5% avg (CHP block); that is public Bloom, not the"
S2['verdict']="The loop on Bloom exhaust is a add-on: TEG class adds about 1.1/1.8/2.9 points; that is a SIM with ASSUMED TEG efficiency, and the pairing is not a replacement for Bloom."
out['heat_bottoming_over_bloom_']=S2

# ---------- S3  cooling-flow turbines/levers ('free power') ----------
# ASSUMPTIONS: 1 MW heat to water, dT 10 K; loop pressure drop that a turbine could take 1/2/4 bar; turbine+gen eff 50/60/70%
Q=1e6; cp=4186; dT=10
m=Q/(cp*dT); V=m/1000.0
S3=[]
for dp,eta in ((1e5,.5),(2e5,.6),(4e5,.7)):
    hyd=V*dp; elec=hyd*eta
    S3.append(dict(dp_bar=dp/1e5, eta=eta, hydraulic_W=round(hyd), recovered_W=round(elec), pct_of_1MW_heat=round(100*elec/Q,3)))
out['cooling_flow_turbine_']=dict(flow_kg_s=round(m,1), cases_worst_mid_best=S3,
  verdict="At most about 0.1-0.7% of the heat load as electricity, and the pressure the turbine takes must be paid by the pump (net <= 0 in a pumped loop). It only nets positive where flow is gravity-driven (the #151 aqueduct idea) and then it is small. SIM, assumptions stated.",
  basis="ASSUMED 1 MW heat, dT 10 K, turbine drop 1/2/4 bar, turbine+generator 50/60/70%")

# ---------- S4 Bloom 'in the stack' power density check vs the SOFC assumption ----------
out['sofc_power_density_check_']=dict(
  his_sim_assumption_kW_per_kg="0.05-0.3 (, SOFC converters incl. weight)", bloom_stationary_system_kW_per_kg=round(B['kw']/B['weight_kg'],4),
  verdict=" sim assumed SOFC converters of 0.05-0.3 kW/kg. Bloom's real stationary 325 kW system with skid is 0.025 kW/kg. Mobile SOFC may differ (smaller, lighter), but the low end of the range is 2x Bloom's real figure. Needs a sim re-run with a mobile SOFC datasheet before trusting #73 section energy.")

# ---------- COMPARISON B: Ozaki-II FP64 emulation (PAPER numbers + estimate) ----------
# paper: arXiv 2609.37693 (Mazumder, Calotoiu, Hoefler). GEMM counts Q: INT8 16, FP8(E4M3) 30 (34 at n=32768), FP4(E2M1) 59 (60 at n=32768); prior FP8 42, prior FP4 75.
Q=dict(INT8=16, FP8=30, FP4=59)
# public peaks per GPU, dense (Rillor/NVIDIA HGX tables /8; B300 FP64 1.2 TF; B200 37 TF; Rubin: Vera Rubin datasheet preliminary via paper ref [9])
gpus = {
 'B300': dict(FP4=108e15/8, FP8=36e15/8, INT8=167e12, fp64=1.2e12, w=1100),   # INT8 on B300 reduced: paper says rate cut to 167 TOP/s
 'B200': dict(FP4=72e15/8,  FP8=36e15/8, INT8=72e15/8/2, fp64=37e12, w=1000),
 'Rubin':dict(FP4=35e15,    FP8=17.5e15, INT8=250e12, fp64=33e12, w=1800),
}
# calibration (DERIVED from the paper): B300 FP4 scheme = 83x native FP64 at n=2^15. Native FP64 achieved >=75% of its 1.2 TF peak (paper VI-B) -> 0.9-1.2 TF
nat=(0.75*1.2e12,1.2e12)
eff_b300=[83*x for x in nat]               # effective FP64 flops/s of the paper's FP4 run
ideal_b300=gpus['B300']['FP4']/Q['FP4']
eta=[e/ideal_b300 for e in eff_b300]       # fraction of ideal (peak/Q) actually delivered, incl. all overhead
eta_w, eta_m, eta_b = eta[0], sum(eta)/2, eta[1]
B_out=dict(paper="arXiv 2609.37693, Mazumder/Calotoiu/Hoefler (ETH Zurich)", Q=Q, Q_prior=dict(FP8=42,FP4=75),
  b300_implied_effective_TF=[round(e/1e12,1) for e in eff_b300], b300_ideal_TF=round(ideal_b300/1e12,1),
  eta_worst_mid_best=[round(x,3) for x in (eta_w,eta_m,eta_b)],
  eta_note="ASSUMPTION: the same fraction of ideal (peak/Q) carries over to other chips. Paper itself: FP4 GEMMs reach 48-52% of peak via cuBLASLt on B300; GEMMs are >=75% of a call at n=2^15.")
rows={}
for g,d in gpus.items:
    r={}
    for f in ('INT8','FP8','FP4'):
        ideal=d[f]/Q[f]
        r[f]=dict(ideal_TF=round(ideal/1e12,1), est_TF=[round(ideal*x/1e12,1) for x in (eta_w,eta_m,eta_b)])
    r['native_fp64_TF']=round(d['fp64']/1e12,2)
    best=[max(r[f]['est_TF'][i] for f in ('FP8','FP4')) for i in range(3)]
    r['best_FP4_or_FP8_est_TF']=best
    r['speedup_vs_native_est']=[round(b*1e12/d['fp64'],1) for b in best]
    r['gflops_per_W_est']=[round(b*1e3/d['w'],1) for b in best]
    r['power_W_assumed']=d['w']
    rows[g]=r
B_out['public_gpus']=rows
# the block: FP8 dense PF from RESULTS- / CRYSTAL-IMPROVE- (model-only, worst/mid/best). FP4 = 2x FP8 (the block design). INT8 not specified in the block -> not used in the base case.
the = {
 'T3-M (1.2 kW)': dict(fp8=[6.59,9.69,18.53], w=1200),
 'T4-M (1.8 kW, crystal)': dict(fp8=[12.0,20.0,41.7], w=1800),
 'T4-P (3.6 kW)': dict(fp8=[19.78,29.26,56.50], w=3600),
 'Crystal T4-P sustained (8.0-8.8 kW)': dict(fp8=[61.1,93.2,146.8], w=8400),
}
H={}
etas=(eta_w,eta_m,eta_b)
for k,d in the.items:
    fp4=[2*x*1e15 for x in d['fp8']]; fp8=[x*1e15 for x in d['fp8']]
    # worst PF with worst eta, mid with mid, best with best
    est=[round(max(fp4[i]/Q['FP4'], fp8[i]/Q['FP8'])*etas[i]/1e12,1) for i in range(3)]
    H[k]=dict(est_TF=est, gflops_per_W=[round(e*1e3/d['w'],1) for e in est],
              x_vs_Rubin_est_same_formula=[round(est[i]/ (max(35e15/Q['FP4'],17.5e15/Q['FP8'])*etas[i]/1e12),2) for i in range(3)],
              x_vs_B300_est=[round(est[i]/rows['B300']['best_FP4_or_FP8_est_TF'][i],2) for i in range(3)],
              x_vs_B300_per_W=[round((est[i]/d['w'])/(rows['B300']['best_FP4_or_FP8_est_TF'][i]/1100),2) for i in range(3)])
B_out['his_block']=H
# INT8 full-rate what-if (SEALED option, not the): INT8 at FP8 rate, Q=16
B_out['sealed_whatif_int8_full_rate']={'FP8_rate_over_16_vs_FP4_rate_over_59': round((1/16)/(2/59),2),
  'note':'if the block kept INT8 at the FP8 rate (B300 cut it), INT8 path would give about 1.84x the FP4 path per peak. ASSUMPTION; sealed OI only.'}
B_out['rubin_nvidia_claim']="NVIDIA preliminary Vera Rubin datasheet (cited in the paper): FP64 33 TF, FP64 DGEMM 200 TF by Tensor Core emulation"
out['ozaki2_compare_']=B_out
json.dump(out, open('RESULTS-SIMS-.json','w'), indent=1)
print(json.dumps(out, indent=1)[:9000])
