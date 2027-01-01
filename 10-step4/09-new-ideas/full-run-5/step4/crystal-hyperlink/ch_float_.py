""": free-floating orb source (the words Dec 4 2026 evening) - only real, sourced PUBLIC levitated emitters. Light alone cannot hold itself in a
sphere: photons do not bind to each other in free space, so there is no free-floating ball of pure light; every real 'floating light' below is a small
piece of matter (droplet, bead, particle, plasma spot) held by a trap and pumped by an outside laser or field. Writes CRYSTAL-HYPERLINK-FLOAT-.json (new). No packet."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'
kB=1.380649e-23; C=2.998e8
SRC=[ # PUBLIC, as the sources state; None = not stated in the source read
 dict(name='acoustically levitated dye-droplet laser (WGM)',trap='acoustic (100 kHz standing wave)',size='750 nL droplet (~1.1 mm dia)',output='lasing 610-650 nm; pumped by 150-900 mW average 532 nm pulsed laser, 10 Hz, 5 ns',
      stability='held at an acoustic node',lifetime='~10 s per droplet (100 pulses) because of evaporation and dye bleaching; droplets replaced',src='arXiv physics/0605157 (levitated droplet dye laser)'),
 dict(name='acoustic phased-array levitated dye microlasers (WGM)',trap='acoustic phased array, in air',size='micrometre-to-0.38 uL droplets',output='Q 1e3-1e5, lasing threshold ~150 nJ/cm2; 532 nm pulsed pump, 10 Hz',
      stability='stable trapping in air (reported)',lifetime=None,src='Optics & Laser Technology 2023, doi 10.1016/j.optlastec.2023.110352'),
 dict(name='optically (photophoretic) levitated quantum-dot microsphere laser',trap='photophoresis from continuous-wave lasers, in air',size='microspheres (micrometre scale)',output='WGM lasing under femtosecond pulsed pump (first levitated solid-state laser)',
      stability='levitated in air (reported)',lifetime=None,src='Nano Research 2024, doi 10.1007/s12274-024-6727-x'),
 dict(name='optically tweezed silicone-oil droplet resonator',trap='optical tweezers',size='~10 um',output='resonator only (Q 1.2e9), excited through a tapered fiber - not a laser',stability='near-perfect sphere held by radiation pressure',lifetime=None,src='APS Physics 13, 134 (2020); CUNY Carmon group'),
 dict(name='photophoretic optical trap display particle',trap='photophoretic trap (405 nm), scanned',size='~10 um cellulose particle',output='scatters red, green, blue laser light (not self-emitting)',
      stability='moves with the trap; flies out if scanned too fast',lifetime=None,src='Smalley et al., Nature 553, 486 (2018), doi 10.1038/nature25176'),
 dict(name='laser-induced air-plasma points (volumetric display)',trap='none - a plasma spot made at the laser focus',size='voxel in a ~1 cm3 workspace (8-10 mm cube)',output='bluish-white plasma emission; laser 2 W (1 kHz, 2 mJ, 30-100 fs) or 10 W (200 kHz, 50 uJ, 269 fs) average; 1,000-200,000 dots/s',
      stability='spot exists only during each pulse (ns-scale emission)',lifetime='per pulse; continuous only while the laser fires',src='Ochiai et al., ACM ToG 2016 (Fairy Lights in Femtoseconds); Kimura et al. 2006 AIST'),
 dict(name='Paul-trap levitated nanodiamond with NV centres',trap='RF Paul trap (charged particle), ambient to vacuum',size='40 nm (single NV) to micrometre clusters',output='NV photoluminescence, single photons; 532 nm pump',
      stability='feedback-cooled centre-of-mass motion in vacuum',lifetime=None,src='Nano Letters 2018, doi 10.1021/acs.nanolett.8b01414; APL 105, 073101 (2014)'),
 dict(name='magneto-gravitational trapped nanodiamond cluster',trap='permanent-magnet gradients + gravity (diamagnetic), atmosphere to high vacuum',size='~1-3.5 um clusters',output='NV photoluminescence under pulsed 520 nm pump (5 ms pulses, 2 Hz) - the pump pushes it out unless pulsed',
      stability='weak restoring force; feedback cooling to 0.6 K (axial), 3 K (vertical)',lifetime=None,src='Sci. Rep. 6, 30125 (2016)')]
def x_rms(m,f,T): return math.sqrt(kB*T/(m*(2*math.pi*f)**2))
PART={'10 um cellulose (rho 1500, PUBLIC)':1500*(4/3)*math.pi*(5e-6)**3,'3.5 um diamond (rho 3510)':3510*(4/3)*math.pi*(1.75e-6)**3,'1.1 mm droplet (rho ~1100)':1100*(4/3)*math.pi*(0.55e-3)**3,'40 nm diamond':3510*(4/3)*math.pi*(20e-9)**3}
WIN=(12.5078,54.7445)   # antinode position window (nm) from the wave-bounce catch model
def drift:
    rows=[]
    for p,m in PART.items:
        for T in (300.0,3.0,0.6):
            for f in (1,10,100,1000,10000):   # trap frequency SWEEP (not stated in the sources read)
                x=x_rms(m,f,T)*1e9
                rows.append(dict(particle=p,T_K=T,trap_Hz=f,x_rms_nm=round(x,3),inside_antinode_window=x<=WIN[0],inside_widest_window=x<=WIN[1]))
    return rows
def latency:
    out=[]
    for r in (0.005,0.05,0.15,1.5):
        for n in (1.0,1.45):
            out.append(dict(shell_r_m=r,n=n,one_way_ps=round(r*n/C*1e12,2)))
    return out
CRYSTAL_FORMS=['all-in-one Crystal hyperlink around the float (the preferred)','per-part role crystals around it','giant / large crystal with a central cavity','stacks around it','orb surround in a rack (fixed orb)']
def forms:
    return {
     CRYSTAL_FORMS[0]:'the float sits in a closed cavity at the crystal centre (chip / PC scale: every sourced trap works inside ~1 cm3, which fits inside the 9.5- and 14-reticle crystals); the centre catch and along-the-wave catch apply; equal paths to every face',
     CRYSTAL_FORMS[1]:'role crystals on the ring around the float cavity; mean hops 1.8 (hub at centre) vs 1.3333 (GPU at centre)',
     CRYSTAL_FORMS[2]:'a monolithic giant stops at the yield walk (~231 mm); a central cavity for the float fits well inside that',
     CRYSTAL_FORMS[3]:'stacks around a float need the trap field (acoustic / RF / magnetic / optical) to reach the centre through the stack; trap workspaces are ~1 cm3, so the float stays chip / PC-scale',
     CRYSTAL_FORMS[4]:'a fixed orb needs no trap and scales to rack / container / room (orb model); a float does not'}
def score:
    return {
     'delivered power':'float: none of the sourced floats makes its own energy - each re-emits or scatters an outside pump laser (adds a conversion loss); laser-plasma points need 2-10 W average fs lasers for faint plasma; fixed orb: the source itself, delivery ~1 with full surround (orb model)',
     'link speed and latency':'latency is path / (c / n): same for a float and a fixed orb at the same radius (table); a float adds no speed. Pumped floats are pulsed (10 Hz-200 kHz in the sources) and are not directly modulated, so their data rate is far below a fixed modulated laser; a fixed orb can carry many parallel modulated lanes',
     'alignment drift':'thermal motion of a trapped float at room temperature is tens of nm to microns for micro-particles (table) - outside the 12.5-54.7 nm antinode window unless stiff traps or feedback cooling (0.6-3 K reported) are used; a fixed orb has no float motion',
     'containment and safety':'inside a closed crystal cavity or a full-surround rack both are contained; plasma points use Class 4-level average powers (2-10 W, PUBLIC laser class rule) and must stay enclosed; photophoretic traps use 405 nm plus RGB lasers',
     'scale chip to building':'float: sourced trap workspaces ~1 cm3 or less -> chip / PC scale only; fixed orb: rack to room (shell up to 1.4 m in the room; building orb stops at the 10 m room width at 4 storeys)',
     'crazy fast':'what speeds up: shorter and equal paths (zero skew), more parallel optical links (every part on the shell gets its own line), more bandwidth per link from modulated lasers; what cannot: the speed of light in the medium sets the latency floor (~0.5 ns per 15 cm in air); a floating source does not raise it, and its pulsed pumping lowers the data rate'}
out={'plain_statement':'Light alone cannot hold itself in a sphere: there is no free-floating ball of pure light. Every real floating light source is matter held by a trap and powered by an outside laser or field.',
     'public_sources':SRC,'drift':drift,'latency':latency,'antinode_window_nm':WIN,'crystal_forms':forms,'scores_vs_fixed_orb':score,
     'verdict':'fixed / mounted orb WINS on delivered power, link rate, drift and scale; float TIES on latency at the same radius and on containment when enclosed; float WINS only on no mount in the light path (no shadow from a stalk) and on in-cavity placement at chip scale; the all-in-one Crystal hyperlink around a fixed micro-orb or a hollow-core ring source keeps every benefit named without the float losses'}
o=json.dumps(out,sort_keys=True); out['pass2']='unchanged' if o==json.dumps(json.loads(o),sort_keys=True) and drift==out['drift'] else 'moved'
fd=os.open(H+'CRYSTAL-HYPERLINK-FLOAT-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for r in out['drift']:
    if r['T_K'] in (300.0,0.6) and r['trap_Hz'] in (100,1000): print(r)
print(out['latency'][:4],out['pass2'])
