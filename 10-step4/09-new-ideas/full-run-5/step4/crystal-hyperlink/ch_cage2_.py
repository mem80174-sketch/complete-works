""": the orb drawing (energy / electricity pattern under the orb, lines down to the rack) with the later words: that underneath part wraps all around the orb.
Variant: the under-structure becomes a full shell / cage around the orb source in every direction. Walked against: orb with the under-feed only, floating orb, and the
hyper unit (orb + substance rack + crystals in the Rubik / hex / capsule shell). Tests: power feed, field containment, holding / moving crystals, light capture, heat
through to the stacked cooling. The couplers / forces and wrap all-in-ones; all sizes (orb radius walk as in ORB; scale radii from SCALES2). PUBLIC values marked;
cage fill fraction, wire reflectivity and the under-feed cone are SWEEP. Writes CRYSTAL-HYPERLINK-CAGE2-.json (new; supersedes CAGE v1, whose heat rows used a solid shell - opaque - while its light rows used a cage with gaps; v2 scales the wrap heat path by the same fill share). No packet."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
R_REFL={'silver (PUBLIC ~0.95 visible)':0.95,'aluminium (PUBLIC ~0.9)':0.90,'copper (PUBLIC ~0.6 visible, ~0.97 IR)':0.60,'ITO transparent conductor (PUBLIC ~85-90 % transmit)':None}
FILL=(0.02,0.05,0.1,0.2,0.4)                  # SWEEP: share of the 4pi solid angle the cage conductors cover
CONE=(10,20,30,45)                            # SWEEP: half-angle (deg) of the under-feed (the lines below the orb)
def capture:
    rows=[]
    for th in CONE:
        occ=(1-math.cos(math.radians(th)))/2
        rows.append(dict(case='under-feed only',cone_deg=th,blocked_share=round(occ,4),to_crystals=round((1-occ)*0.9998,4),note='light hitting a dark feed is lost; full surround above (ORB) captures 0.9998 of the rest'))
    for f in FILL:
        for m,R in R_REFL.items:
            if R is None: esc=1-f*0.12   # light through a transparent conductor cage: ~12 % lost where it covers
            else: esc=(1-f)/(1-f*R)      # reflective cage: light hitting wire goes back into the cavity and tries again (integrating-cavity recycling, orb re-absorption neglected)
            rows.append(dict(case='full wrap cage',fill=f,cage=m,to_crystals=round(esc*0.9998,4)))
    return rows
def feed:
    out=[]
    for N in (1,4,8,16,64,256):
        out.append(dict(feed_paths=N,where='under-feed' if N<=4 else 'full wrap',I2R_vs_single_path=round(1/N,4),skew='zero if paths are equal length (the superlink H-tree [0019]); a single under-feed has none to equalise',
                        current_density_vs_single=round(1/N,4)))
    return out
def contain:
    rows=[]
    for f_ghz in (0.001,1,10,100):
        lam=0.2998/f_ghz
        for L_mm in (0.1,1,10):
            se=20*math.log10(lam/(2*L_mm/1e3)) if lam>2*L_mm/1e3 else 0.0
            rows.append(dict(f_GHz=f_ghz,aperture_mm=L_mm,cage_SE_dB_per_aperture=round(se,1)))
    return dict(rows=rows,static_E='closed grounded conductor: zero static E outside from charges inside (Gauss); under-feed only: no containment (0 dB)',
                static_B='a plain conductor cage does not stop DC / low-frequency magnetic field; needs high-permeability (mu-metal class, PUBLIC) layer',
                light='a cage with gaps passes light by design; containment of light is done by the crystal shell / reflectors, not the cage')
def heat:
    rows=[];k=400.0   # copper (PUBLIC)
    for r_mm in (0.125,1,8,64,215.5):
        r=r_mm/1e3
        for leg_share in (0.01,0.05):
          for f in FILL+(1.0,):
            A=leg_share*4*math.pi*r*r; L=r      # under-feed legs: total section share of the orb area, length ~ r down to the rack
            R_under=L/(k*A)
            # full wrap: copper shell r..2r, then to the cooling face (one stacked face); spherical conduction
            R_wrap=(1/r-1/(2*r))/(4*math.pi*k)/f    # cage of fill share f (f=1: solid shell, opaque - only for an electric-only orb)
            rows.append(dict(orb_r_mm=r_mm,under_leg_share=leg_share,cage_fill=f,K_per_W_under=round(R_under,4),K_per_W_wrap=round(R_wrap,4),wrap_gain_x=round(R_under/R_wrap,1),
                             dT_per_W_under=round(R_under,4),dT_per_W_wrap=round(R_wrap,4)))
    return dict(rows=rows,note='orb-side heat only (the orb itself). Crystal / part heat still goes through the shell to the stacked cooling (HYPER2 / ACTIVE2). A full wrap is also a heat-spreading path to every cooled face.')
def hold_move:
    rows=[]
    for r_mm in (1,8,64,215.5):
        for gap_mm in (0.5,2,10):
            d_under=2*r_mm+gap_mm; d_wrap=gap_mm
            rows.append(dict(orb_r_mm=r_mm,crystal_gap_mm=gap_mm,dipole_force_wrap_vs_under_on_top_crystal=round((d_under/d_wrap)**4,1)))
    return dict(rows=rows,rule='magnet / ion / polar drivers on the wrap sit next to every crystal; from the under-feed only, a crystal on top is ~2r farther (dipole force ~ 1/d^4)',
                his_options='couplers: HoldGate fixed / tiny, magnet edge (all three), flexible wrap tiny / sway, gel fill tiny / sway; forces: magnet, ion, polar, flow, contact, Pascal pressure (PASCAL file)',
                floating='a full wrap of electrodes IS the PUBLIC trap geometry for a levitated emitter (Paul trap ring and end caps, multipole electrodes): the wrap is how a floating orb is held; under-only holds a seated orb, not a floating one')
def scales:
    return [dict(scale=s,orb_shell_r_m=r,wrap='cage on a sphere of this radius; wire / shell mass and power fed in parallel paths') for s,r in
            (('chip',0.002),('PC',0.03),('rack (19")',0.149),('container',1.099),('room',1.424),('building (10 m room width)',4.924))]
def summary:
    return {'power feed':'wrap wins: N parallel equal-length paths cut I^2R and current density by N; under-feed is one path family',
            'field containment':'wrap wins: closed grounded cage gives static E and RF shielding (aperture rule); DC magnetic needs a mu-metal layer either way; under-feed gives none',
            'holding / moving crystals':'wrap wins for drivers next to every crystal (dipole force ratio grows as ((2r+g)/g)^4); for a floating orb the wrap is the trap electrode set',
            'light capture':'trade: the cage blocks its fill share; a reflective cage recycles most of it (fill 0.1: silver 0.994, aluminium 0.989, ITO 0.988, copper 0.957 of the light still reaches crystals); under-feed blocks its cone (10 deg: 0.8 %, 45 deg: 14.6 %)',
            'heat (orb side)':'wrap wins by 2 x fill / leg share (fill 0.1 vs legs 1 %: 20x; vs legs 5 %: 4x; a solid shell 40-200x but opaque, so only for an electric-only orb); part heat still goes through the shell into the stacked cooling as in HYPER2 / ACTIVE2',
            'vs floating orb':'wrap + floating orb = trap; power to a floating emitter stays the limit (FLOAT: uW-W PUBLIC)','vs hyper unit':'the wrap sits inside the shell between orb and substance; it can carry the rack drivers, the feed and a heat path; ties with the hyper unit on the part-heat route'}
a=dict(capture=capture,feed=feed,containment=contain,heat=heat,hold_move=hold_move,scales=scales,summary=summary)
b=dict(capture=capture,feed=feed,containment=contain,heat=heat,hold_move=hold_move,scales=scales,summary=summary)
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run of every walk)')
fd=os.open(H+'CRYSTAL-HYPERLINK-CAGE2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print([r for r in a['capture'] if r.get('fill')==0.1]); print([r for r in a['heat']['rows'] if r['orb_r_mm']==64 and r['cage_fill'] in (0.1,1.0)]); print(out['pass2'])
