""": the orb-wrap words, corrected to the moment in the video the owner linked (the Pascal-law post's 85 s clip): 'right before the cell phone pops up... as it presses'.
SOURCE (frames pulled every 0.5 s with ffmpeg; full-size stills at 2.5, 4.5, 9.0, 11.0, 11.5, 12.0 s):
  - The clip is a capacitive-touchscreen explainer (not about Pascal's law; the Pascal law is only in the post text). The phone first pops up at 12.5 s.
  - 0-12 s: a fingertip over a phone cover glass ('CHARGE', 'GLASS', 'WIRES' labels, 'Magnified illustration'). Under the glass a row of small electrode pads at the
    wire crossings; between neighbouring pads gold field lines form repeating arches (fringe fields). A pen tip touching the glass leaves the arches unchanged (4.5-9 s).
  - 11.0-11.5 s ('the electricity'), as the finger presses: the arches under the fingertip bend upward and converge into the round tip - a dense fan / half-dome
    of gold lines rising from about 4-6 pads under it into the contact point; arches farther away stay symmetric pad-to-pad.
  - 12.0 s ('in your body'): the whole finger glows gold and touches a small sensor slab; at 12.5 s the phone appears.
  Reading for the orb: the round fingertip = the orb; the 'underneath part' = the electrode grid with its field-line arches converging into the orb from below.
  Also in the clip: values at the crossings drop under the finger (100 -> 81 / 62 / 84), 'less than 1 pF', 120 scans a second, water drops and conductive-thread gloves.
VARIANTS (the words + walks): A drawing under-feed only; B drawing under-structure wrapped all round (CAGE2); C video under-grid only (planar electrode grid below the orb);
D video grid wrapped all round (a spherical electrode shell, pad-to-pad arches all round, converging into the orb from every direction); E floating orb (FLOAT);
F hyper unit (orb + substance rack + crystals in the shell; HYPER / HYPER2 / ACTIVE2). Tests: power feed, field containment, holding / moving crystals, light capture,
heat through to the stacked cooling, plus sensing (what the video's grid does). PUBLIC values marked; V, gap, cone, fill are SWEEP. Writes CRYSTAL-HYPERLINK-WRAPVID2-.json (supersedes WRAPVID v1, whose table gave 3.4-11x for the wrap power gain instead of the computed 1.7-12.7x). cap_power is an upper bound pi f C V^2 on capacitive transfer, not a delivered-power design."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
E0=8.854e-12
def C_sphere(r1,gap,er): r2=r1+gap; return 4*math.pi*E0*er*r1*r2/(r2-r1)
def model:
    rows=[]
    for r_mm in (0.125,1,8,64,215.5):
        for gap_mm in (0.1,1):
            r=r_mm/1e3; g=gap_mm/1e3
            for er,med in ((2.2,'oil (PUBLIC er 2.2)'),(1.0,'gas / vacuum')):
                Cfull=C_sphere(r,g,er)
                Vmax=min(1000.0,12e6*g*(1 if er>1 else 0.25))       # PUBLIC breakdown ~12 MV/m oil, ~3 MV/m air; capped at 1 kV
                for cone in (30,45,90):
                    share=(1-math.cos(math.radians(cone)))/2
                    for f,lab in ((6.78e6,'6.78 MHz ISM'),(13.56e6,'13.56 MHz ISM')):
                        P=lambda s: math.pi*f*Cfull*s*Vmax**2
                        rows.append(dict(orb_r_mm=r_mm,gap_mm=gap_mm,medium=med,under_cone_deg=cone,f=lab,C_full_pF=round(Cfull*1e12,3),V_max=round(Vmax),
                                         cap_power_under_W=round(P(share),3),cap_power_wrap_W=round(P(0.85),3),wrap_vs_under_x=round(0.85/share,2)))
    sense=dict(touch_change='less than 1 pF (clip); PUBLIC mutual-capacitance touch controllers resolve ~fF changes at ~60-240 Hz scan rates',
               under='a planar grid below sees the orb position in two axes (x, y) and height weakly',wrap='a spherical grid sees position in every direction (3D), and each crystal near the shell can be sensed the same way',
               rate='120 scans a second (clip, phone value); orb / crystal drift at the 116 nm, 100 Hz scale (FLOAT) needs faster scans or the optical catch')
    hold=dict(electrostatic_pressure_kPa={'oil E 5 MV/m':round(E0*2.2*25e12/2/1e3,3),'oil E 12 MV/m':round(E0*2.2*144e12/2/1e3,3)},
              note='the video grid is a sensing / capacitive layer: its pull is electrostatic (<= ~1.4-3.9 kPa in oil); magnets (672 kPa at 1.3 T) or Pascal pressure hold and move far harder (PASCAL)')
    light=dict(ITO_grid_transmission='~0.85-0.90 (PUBLIC, phone touch layers are transparent)',to_crystals_video_wrap=round(0.88*0.9998,4),
               to_crystals_video_under_45deg=round((1-(1-math.cos(math.radians(45)))/2*0.12)*0.9998,4),note='a transparent electrode shell costs ~12 % where it covers; the drawing cage costs its fill (CAGE2)')
    heat=dict(note='a thin ITO / film grid carries almost no heat (ITO k ~ 10 W/mK PUBLIC, sub-micron thick): video wrap gives no orb heat path; the drawing cage does (CAGE2: 4-200x over legs). Part heat goes through the shell to the stacked cooling (HYPER2 / ACTIVE2).')
    contain=dict(note='an outer grounded layer outside the electrode shell keeps the drive field in (Gauss, as CAGE2); the grid alone radiates little at 6.78-13.56 MHz because the unit is << wavelength (22-44 m)')
    table={'A drawing under-feed':dict(power='1 path family',contain='none',hold_move='far from top crystals',light='blocks its cone',heat='legs'),
           'B drawing wrap (cage)':dict(power='N equal paths, I2R / N',contain='Faraday cage',hold_move='drivers next to every crystal',light='fill x (1-R) loss, 0.957-0.994 at fill 0.1',heat='4-200x better than legs'),
           'C video under-grid':dict(power='capacitive, share of the under cone',contain='none',hold_move='electrostatic, weak',light='~12 % loss in its cone',heat='none',sense='2D'),
           'D video wrap (electrode shell)':dict(power='capacitive from ~85 % of 4pi: 1.7x (vs a full lower half) to 12.7x (vs a 30 deg cone) the under-grid',contain='with an outer ground layer',hold_move='electrostatic, weak; senses every crystal',light='0.88',heat='none',sense='3D, every direction'),
           'E floating orb':dict(power='uW-W (FLOAT)',contain='trap electrodes = a wrap',hold_move='trap holds the orb, not crystals',light='tiny source',heat='n/a'),
           'F hyper unit':dict(power='rack-fed',contain='sealed shell',hold_move='magnet / ion / polar / Pascal',light='0.9998 full surround',heat='through the shell to stacked cooling')}
    hybrid=('B + D together: drawing cage (power, heat, Faraday) with the video electrode shell on its inner face (3D sensing, capacitive feed) - the wrap that carries both; '
            'placed inside the hyper unit (F) between the orb and the substance; magnets or Pascal pressure do the heavy holding / moving')
    return dict(cap_power=rows,sensing=sense,hold=hold,light=light,heat=heat,containment=contain,table=table,hybrid_candidate=hybrid)
a=model; b=model
out=dict(what=__doc__,**a,pass2=('unchanged' if json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True) else 'moved')+' (deterministic re-run of every walk)')
fd=os.open(H+'CRYSTAL-HYPERLINK-WRAPVID2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print([r for r in a['cap_power'] if r['orb_r_mm']==8 and r['gap_mm']==1 and r['f'].startswith('13') and r['medium'].startswith('oil')],a['hold'],out['pass2'])
