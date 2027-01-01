""": orb wrap from the video moment, corrected and confirmed (supersedes the WRAPVID / WRAPVID2 source text; their walks are kept).
SOURCE (PUBLIC record corrected): the PhysicsExpvf post TEXT is about Pascal's law (kept as a PUBLIC principle from the text and standard physics, PASCAL file);
its attached 85 s VIDEO is a capacitive-touchscreen explainer, marked 'Values illustrative'. Capacitive touch sensing is the PUBLIC input taken from the video.
Moment (frames pulled with ffmpeg, stills at 73.0 / 75.0 / 76.5 / 77.5 / 78.5 / 79.0 s): magnified cross-section of a fingertip pressing the glass; under the glass a
row of electrode nodes (the wire grid) with RGB pixels below; glowing yellow field lines arch and loop node-to-node like a row of small fountains. As the finger
presses (about 1:15-1:19), one arch breaks and a single line rises straight up through the glass into the fingertip (label 'less than 1 pF', Texas Instruments;
node value 79 -> 71), and in the fingertip it spins into a glowing yellow spiral orb (about 1:18-1:19). The phone screen pops up at about 1:19.5-1:20.
The earlier moment (0-12 s, fingertip over glass; arches under the tip bend and converge into it; phone first appears at 12.5 s) is kept too, as noted 'include that too'.
The PhilosophyOfPhy clip (golden orb, rippling radial wave grid, I ~ 1/r^2, E perp B perp r) is background only.
MAIN VIDEO VARIANT (the words + walks): a full spherical shell of electrode nodes around the orb source, neighbouring nodes joined by arched field loops all round;
any loop can break and feed the orb or pull from it. Also a capacitive-sensing shell that measures charge drawn by the orb, the crystals or the fluid.
Walked as sensing, power feed and control; drawing-based wrap (CAGE2) kept. Writes CRYSTAL-HYPERLINK-WRAPVID3-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
PUB={'touch':'PUBLIC: mutual-capacitance touch sensing - finger changes node coupling by < 1 pF (video label, Texas Instruments); phone touch scan 60-240 Hz (video: 120 scans a second); sensor pitch ~4-6 mm typical',
     'cpt':'PUBLIC: capacitive power transfer at ISM 6.78 / 13.56 MHz; upper bound per coupling P ~ pi f C V^2',
     'breakdown':'PUBLIC: oil ~10-20 MV/m, air ~3 MV/m'}
def model:
    rows=[]
    for R_mm in (1,8,64,215.5,1424):
        for pitch_mm in (0.1,1,5):
            N=int(4*math.pi*R_mm**2/pitch_mm**2)
            if N<6: continue
            for Cn_pF,V in ((0.1,10),(1.0,100),(1.0,1000)):
                P_node=math.pi*13.56e6*Cn_pF*1e-12*V*V
                for t_node_us in (1,10):
                    for ch in (1,64):
                        scan_Hz=1e6/(t_node_us*N/ch)
                        rows.append(dict(shell_R_mm=R_mm,node_pitch_mm=pitch_mm,nodes=N,node_C_pF=Cn_pF,V=V,feed_W_per_node_bound=round(P_node,4),feed_W_total_bound=round(P_node*N,2),
                                         node_time_us=t_node_us,parallel_channels=ch,full_shell_scan_Hz=round(scan_Hz,2),control_bandwidth_Hz=round(scan_Hz/10,2)))
    sense=dict(what='each node pair is a capacitor; the orb, a crystal or a fluid region near it changes the coupling; the shell reads which loop changed and by how much (as the phone reads 100 -> 79 -> 71)',
               resolution='PUBLIC controllers resolve fF-level changes; a shell of N nodes gives 3D position of the orb and of each crystal / fluid region near the shell',
               limit='scan rate = 1 / (node time x nodes / channels): a fine shell (many nodes) scans slowly unless read in parallel; drift at 100 Hz (FLOAT) needs >= ~1 kHz control')
    control=dict(loop='sense (node change) -> decide -> drive the same or neighbouring nodes (break / restore a loop) -> orb or crystal moves / is fed; bandwidth ~ scan rate / 10',
                 forces='node drive is electrostatic (<= ~1.4-3.9 kPa in oil, PASCAL); for heavy hold / move combine with magnets or Pascal pressure; the shell does the sensing and fine trim')
    feed=dict(note='a broken loop feeding the orb is a capacitive coupling; bound pi f C V^2 per node (13.56 MHz): 0.1 pF at 10 V -> 0.4 mW; 1 pF at 100 V -> 0.43 W; 1 pF at 1 kV -> 43 W per node (needs breakdown margin: 1 kV over 1 mm = 1 MV/m)',
              pull='the same loop can pull charge from the orb (reverse drive) - the video shows the finger taking < 1 pF worth of charge from one node')
    compare={'video wrap shell (main)':'3D sensing + per-node capacitive feed + fine control; weak force; transparent nodes possible (ITO, ~12 % loss where covered)',
             'video under-grid only':'2D sensing, feed from below only (WRAPVID2: wrap 1.7-12.7x the under-grid power bound)',
             'drawing wrap cage (CAGE2)':'power and heat path, Faraday containment; no sensing unless nodes added',
             'hybrid':'drawing cage outside (power, heat, containment) + video node shell inside (sensing, feed trim, control) inside the hyper unit; magnets / Pascal for heavy holding'}
    return dict(public=PUB,walk=rows,sensing=sense,control=control,feed=feed,compare=compare)
a=model; b=model
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run of every walk)')
fd=os.open(H+'CRYSTAL-HYPERLINK-WRAPVID3-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print([r for r in a['walk'] if r['shell_R_mm']==8 and r['node_pitch_mm']==1 and r['node_C_pF']==1.0 and r['V']==100]); print(out['pass2'])
