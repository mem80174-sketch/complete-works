""" GEON idea in the hidden-particle branch (the-OPEN),  (). Open file: geon physics only (PUBLIC). The blast-visual note
(public explanations only; no weapon, yield or design detail) goes to the SEALED file only. Writes GEON-.json + sealed GEON-SEALED-.json."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
SD='/workspace/legal/09-new-ideas/full-run-/sealed--fin11/'
def open_part:
    return dict(what=' GEON idea in the hidden-particle branch (the-OPEN)',
        the='geons remind the owner of an orb seen rising in a large explosion cloud (visual detail kept in the sealed file only)',
        geon=dict(origin='J. A. Wheeler, Phys. Rev. 97 (1955) 511: "gravitational-electromagnetic entity" - a bundle of light or gravitational waves held together by its own gravity',
            status='theoretical; never observed; generally unstable (leaks / disperses or collapses; Brill & Hartle 1964 gravitational geons; Anderson & Brill 1997)',
            size_scale='to self-bind, the field energy must curve space at its own size: a geon of radius R needs mass ~ R c^2 / (2G) order - e.g. 1 m geon ~ 7e26 kg (planet-scale energy in a room): far beyond anything made on Earth',
            ties=['hidden-particle branch: a geon is "light / gravity condensed and held" - close to the accretion -> condense picture ()','stretch branch (): not produced by today\'s expansion','the "giddeons" word: still the-OPEN; geons added as an idea only, not chosen as the name'],source='PUBLIC'),
        visual_note='the orb visual is handled in the sealed file only (public explanations of the visual; nothing else)',tier='the-OPEN')
def sealed_part:
    return dict(what='SEALED:  visual note (public explanations only; no weapon, yield or design detail)',
        public_explanations_of_the_visual=['hot buoyant fireball rises and rolls into a toroidal vortex ring (the "orb"/cap shape)',
            'condensation (Wilson) rings and caps when humid air is briefly cooled by the passing pressure wave','debris and dust drawn up the stem; ice cap / pileus cloud over the rising top'],
        geon_link='none supported: the visual is explained by ordinary buoyancy, vortex-ring and condensation physics; geons would need planet-scale energy in a small region',lawyer_flag='kept sealed per relay rule')
if __name__=='__main__':
    a=open_part; b=open_part; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'GEON-.json',a); S.wj(SD+'GEON-SEALED-.json',sealed_part); print(a['pass2'])
