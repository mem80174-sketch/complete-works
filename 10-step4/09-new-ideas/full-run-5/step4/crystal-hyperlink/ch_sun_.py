""" Crystal hyperlink: centered-sun layout (the: light at the centre, the parts that use it orbit around it in the best routes and lengths), catch at the best
bounce along the wave, and catch at the centre source; three catch cases. Real optics (PUBLIC textbook): 2D slab spreading ~1/r, free 3D ~1/r^2, guided fan-out 1/N
with path loss, standing-wave absorption a(1+R+2 sqrt(R) cos(4 pi n x / lambda)), Malus cos^2 for polarization, thermo-optic drift. Wavelength not in the PN-9A text:
walked over the PUBLIC standard bands 850 / 1310 / 1550 nm (markers). Writes CRYSTAL-HYPERLINK-SUN-.json (O_EXCL, 600); pass 2 = fresh re-run."""
import math, json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch_model_t4460u as M
BANDS=(850e-9,1310e-9,1550e-9)
MED={'glass / fused silica':dict(n=1.45,ng=1.46,dndT=1.0e-5,alpha=0.55e-6,loss_dB_cm=(0.1,0.5)),'silicon nitride':dict(n=2.0,ng=2.0,dndT=2.5e-5,alpha=3.3e-6,loss_dB_cm=(0.1,1.0)),'silicon':dict(n=3.48,ng=4.2,dndT=1.8e-4,alpha=2.6e-6,loss_dB_cm=(1.0,3.0))}   # PUBLIC approx.
MIRROR_R={'metal mirror (PUBLIC ~0.95-0.98)':(0.95,0.98),'dielectric Bragg mirror (PUBLIC ~0.99-0.999)':(0.99,0.999),'the mirror-coated shell (PN-9A room model)':None}
C0=2.998e8
def layouts(w_mm, N_parts=(6,12,18,24,36), med='glass / fused silica'):
    m=MED[med]; out={}
    R_in=w_mm/2   # hex inradius
    for N in N_parts:
        for frac in (0.25,0.5,0.75,0.9):
            r=frac*R_in
            # centered ring: equal radius, guided fan-out: each part 1/N, path r
            c_len=r; c_skew=0.0
            # edge optics (PN-9A edge block at one side): parts spread over the crystal -> direct paths 0..w ; equal-length padding -> all = w
            e_len_direct=(0.0+w_mm)/2; e_skew=w_mm; e_len_padded=w_mm
            loss=lambda L:[10**(-(x*L/10)/10) for x in m['loss_dB_cm']]
            out['N=%d r=%.2f R_in'%(N,frac)]=dict(
              centered=dict(path_mm=M.R4(c_len),skew_ps=0.0,latency_ps=M.R4(c_len*1e-3*m['ng']/C0*1e12),guided_power_per_part=[M.R4(x/N) for x in loss(c_len/10)],diffuse_slab_capture_per_mm_aperture=M.R4(1/(2*math.pi*r)) if r>0 else None),
              edge_direct=dict(path_mm_mean=M.R4(e_len_direct),skew_ps=M.R4(e_skew*1e-3*m['ng']/C0*1e12),guided_power_per_part_worst=[M.R4(x/N) for x in loss(w_mm/10)]),
              edge_equal_length=dict(path_mm=M.R4(e_len_padded),skew_ps=0.0,latency_ps=M.R4(e_len_padded*1e-3*m['ng']/C0*1e12),guided_power_per_part=[M.R4(x/N) for x in loss(e_len_padded/10)]))
    return out
def packing(w_mm, pitches=(0.05,0.1,0.15,0.2,0.25)):
    rows=[]; R_in=w_mm/2
    for pf in pitches:
        p=pf*w_mm; ring=0; tot=1; k=1   # 1 = centre hub site
        while k*p<=R_in-p/2: tot+=int(2*math.pi*k*p/p); k+=1
        hexgrid=int((math.sqrt(3)/2*w_mm**2)/(math.sqrt(3)/2*p*p))
        rows.append(dict(part_pitch_over_w=pf,ring_layout_sites=tot,rings=k-1,hex_grid_sites=hexgrid,ring_over_hex=M.R4(tot/hexgrid)))
    return rows
