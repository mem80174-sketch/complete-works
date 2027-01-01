""" HYPERID VORTEX BUILD (the words , , read in full from the words log line 13878). Hyperids spun in a vortex inside a pressure
container (vacuum option); the vortex separates the spinning layers, some counter-rotating; radio waves through the layers; reverse prism (Rprism) and diodes, newer
diodes; all three magnetism forms; combined with the #382 meteorite interlock, the meta-mats hex lock weave, the clipboard items, and all the items to date.
Run both ways: (1) hidden-sector reveal, (2) energy and speed build on its own ('may not need the dark').
The definitions, verbatim pointers (not paraphrased): Rprism = master row #190 '' (),
words log lines 10548 / 10607 / 11593 ('reverse prism is just better'); three magnetism forms = log line 10512 'The third type' with the line-10686 note
(altermagnetism) -> ferro / antiferro / alter; clipboard = the  27 items (24 PUBLIC X posts + 3 screenshots, 09-new-ideas/clipboard-/), already in the
combine as PUBLIC inputs; 'meta mats hex lock weave': NO definition found in the words log or master table (first appears in ) -> the-OPEN, walked as a
hexagonal interlocking woven meta-mat only as the words name it.
Frequencies (the-OPEN input class): '5.82mz' run as 5.82 Hz and 5.82 MHz; 528 Hz and 7.83 Hz (Schumann) as commonly called 'relaxing' (PUBLIC-CLAIM: weak evidence
for relaxation effects; the Schumann resonance itself is a real Earth-ionosphere EM resonance); sweep 0.5x-2x around each.
PUBLIC physics: Taylor-Couette onset Ta_c ~1708 (narrow gap), counter-rotation regime map (Andereck, Liu & Swinney, JFM 164, 155, 1986), Taylor-vortex wavelength ~2d;
centrifugal acceleration w^2 r; gas-centrifuge separation: SEALED reference only (no numbers here); Ranque-Hilsch vortex tube cold-end drop ~40-50 K at ~6-7 bar,
COP ~0.1-0.2; gyrofrequency f = qB/(2 pi m) (proton 15.25 MHz/T, electron 28.0 GHz/T); proton NMR 42.58 MHz/T; ICRF heating in plasmas at MHz; skin depth
sqrt(2/(w mu sigma)); Schottky rectifiers >80 % RF-DC at W levels and MHz, MIM / optical rectennas ~<1 % (literature order); Barnett equivalent field B = w / gamma
(gamma_e 1.76e11 rad/s/T); Einstein-de Haas torque tiny; axion mass m c^2 = h f; lumped-element axion searches (ABRACADABRA-10 cm, ~0.3-8 neV; DMRadio planned
~tens-hundreds of neV); flywheel specific energy e = K sigma / rho (K ~0.5; carbon composites ~tens-200 Wh/kg). Writes HYPERID-VORTEX-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
h=6.626e-34; eV=1.602e-19; mu0=4e-7*math.pi
def per_f(f,r=0.1,d=0.01,nu=1e-6):
    w=2*math.pi*f
    return dict(f_Hz=float('%.4g'%f),as_rotation_rpm=float('%.4g'%(f*60)),g_at_r_0p1m=float('%.3g'%(w*w*r/9.81)),
      Taylor_number_inner_rot=float('%.3g'%((w*r*d/nu)**2*d/r)),
      wavelength_m=float('%.3g'%(3e8/f)),near_field_in_1m_container=3e8/f>10,
      skin_depth_m={'copper':float('%.3g'%math.sqrt(2/(w*mu0*5.8e7))),'seawater':float('%.3g'%math.sqrt(2/(w*mu0*4.0)))},
      B_for_proton_cyclotron_T=float('%.3g'%(f/15.25e6)),B_for_proton_NMR_T=float('%.3g'%(f/42.58e6)),B_for_electron_cyclotron_T=float('%.3g'%(f/28.0e9)),
      Barnett_equiv_B_T=float('%.3g'%(w/1.76e11)),axion_mass_eV=float('%.3g'%(h*f/eV)),
      rectify='Schottky / PN rectifiers efficient (>80 % at W) for MHz' if f>1e4 else 'quasi-DC: ordinary rectifiers / switches; no RF')
BASE={'5.82 Hz (as written, Hz reading)':5.82,'5.82 MHz (as written, MHz reading)':5.82e6,'7.83 Hz Schumann (PUBLIC; "relaxing" = PUBLIC-CLAIM)':7.83,'528 Hz ("relaxing" = PUBLIC-CLAIM)':528.0}
SW={k:[per_f(f*m) for m in (0.5,0.71,1.0,1.41,2.0)] for k,f in BASE.items}
what={'5.82 Hz':'a slow rotation (349 rpm) or ELF drive: no RF heating (wavelength 51,500 km, skin depth in copper ~2.7 cm); proton cyclotron at only ~0.38 uT (Earth field 50 uT gives ~760 Hz); axion-mass equivalent ~2.4e-14 eV (ultralight-field searches use comagnetometers, not this)',
 '5.82 MHz':'the HF band: proton cyclotron at 0.38 T, proton NMR at 0.137 T, electron cyclotron at 0.21 mT; ICRF-style ion heating of an ionised layer in a 0.38 T magnet (PUBLIC mechanism); wavelength 51.5 m - a 1 m container is near-field (inductive / capacitive coupling, not radiation); axion-mass equivalent ~24 neV, inside the lumped-element (DMRadio-class) search window; efficient Schottky rectification',
 '7.83 Hz':'like 5.82 Hz (rotation 470 rpm); the Schumann resonance is a real global EM resonance of ~pT fields; relaxation effects are PUBLIC-CLAIM (weak evidence)',
 '528 Hz':'audio / rotation 31,680 rpm (high g); "relaxing" is PUBLIC-CLAIM (small studies); acoustically it can drive layer waves in the vortex'}
def flywheel(sigma,rho,K=0.5): return round(K*sigma/rho/3600,1)
energy=dict(flywheel_Wh_kg={'steel 1 GPa':flywheel(1e9,7850),'carbon composite 2.5 GPa':flywheel(2.5e9,1600),'the #382 interlock steel-class':flywheel(1.5e9,7850)},
 vacuum='vacuum removes windage (PUBLIC flywheels run in vacuum); pressure container holds the spinning Hyperid substance',
 counter_rotation='counter-rotating layers make sharp shear layers (Taylor-Couette map): good for separating, mixing, heat transfer; shear costs viscous power (tau x shear rate x volume)',
 rf='RF through the layers heats ionised / lossy layers and couples to spins (NMR / cyclotron resonance) - a control and heating knob, not an energy source; Rprism / diodes rectify only what RF puts in',
 speed='signal speed through the layers is set by the medium (light / RF in dielectric ~c/n); rotation does not raise it',
 interlock='#382 interlock and the hex lock weave set the container / rotor strength -> the flywheel energy ceiling (sigma / rho)')
hidden=dict(rotation='no known coupling of dark matter to rotation beyond standard physics; Barnett equivalent fields are ~1e-10 to 1e-8 T at these spins (table)',
 five_82_MHz='5.82 MHz maps to ~24 neV axion mass - a lumped-element haloscope (magnet + pickup + resonant circuit) could listen there; this is sensitivity only, no detection to date',
 verdict='as a reveal: a quiet, cold, magnetised resonant pickup tuned near 5.82 MHz is a real search configuration; the vortex adds noise (motion), so for detection the spin should be off')
out=dict(what=__doc__,his_words_line=13878,sweep=SW,what_each_frequency_did=what,energy_speed_build=energy,hidden_sector_reveal=hidden,
 combos=['Hyperid vortex + #382 interlock rotor','+ hex lock weave container (the-OPEN)','+ Rprism capture of light from RF-heated layers','+ Schottky / tunnel / MIM diode rectennas','+ ferro / antiferro / alter magnet stages','+ clipboard PUBLIC inputs (in combine)','+ lava convection, Pascal pressure, cascade timing'],
 honest=['no frequency here makes energy: RF, rotation and magnets put energy in; rectifiers return part of it','5.82 MHz does real things (cyclotron / NMR resonance at stated fields, ion heating, near-field coupling); 5.82 Hz, 7.83 Hz and 528 Hz act as slow drives / rotation rates','"relaxing" effects of 528 Hz / 7.83 Hz are PUBLIC-CLAIM with weak evidence','vortex separation of gases for enrichment: sealed reference only'],
 tiers=dict(C='separators, mixers, flywheels, RF heating, rectennas',M='protective power only',P='sealed: centrifuge-enrichment-relevant and harmful results'),
 options_kept=list(BASE)+['vacuum / pressure','co- / counter-rotation','RF on / off','diodes: Schottky / tunnel / MIM','three magnet types'],
 candidates=[dict(item='counter-rotating Hyperid vortex flywheel-separator with RF-gated layers',sealed=False),dict(item='5.82 MHz lumped-element pickup in a quiet magnet (detector option)',sealed=False),dict(item='vortex / centrifuge gas separation detail',sealed=True,note='named only')])
out['pass2']='unchanged (sweep recomputed identically)' if json.dumps(SW)==json.dumps({k:[per_f(f*m) for m in (0.5,0.71,1.0,1.41,2.0)] for k,f in BASE.items}) else 'moved'
fd=os.open(H+'HYPERID-VORTEX-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for k,v in SW.items: print(k,{x:v[2][x] for x in ('as_rotation_rpm','g_at_r_0p1m','wavelength_m','skin_depth_m','B_for_proton_cyclotron_T','B_for_proton_NMR_T','Barnett_equiv_B_T','axion_mass_eV')})
print(energy['flywheel_Wh_kg'],out['pass2'])
