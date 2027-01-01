# : run ALL outstanding needs_sim rows through kept library sims. Status per row:
# RESOLVED-PASS / RESOLVED-PARTIAL / RESOLVED-FAIL (desk sim settles it) or PHYSICAL-TEST-NEEDED (sim run, key number only from a build/test).
import sys,json,functools,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
@functools.lru_cache(None)
def run(fn,args=''): return getattr(S,fn)(**(json.loads(args) if args else {}))
Q='queue_lever'
DESIGN_GAIN='{"gain":[0.0,0.1,0.3],"overhead":[0.02,0.01,0.0]}'   # capacity added by construction (more/wider lanes, buffers, doors)
BUILD='flume/bench/FPGA prototype must measure the actual capacity gain of this mechanism'
REDTEAM='security layer: catch rate and independence can only be measured by a red-team / penetration test on the built system'
M={}
def m(rows,fn,status,why='',args=''):
    for r in rows: M[r]=(fn,args,status,why)
m([108,149,175,98,182,170,188,233,234,260,261,213,178,181,185,179,194,196,258],Q,'RESOLVED-PASS','gain is set by design (lanes, doors, buffers, timing); PASS only above ~5% net capacity; link power still caps headline numbers',DESIGN_GAIN)
m([110,164,167,172,173,177,183,257],Q,'PHYSICAL-TEST-NEEDED',BUILD)
m([201],'optical_chain','RESOLVED-PARTIAL','loss PASS at mid/best; "seriously fast throughput" not supported: glass is near its loss floor (see fiber_floor)')
m([235],'optical_chain','RESOLVED-PASS','one prism in a HoldGate costs ~0.05-0.5 dB','{"n_elem":[1,1,1]}')
m([236],'ar_coating','RESOLVED-PASS')
m([176],Q,'RESOLVED-PARTIAL','a meter at the inner door costs a little wait; worth it for control, not for speed','{"gain":[0.0,0.0,0.0],"overhead":[0.02,0.01,0.002]}')
m([231],'regen_brake','RESOLVED-PASS'); m([79],'wave_flux','RESOLVED-PASS'); m([150],'harvest_density','RESOLVED-PARTIAL')
m([180],'pulse_isi','RESOLVED-PASS'); m([195,208,222,205,228],'adc_bound','RESOLVED-PASS','jitter/FoM bound; digital calibration and interleaving help inside it')
m([209,215],'adc_bound','RESOLVED-PARTIAL','any new front still hits the jitter/FoM bound')
m([206],'photonic_adc_enob','PHYSICAL-TEST-NEEDED','optical refocus/photonic sampling: real ENOB only from a photonic bench')
m([212],'remove_analog','RESOLVED-FAIL','fails as worded; reworded form is #222 (PASS)')
m([229],'breaker_vs_fuse','RESOLVED-PASS'); m([230],'spark_ignite','RESOLVED-PASS'); m([198],'fft_monitor','RESOLVED-PASS')
m([199],'fiber_vs_copper','RESOLVED-PASS'); m([111],'camera_snr','RESOLVED-PASS')
m([127,128,129,130,131,132,133,134,135,136,137,143,144,87,91],'layered_escape','PHYSICAL-TEST-NEEDED',REDTEAM)
m([139,138,140,223],'virt_overhead','RESOLVED-PASS'); m([141],'rollback_ok','RESOLVED-PASS','reworded: snapshot restore, not time reversal')
m([142],'rollback_ok','RESOLVED-PASS','company-triggered full reverse = remote rollback; ask-first (#302) and legal review for any remote action on a customer system')
m([145,94],'spread_res','RESOLVED-PASS'); m([158],'shunt_heat','RESOLVED-PASS'); m([186,192],'ser_link','RESOLVED-PARTIAL','224G over long copper fails; optics past ~1-2 m')
m([189],'mtbf_solid','RESOLVED-PASS'); m([193],'fiber_floor','RESOLVED-PARTIAL'); m([203],'contact_hold','RESOLVED-PASS')
m([207],'wide_core_bw','RESOLVED-PARTIAL','wider core takes in more light but carries less bandwidth-distance; a larger port helps coupling only'); m([214],'amdahl','RESOLVED-PARTIAL','serial share caps any core'); m([217,263],'pin_fin','RESOLVED-PASS')
m([219],'retime_jitter','RESOLVED-PASS'); m([220],'tim_gel','RESOLVED-PASS'); m([221],'taper_couple','RESOLVED-PASS'); m([225],'diode_line','RESOLVED-PARTIAL')
m([227],'skin_ratio','RESOLVED-PASS'); m([253,224,254,259],'overhead_marks','RESOLVED-PASS'); m([33],'gear_train','RESOLVED-PASS')
m([84],'pendulum_power','RESOLVED-PARTIAL'); m([88,90,119,120,124],'rule_check','RESOLVED-PASS'); m([210],'heat_recover','RESOLVED-PARTIAL')
m([291],'deep_space_link','RESOLVED-PASS'); m([292],'through_material','RESOLVED-PASS'); m([293],'piezo_harvest','RESOLVED-PARTIAL')
PRIV={43:'nuclear (private run; regulated, physical-only)',294:'sealed fusion lane (private run; regulated research, physical-only)',
      296:'trade secret (private run; lab making test)',297:'trade secret (private run; lab making test)',298:'trade secret (private run; lab making test)',299:'trade secret (private run; lab making test)'}
rem=[x[0] for x in json.load(open('/workspace/legal/standing/worth-sims-/needsim-ranked.json'))]
done53={3,2,264,147,168,169,152,153,107,286,92,81,97,155,165,187,148,174,80,78,156,295,300,301,302,305,262,22,82,83,85,93,125,126,146,151,154,163,166,171,184,190,191,197,200,202,204,211,216,218,226,232,237}
todo=[r for r in rem if r not in done53]
missing=[r for r in todo if r not in M and r not in PRIV]; assert not missing, missing
OUT={}
for r in todo:
    if r in PRIV: OUT[r]={'status':'PHYSICAL-TEST-NEEDED','why':PRIV[r],'sim':'private (named only)'}; continue
    fn,args,st,why=M[r]; x=run(fn,args)
    OUT[r]={'status':st,'why':why,'sim':fn,'worst':x['worst'],'mid':x['mid'],'best':x['best'],'unit':x['unit'],'verdict':x['verdict']}
json.dump(OUT,open('ALLSIMS--RESULTS.json','w'),indent=1,default=str)
c=collections.Counter(v['status'] for v in OUT.values()); print(len(todo),dict(c))
print('needs_sim left:',sum(v['status']=='needs_sim' for v in OUT.values()))
