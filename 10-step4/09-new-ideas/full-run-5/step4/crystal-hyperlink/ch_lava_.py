""" LAVA-LAMP CONCEPTS (the words : ''). These are PUBLIC principles applied as the:
heat-driven buoyant convection, two immiscible phases with matched densities, passive pump-free circulation, wax phase-change storage, and chaotic motion as an
entropy source (Cloudflare LavaRand). They are applied to: smart substance / fluid racks, hyper unit and orb (orb = heat source), floating / cycling crystals,
waste hubs, field dress, vessel flood layers, displays / crystal monitor, and randomness for the software items.
PUBLIC numbers: Rayleigh-Benard onset Ra_c = 1708 (rigid plates; Chandrasekhar 1961); turbulent scaling Nu ~ 0.1 Ra^(1/3) (approximately); water at 20-30 C beta ~2.1e-4 /K,
nu ~1e-6 m2/s, kappa ~1.43e-7 m2/s, k 0.6 W/mK; paraffin latent heat ~200-250 kJ/kg, melt points 20-70 C by grade (PCM literature); Stokes settling
U = 2 drho g r^2 / (9 mu); pumped liquid cold plates ~1e5-1e6 W/m2 (order); Cloudflare LavaRand: a wall of about 100 lava lamps in the San Francisco office is
filmed; the frames seed its CSPRNG alongside the OS sources (Cloudflare blog 2017; 2024 update adds other chaotic sources). Lava-lamp cycle: about 1-2 h warm-up,
blob cycles of tens of seconds to minutes (maker / observational, approx.). Writes LAVA-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
g=9.81
def ra(L,dT,beta=2.1e-4,nu=1e-6,kap=1.43e-7): return g*beta*dT*L**3/(nu*kap)
def conv(L,dT,k=0.6):
    R=ra(L,dT); Nu=max(1.0,0.1*R**(1/3)) if R>1708 else 1.0
    return dict(L_m=L,dT_K=dT,Ra=float('%.3g'%R),convecting=R>1708,Nu=round(Nu,1),q_W_m2=round(Nu*k*dT/L))
def onset_L(dT): return round((1708*1e-6*1.43e-7/(g*2.1e-4*dT))**(1/3)*1e3,2)  # mm
def stokes(r,drho,mu): return float('%.3g'%(2*drho*g*r*r/(9*mu)))
def pcm(m_kg,L_kJ=200,P_W=300): return dict(mass_kg=m_kg,stored_kJ=m_kg*L_kJ,minutes_at_W=round(m_kg*L_kJ*1e3/P_W/60,1),W=P_W)
out=dict(what=__doc__,
 convection=[conv(L,dT) for L in (0.005,0.02,0.1,0.5) for dT in (2,10,30)],
 onset_gap_mm={'%d K'%d:onset_L(d) for d in (1,10,30)},
 vs_pumped='passive single-phase convection gives ~1e2-1e4 W/m2 (table); pumped cold plates ~1e5-1e6 W/m2: passive loops suit low-flux parts, storage and the outer shell, not a 3.6 kW package. Two-phase thermosiphons (boiling, PUBLIC loop thermosyphons) close much of the gap with no pump.',
 crystal_cycle_speed_m_s={'1 mm crystal, drho 10 kg/m3, oil 0.1 Pa s':stokes(5e-4,10,0.1),'1 mm, drho 10, water':stokes(5e-4,10,1e-3),'1 cm blob, drho 1, glycerol-water 0.05 Pa s':stokes(5e-3,1,0.05),'1 cm blob, drho 1, water (Stokes overestimates; drag-limited)':stokes(5e-3,1,1e-3)},
 tunable='speed scales with drho and 1/mu: the heat source changes drho (thermal expansion), the ER / MR fields change mu - a lamp you can speed, slow or stop',
 pcm_field_dress=[pcm(m) for m in (1,2,4)],
 pcm_note='PCM vests (PUBLIC class) give minutes to about an hour at 300 W per few kg, with no power; a pumped loop with a battery runs longer per kg over long missions. Best: PCM buffer + small pump (hybrid); re-freeze needed.',
 applied={'smart substance / fluid racks':'two matched-density immiscible phases; heat makes blobs rise, cool and sink - pump-free movement of blobs / crystals and passive outer cooling loops; ER / MR fields gate it',
  'hyper unit + orb':'orb at the bottom as the heat source drives a convection cell around the crystals (natural circulation); wax PCM shell soaks transients',
  'crystals floating / cycling':'density-matched crystals cycle up and down at mm/s to um/s (table) - passes each crystal past cooling and the orb in turn',
  'waste hubs':'gravity / density phase separation (oil-water, sludge settling - PUBLIC separator practice), digester gas-lift and thermal mixing with less pump power',
  'field dress':'PCM inserts in the carrier and helmet (table); passive, silent, no battery',
  'vessel flood layers':'density-stratified layers that separate and settle by themselves; warm-layer convection for passive heat spreading',
  'displays / crystal monitor':'two-phase blob display (lava / ferrofluid art class) as a slow ambient display or status indicator; not a pixel display (seconds-scale motion)',
  'security / randomness':'camera frames of chaotic flow as an extra seed mixed into the OS CSPRNG (LavaRand pattern); never a replacement for the CSPRNG; needs health tests (e.g. NIST SP 800-90B) and tamper-proof capture'},
 honest=['passive convection is slow and weak next to pumps; it saves pump power and parts, it does not raise peak cooling','blob motion is seconds-scale: fine for storage, mixing and display, too slow for logic','PCM runs out and must re-solidify','physical entropy only adds to a CSPRNG'],
 options_kept=['single-phase convection loop','two-phase thermosiphon','matched-density immiscible pair','PCM buffer','PCM + pump hybrid','ER / MR-gated lamp','chaotic-flow entropy seed','ambient blob display'],
 tiers=dict(C='all',M='field dress PCM, vessel layers',P='sealed mixes with the reserved items'),
 candidates=[dict(item='orb-driven convection hyper unit with ER/MR-gated crystal cycling',sealed=False),dict(item='lava concepts x the reserved / secret items',sealed=True,note='named only')])
a=json.dumps(out,sort_keys=True); b=json.dumps(dict(out,convection=[conv(L,dT) for L in (0.005,0.02,0.1,0.5) for dT in (2,10,30)]),sort_keys=True)
out['pass2']='unchanged (deterministic re-run)' if a==b else 'moved'
fd=os.open(H+'LAVA-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for r in out['convection']: print(r)
print(out['onset_gap_mm'],out['crystal_cycle_speed_m_s'],out['pcm_field_dress'],out['pass2'])
