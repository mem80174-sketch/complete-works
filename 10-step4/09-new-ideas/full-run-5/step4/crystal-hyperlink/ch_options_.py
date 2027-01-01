""": every option, variant and build chain from the crystal hyperlink / orb / substance branches kept as a separate option (the words: ; nothing pruned - options 'pruned' in a screen are kept here, marked as screened lower, with the reason file). Tagged with the C-M-P tiers
(Commercial / Military / Private, worst to best, standing rule) and 'best'. Military lane is generic and dual-use, flagged for counsel (export / ITAR) per the
standing rule; dangerous or military-advanced detail is not written here (sealed only). Sealed / secret-linked options are listed by name only in the sealed dir.
Not a packet; not claims; no filing. Writes OPTIONS-CHAINS-.json (new)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
O=[('crystal all-in-one unit','CRYSTAL-HYPERLINK / ADD / ADD2'),('joins: fixed / tiny / sway','CROSS4'),('magnet edges (all three) and magnet combos','CROSS4; HYPER'),('replaceable coupler / HoldGate','CROSS4'),
 ('gel fill tiny / sway; index-matched gel gap for light links','CROSS4'),('materials: glass, sapphire, diamond, cBN, gel (SiC, Si, SiN screened lower for the orb)','ORB'),('giant crystal: monolith / from modules','SCALES2'),
 ('per-part crystals / role crystals','DISAGG; CROSS4'),('crystal monitor / room-wall monitor','ADD; SCALES2'),('centred sun layout; wave-bounce catch; centre catch; antinode catch','SUN'),
 ('orb source: tiny to proper size; sphere / cube / hex / capsule / hex-capsule','ORB'),('orb full surround (4pi) / hemisphere (screened lower)','ORB'),('orb in 19" / OCP / the rack, container, wrap','ORB; ORB-FIT'),
 ('inverted architecture: crystal housing, substance rack inside (water flow, oil, non-stick fluid, paste, powder, helium; gelled water, dielectric, silicone gel, air, light rack screened lower)','INVERTED2'),
 ('floating orb (PUBLIC levitated emitters)','FLOAT'),('single hyper unit: orb + substance rack + crystals in Rubik / hex / capsule shell, stacked on cooling','HYPER; HYPER2'),
 ('heat through the shell into stacked cooling (primary); sealed / leaky as references','HYPER2; ACTIVE2'),('metamaterial / stretch / breathe / pumped substance; trapped-charge buffers; Peltier','ACTIVE2'),
 ('superlink H-tree inside / between units / through shell, rack, room, building walls; light, mm-wave, sub-THz, UWB, fibre and conductive feedthroughs','SUPERLINK2'),
 ('Pascal hydraulic hold / even load / pump; piston / bellows move','PASCAL'),('orb wrap: drawing cage (power, heat, Faraday)','CAGE2'),('orb wrap: video electrode-node shell (sensing, capacitive feed, control)','WRAPVID3'),
 ('cage + node-shell hybrid inside the hyper unit','WRAPVID3'),('smart-substance all-in-one (full substance)','SMARTSUB'),('crystal-in-substance hybrid with ER/MR lock, liquid-metal buses, iontronic sensing','SMARTSUB'),
 ('substance domains (~10 m) superlinked to campus scale; tiny droplet / colloid end','SMARTSUB'),('viscosity / density mix: water, HFE, galinstan, MR / ER fraction, gel joints, gases, light media','VISC'),
 ('superfluid He-II unit, sited: cold-water, high-altitude / polar, coldest Earth sites, orbital shade, lunar craters','SITE2'),('all sizes: chip, PC, rack, container, wrap, room, building, campus','SCALES2; SMARTSUB')]
def tiers(name):
    t=dict(C='commercial build with PUBLIC parts and standard environments',M='harsher-environment / higher-duty lane, generic, dual-use flagged for counsel (export / ITAR)',P='private: tightest-held, best-performing lane',best='the pick when choice open; ties stay ties')
    if 'superfluid' in name or 'orbital' in name: t['C']='niche (sensors / quantum) only; cryo penalty'
    return t
out=dict(what=__doc__,options=[dict(option=n,model_files=f,tiers=tiers(n),kept=True,chain='combinable with every other row (crosses in CROSS4 / CROSS5 and the fin combine)') for n,f in O],
         sealed_note='options tied to the trade secrets (e.g. the reserved liquid-metal paste), held items, INV294 or Military-advanced detail are named only in sealed--fin6/ (mode 600)')
fd=os.open(H+'OPTIONS-CHAINS-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=1).encode); os.close(fd); print(len(O))