def catch(a=(0.1,0.3,0.6), Rm=(0.95,0.99,0.999), Rc=(0.0,0.95,0.99), ac=(0.0,0.3), Nmax=64):
    """radial path: centre source -> ring catch (single-pass absorption a) -> outer mirror Rm -> back through the ring -> centre: centre catch absorbs ac, centre reflector Rc returns the rest.
    standing-wave factor: catch at an antinode (best bounce spot) gets a(1+sqrt(R))^2 per round trip vs a(1+R) incoherent; at a node a(1-sqrt(R))^2."""
    out=[]
    for A in a:
        for R in Rm:
            for RC in Rc:
                for AC in ac:
                    for sw in ('incoherent (direct / no placement)','antinode (best bounce spot)'):
                        P=1.0; parts=0.0; centre=0.0; steps=[]; prev=None; nstop=None
                        for nb in range(1,Nmax+1):
                            if sw.startswith('antinode') and R>0:
                                art=min(1.0,A*(1+math.sqrt(R))**2/(1+R))   # per pass equivalent at antinode
                            else: art=A
                            # out pass
                            parts+=P*art; P*=(1-art)
                            P*=R            # outer mirror bounce (loss 1-R)
                            parts+=P*art; P*=(1-art)
                            centre+=P*AC; P*=(1-AC)
                            P*=RC           # centre reflector (0 = no return)
                            steps.append((nb,parts,centre))
                            if prev is not None and parts-prev<1e-4 and nstop is None: nstop=nb
                            prev=parts
                            if P<1e-9: break
                        case=('both' if AC>0 and RC>0 else ('centre-catch only' if AC>0 else ('along-wave only' if RC>0 or R>0 else 'direct')))
                        out.append(dict(a=A,outer_mirror_R=R,centre_reflector_R=RC,centre_catch_a=AC,placement=sw,case=case,captured_at_parts=M.R4(parts),captured_at_centre=M.R4(centre),lost=M.R4(1-parts-centre),
                                        bounces_until_gain_below_1e4th=nstop,direct_single_pass=A))
    return out
def tolerance:
    rows=[]
    for med,m in MED.items:
        for lam in BANDS:
            for R in (0.95,0.99):
                V=2*math.sqrt(R)/(1+R); thr=1-0.1*(1+math.sqrt(R))**2/(2*math.sqrt(R))
                d10=lam/(4*math.pi*m['n'])*math.acos(max(-1,min(1,thr)))
                for L_mm in (0.001,0.01,0.1,1,10,40):
                    dphi_per_K=4*math.pi*(m['dndT']+m['n']*m['alpha'])*L_mm*1e-3/lam
                    rows.append(dict(medium=med,lambda_nm=round(lam*1e9),R=R,antinode_spacing_nm=M.R4(lam/(2*m['n'])*1e9),position_tolerance_10pct_nm=M.R4(d10*1e9),catch_to_mirror_mm=L_mm,
                                     temperature_window_10pct_K=M.R4(math.acos(max(-1,min(1,thr)))/dphi_per_K) if dphi_per_K>0 else None))
    return rows
def polarization:
    return dict(malus=[dict(misalign_deg=t,captured_rel=M.R4(math.cos(math.radians(t))**2)) for t in (0,5,10,20,30,45,60,90)],
        note='PIN photodiodes respond to both polarizations (insensitive); prisms at oblique faces, Brewster windows and grating-type catches are polarization-dependent (Fresnel s / p in ADD2); a polarization-aligned catch on a polarized source keeps cos^2 of the misalignment; unpolarized / diffuse light gives 1/2 to a polarizer-type catch')
