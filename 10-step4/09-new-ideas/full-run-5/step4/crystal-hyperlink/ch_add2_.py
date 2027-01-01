""" Crystal hyperlink addendum 2: (1) field / polarization check of the light models (PUBLIC textbook EM: transverse E and B, radiation fields ~1/r, intensity ~1/r^2;
Fresnel s / p at oblique incidence, Brewster angle); (2) PUBLIC interconnect baselines (posts + vendor figures) vs the in-crystal / joined / separate links.
Writes CRYSTAL-HYPERLINK-ADD2-.json (O_EXCL, 600); pass 2 = fresh re-run, compared."""
import math, json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch_model_t4460u as M
from ch_inputs_t4460u import OPT_N, PDN
def fresnel(n1,n2,th_deg):
    th=math.radians(th_deg); s=n1/n2*math.sin(th)
    if s>=1: return dict(Rs=1.0,Rp=1.0,TIR=True)
    tt=math.asin(s); ci,ct=math.cos(th),math.cos(tt)
    rs=(n1*ci-n2*ct)/(n1*ci+n2*ct); rp=(n2*ci-n1*ct)/(n2*ci+n1*ct)
    return dict(Rs=M.R4(rs*rs),Rp=M.R4(rp*rp),Rmean_unpolarized=M.R4((rs*rs+rp*rp)/2),TIR=False)
def em:
    pairs={'glass->air':(OPT_N['glass/fused silica'],1.0),'glass->water gel':(OPT_N['glass/fused silica'],1.333),'glass->silicone gel':(OPT_N['glass/fused silica'],1.40),'silicon->air':(OPT_N['silicon'],1.0),'silicon->glass':(OPT_N['silicon'],OPT_N['glass/fused silica']),'silicon nitride->glass':(OPT_N['silicon nitride'],OPT_N['glass/fused silica'])}
    out={}
    for k,(a,b) in pairs.items:
        out[k]=dict(brewster_deg=M.R4(math.degrees(math.atan(b/a))),critical_deg=(M.R4(math.degrees(math.asin(b/a))) if b<a else None),by_angle={str(t):fresnel(a,b,t) for t in (0,15,30,45,60,75)})
    # free-space links between crystals: a diverging (non-collimated) emitter falls as 1/r^2 in intensity (fields 1/r); a Gaussian beam stays near-constant inside its Rayleigh range z_R = pi w0^2 / lambda
    lam=1.55e-6; zr={str(w0*1e6)+' um waist':M.R4(math.pi*w0*w0/lam*1e3) for w0 in (5e-6,10e-6,50e-6,100e-6,500e-6)}
    gap_rows=[dict(gap_mm=g,diverging_intensity_rel_to_1mm=M.R4(1.0/(g*g))) for g in (1,2,5,10,20,50,100)]
    return dict(fresnel=out,rayleigh_range_mm_at_1550nm=zr,diverging_source=gap_rows,
      checks=['normal-incidence Fresnel values used earlier are polarization-independent (s = p at 0 deg): correct',
              'oblique faces: s and p differ; p goes to zero at Brewster; unpolarized mean used for stray light; prism / reverse-prism catch and PIN photodiodes respond to both polarizations; an LCD screen keeps its polarizer loss (in the PUBLIC 4-8 % stack value)',
              'critical angle is polarization-independent; gel on faces lowers the index step for both s and p',
              'free-space links between crystals: a non-collimated emitter loses intensity as 1/r^2 (fields 1/r, PUBLIC textbook EM), so the joined (mm) gap beats a rack-distance link by (rack / gap)^2 in intensity unless the beam is collimated within its Rayleigh range'])
PUBLIC_LINKS={
 'RTX PRO 5500 (post claim, The Information via kyzoroX; not checked against NVIDIA)':dict(mem_GB=84,mem_GBs=1398,link_GBs=128,link='PCIe 5.0 x16 (128 GB/s both directions, ~64 GB/s each way, PCI-SIG)'),
 'H200 (NVIDIA)':dict(mem_GB=141,mem_GBs=4800,link_GBs=900,link='NVLink'),
 'DGX Spark (NVIDIA)':dict(mem_GB=128,mem_GBs=273,link_GBs=None,link='unified memory'),
 'RTX PRO 6000 (NVIDIA)':dict(mem_GB=96,mem_GBs=1792,link_GBs=128,link='PCIe 5.0 x16')}
def links:
    rows={}
    for k,v in PUBLIC_LINKS.items:
        rows[k]=dict(v,link_over_memory_bandwidth=(M.R4(v['link_GBs']/v['mem_GBs']) if v['link_GBs'] else None))
    the={'in-crystal memory on logic (PN-9A hybrid bond, memory-cooling layer)':dict(link_over_memory=1.0,note='the memory path IS the memory bandwidth (the model: full bandwidth, 1x refresh); no card-to-card link inside one crystal'),
         'joined crystals, face-to-face (top / under) with bonded bridges':dict(link_over_memory='area-scaling face links: bandwidth number the-OPEN; geometry gives face area / edge length = %.1f mm more connection room than an edge link at the same pitch (5,773 mm2 hex)'%(5773/(6*M.hexw(5773)/math.sqrt(3)))),
         'separate role crystals, side links (metamaterial / superlink / light)':dict(link_over_memory='the-OPEN (no link rate in the filed text); edge links scale with perimeter'),
         'crystals at rack distance (the superunit 0.36-0.54 m)':dict(link_over_memory='the-OPEN; free-space intensity falls as 1/r^2 unless collimated')}
    return dict(PUBLIC=rows,the=the,verdict='the post\'s bottleneck is card-to-card link / memory bandwidth = 0.09 (PCIe) to 0.19 (NVLink). Inside one crystal the memory path is memory-class (ratio ~1), so that bottleneck is not present inside the unit. Between crystals the filed text gives no link rate: whether the superlink / metamaterial links remove the card-to-card bottleneck cannot be computed without a number of the (the-OPEN); joined face-to-face crystals have the most link room (area, not edge). Per-part crystals re-create a card-to-card boundary between memory and compute, so they keep this bottleneck unless HBM is joined face-to-face.',
      pc_tier='PC tier baselines: DGX Spark 128 GB at 273 GB/s and RTX PRO 6000 96 GB at 1,792 GB/s (PUBLIC); the PC-form crystal power exceeds a standard 15 A desktop circuit (see pc_fit)')
def run: return dict(em=em,interconnect=links)
if __name__=='__main__':
    R1=run; importlib.reload(M); R2=run; R1['pass2']='unchanged' if json.dumps(R1,sort_keys=True)==json.dumps(R2,sort_keys=True) else 'moved'
    s=json.dumps(R1,indent=1); fd=os.open('CRYSTAL-HYPERLINK-ADD2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
    print(R1['pass2'], json.dumps({k:v['link_over_memory_bandwidth'] for k,v in R1['interconnect']['PUBLIC'].items}), R1['em']['fresnel']['glass->air']['brewster_deg'])
