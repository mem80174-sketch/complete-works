""" PROTECTIVE FIELD DRESS (the words : use the stuff to make what troops wear, clothes included, much stronger and safer to survive).
PROTECTIVE ONLY - survival, not weapons. Field dress = the combat field uniform and all worn gear (clothing, plates, carrier, helmet, boots, gloves, pack).
Earlier wearable / armour mentions in the specs and ledgers (searched: master table + filed spec texts; the words log was not searched): no body-armour or field item.
Nearest: PN-8E2.txt line 1153 (item 6157, hermit-crab whole-shell swap - a unit swaps its protective shell: armored, insulated, flotation, solar; tier M) - a machine
shell, not a wearer; PPA-20A.txt lines 1150 / 1227 and PPA-17.txt line 480 (wearable / handheld package settings) - electronics form factors.
PUBLIC baselines: NIJ Standard 0123.00 (Oct 2023): HG1 = old II, HG2 = old IIIA, RF1 = old III (7.62x51 M80 9.5 g at 847 m/s; 7.62x39 MSC at 732 m/s; 5.56 M193 3.6 g
at 990 m/s), RF2 = RF1 + 5.56 M855 4.0 g at 950 m/s, RF3 = old IV (.30-06 M2 AP 10.8 g at 878 m/s); NIJ 0101.06 back-face signature <= 44 mm (no single hit > 50 mm);
STF-Kevlar (Lee, Wetzel & Wagner, J Mater Sci 38, 2825, 2003): equal ballistic performance per areal density with fewer, thinner, more flexible layers (silica
~450 nm, 55-65 vol%); Cunniff fibre parameter U* = (sigma eps / 2 rho) sqrt(E / rho), V50 ~ (U*)^(1/3) (Cunniff 1999, 18th Int. Symp. Ballistics) with PUBLIC
datasheet fibre values; ER 130 kPa (<10 ms), MR ~100 kPa (ms; coils 10-100 ms) (METEOR / SMARTSUB sources); plate areal densities are market-typical approximate
values from maker spec sheets (marked ~). Writes PROTECTIVE-FIELD-DRESS-.json (new). Advanced / sensitive combinations: sealed files only."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
THREATS=[('HG2 class handgun (old IIIA)',None,None),('RF1: 7.62x51 M80',9.53e-3,847),('RF1: 5.56 M193',3.63e-3,990),('RF2: 5.56 M855',4.0e-3,950),('RF3: .30-06 M2 AP',10.8e-3,878)]
FIB={'UHMWPE (Dyneema SK76-class, PUBLIC datasheet)':(3.6e9,116e9,0.031,970),'aramid (Kevlar KM2-class)':(3.4e9,82e9,0.0355,1440),'PBO (Zylon-class)':(5.8e9,270e9,0.025,1560),'high-strength steel wire (approx.)':(2.0e9,200e9,0.02,7850)}
def threats: return [dict(threat=n,mass_g=round(m*1e3,2) if m else None,v_m_s=v,energy_kJ=round(0.5*m*v*v/1e3,2) if m else 'handgun class') for n,m,v in THREATS]
def fibres:
    out=[]
    for n,(s,E,e,r) in FIB.items:
        U=(s*e/(2*r))*math.sqrt(E/r); out.append(dict(fibre=n,U_star=float('%.3g'%U),V50_scale_m_s=round(U**(1/3))))
    return out
BASE=[dict(item='soft HG2 vest panel (aramid / UHMWPE)',areal_kg_m2='~4-6'),dict(item='RF1 standalone UHMWPE plate',areal_kg_m2='~15-20'),dict(item='RF3 ceramic (B4C / SiC / alumina) + backer',areal_kg_m2='~30-48'),
      dict(item='STF-aramid soft panel',areal_kg_m2='same per protection as neat aramid; thinner, more flexible (Lee 2003)')]
def his_options:
    return {'#382 meteorite interlock':'interlocked ceramic / composite tiles: crack deflection 1.16-1.84x (METEOR) and damage kept to one tile -> better multi-hit and flex than a monolith plate; the energy still has to be stopped by mass and fibre (no weight saving by itself)',
            'meta stretch / flex / breathe':'auxetic / breathable spacer layers between plate and body: airflow and fit; trauma-pad spreading',
            'smart substance - STF / non-Newtonian gel':'proven: STF in aramid keeps protection per weight with fewer, thinner layers -> flexible soft armour for arms, legs, collars (PUBLIC)',
            'smart substance - ER / MR fluids':'stiffen on command at 100-130 kPa in 1-10 ms: far below bullet contact pressures and slower than a ballistic event (~0.1 ms) - no ballistic gain; useful as switchable joint bracing, blast-pressure and fall / crush protection, load carriage that locks when standing',
            'crystals and shells':'ceramic strike faces are crystal-class (B4C, SiC); the shell forms (Rubik / hex / capsule) map to segmented plates and helmet shells',
            'couplers and forces':'magnet-edge / quick couplers for fast plate swap and casualty access; Pascal-pressure bladders for fit and trauma spreading',
            'ion / electron trapping':'trapped-charge buffers for worn electronics (ACTIVE2); no ballistic role',
            'cooling and heat':'pumped-substance cooling layer under the plates: PUBLIC liquid-cooled garments remove ~100-300 W; armour blocks sweat evaporation over its area - cooling is the biggest wearability gain',
            'sensing (capacitive node shell, WRAPVID3)':'hit-location and back-face sensing through the carrier: where and how hard a hit landed, for triage; also fit / pressure mapping',
            'power':'the batteries and harvesting (PPA-18 harvest directions) for cooling and sensors; mass cost counted against the protection budget',
            'clothing':'STF-treated or UHMWPE-knit garments: cut and fragment resistance in clothes (PUBLIC cut-resistant fibres); not rifle protection'}
def honesty:
    return {'beats baseline':['flexible soft coverage at equal weight (STF)','multi-hit and crack containment in interlocked tiles','heat burden (active cooling) and casualty triage (sensing)','fast plate swap / quick couplers','switchable bracing for blast / falls (ER / MR)'],
            'does not beat':['rifle protection per kg: stopping RF1-RF3 energy (1.8-4.2 kJ) still needs ceramic + fibre mass of about the market areal densities; no listed method removes that','ER / MR fluids do not stop bullets (100-130 kPa, ms response)','the electronics add mass and power load'],
            'needs test':'every option must be tested to NIJ 0101.06 / 0123.00 (RF / HG) and fragment V50 (e.g. STANAG 2920 with fragment simulators) before any claim; back-face <= 44 mm'}
def tiers:
    return {'M':'combat field dress (the willingness: military items that save troops lives); generic here; detail beyond PUBLIC-level sealed','C':'police / first responders (HG / RF1 vests, cooling, sensing, STF sleeves); civilian protective wear (cut / impact / heat)','P':'tightest-held best mix (sealed file)','best':'the pick; ties stay ties'}
a=dict(threats=threats,fibres=fibres,baselines=BASE,his_options=his_options,honesty=honesty,tiers=tiers,
       options_kept=['clothing','plates (front / back / side)','carrier','helmet','boots','gloves','pack','cooling layer','sensing layer','power','quick couplers','interlocked tiles','STF soft coverage','ER / MR bracing'],
       candidates=[dict(item='interlocked-tile plate with STF soft coverage, pumped cooling layer and capacitive hit sensing (generic)',sealed=False),dict(item='advanced material / secret combinations for field dress',sealed=True,note='named only; sealed file')])
b=json.dumps(dict(threats=threats,fibres=fibres),sort_keys=True)
out=dict(what=__doc__,**a,pass2=('unchanged' if b==json.dumps(dict(threats=a['threats'],fibres=a['fibres']),sort_keys=True) else 'moved')+' (deterministic re-run)')
fd=os.open(H+'PROTECTIVE-FIELD-DRESS-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print(a['threats']); print(a['fibres']); print(out['pass2'])