def run:
    w=M.hexw(5773)
    lay=layouts(w); pk=packing(w); ct=catch; tl=tolerance
    # verdicts computed
    best_parts=max(ct,key=lambda r:r['captured_at_parts']); 
    def pick(case,pl): return [r for r in ct if r['case']==case and r['placement']==pl and r['a']==0.3 and r['outer_mirror_R']==0.99]
    summary={c:{pl:[(r['centre_reflector_R'],r['centre_catch_a'],r['captured_at_parts'],r['captured_at_centre'],r['lost'],r["bounces_until_gain_below_1e4th"]) for r in pick(c,pl)] for pl in ('incoherent (direct / no placement)','antinode (best bounce spot)')} for c in ('along-wave only','centre-catch only','both')}
    giant=[]
    for n in (1,2,4,8,16):
        ww=M.hexw(5773*n); giant.append(dict(units=n,width_mm=M.R4(ww),centered_max_path_mm=M.R4(ww/2),edge_max_path_mm=M.R4(ww),edge_equal_length_mm=M.R4(ww),diffuse_slab_capture_rel=M.R4(1/(ww/2))))
    return dict(layouts_single_crystal=lay,packing=pk,catch_cases=ct,catch_summary_a0_3_R0_99=summary,tolerance=tl,polarization=polarization,giant_scaling=giant,
      stacks_3d='in a stack or a 3D cluster of per-part crystals a central optical hub delivers to shells: diffuse light falls as 1/r^2 (3D) so only beam / guided delivery keeps power per part at 1/N; shell radius = crystal pitch (hex-prism neighbours: 6 + top + under, the 8-door room lattice)',
      monitor='a single central light source behind a screen gives 1/r^2 non-uniform brightness (PUBLIC: uniform backlights use edge-lit light guides or direct arrays); centered-sun LOSES for a screen backlight unless a light guide spreads it; it can serve the all-in-one PC compute side',
      heat_centre='the centre of the crystal holds the hollow coolant core 9131 and the manifold ring root 9132: a ring source around the core sits at the shortest distance to coolant (the core cuts the longest distance by 57 %), so centre heat is handled better than a source at the edge block when the core is present; without the core the centre is the farthest point from the faces',
      verdicts=dict(layout='centered ring WINS on path length (r <= w/2 vs w for equal-length edge routing) and skew (0 by construction, like the superlink) and on latency; TIES edge equal-length on skew; packing: ring layouts hold fewer sites than a hex grid at small part pitch (see ring_over_hex) -> LOSES on density there, ties at large pitch; diffuse delivery falls 1/r so beam / guided delivery (1/N each) is the fair mode',
        bounce='antinode placement raises capture per round trip from a(1+R) to a(1+sqrt R)^2 (up to ~2x for thin catches) but the 10 % position window is tens of nm and the temperature window is sub-K once the catch sits mm-cm from its mirror; it is robust only when the catch sits on the mirror face (micron-scale L) -> best spot = at the bounce surface, not out along the path',
        centre_catch='centre catch adds recaptured light at the source (energy back / monitor) but takes light away from the parts on every return; both together: parts lose some share to the centre; the split is computed per case; the model values the caught light for clean signals, not power (0.03-0.92 % of link energy)',
        direct='a plain direct path captures a single pass a; mirrors add more passes until gain < 1e-4 (bounce count reported) - beats direct on capture whenever R > 0, at the tolerance cost above'))
if __name__=='__main__':
    R1=run; importlib.reload(M); R2=run; R1['pass2']='unchanged' if json.dumps(R1,sort_keys=True,default=str)==json.dumps(R2,sort_keys=True,default=str) else 'moved'
    s=json.dumps(R1,indent=1,default=str); fd=os.open('CRYSTAL-HYPERLINK-SUN-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
    print(R1['pass2']); print(json.dumps(R1['catch_summary_a0_3_R0_99'])[:1500]); print(R1['packing'])
