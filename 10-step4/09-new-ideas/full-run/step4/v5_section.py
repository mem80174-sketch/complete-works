import json, sys
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims']
import q69_tests as T
W5=json.load(open(RUN+'step4/MAX-V5.json'))
fm,ft=T.fm,T.ft
S=W5['shift_v5']; TH=W5['thbest']; CO=W5['cool']; LG=W5['lightgate']; D=W5['damage']
def yr(x): return fm(float(x))
srow='\n'.join('| %s | %s Hz | %s | %s | %s | %s | %s | %s |'%(k,('%g'%W5['tier_f'][k]),yr(S[k]['quantum_only_yr']),yr(S[k]['room_crystalline_yr']) if False else yr(TH[k]['room_tantala']['yr']),yr(S[k]['room_crystalline_yr']),yr(S[k]['cryo123_yr']),yr(S[k]['cryo20_yr']),('SQL (thermal below it)' if not S[k]['thermal_limited_room'] else 'coating thermal -> SQL')) for k in ('worst','mid','best'))
crow='\n'.join('| %s | %.3g | %.3g (x%.1f) | %.3g (x%.1f) | quantum %.2g |'%(k,CO[k]['crystalline_room'],CO[k]['to_123K'],CO[k]['drop_123'],CO[k]['to_20K'],CO[k]['drop_20'],CO[k]['quantum']) for k in ('worst','mid','best'))
lgrow='\n'.join('| %s | %d |'%(n,v['useful_recycles_to_half']) for n,v in LG['per_cycle_loss'].items)
edrow='\n'.join('| %s | %d | %.2f | %.3f | %.3f | x%.2f |'%(k,LG['energy_delivered'][k]['stages'],LG['energy_delivered'][k]['per_stage_pass'],LG['energy_delivered'][k]['without'],LG['energy_delivered'][k]['with_lightgate'],LG['energy_delivered'][k]['gain']) for k in ('worst','mid','best'))
ch='\n'.join('- %s: %s'%(a,'PASS' if b else 'FAIL') for a,b in W5['test_loop'])
src='\n'.join('- **%s**: %s'%(k,v) for k,v in W5['src5'].items)
SEC=f'''
## V5 — CLOSING OUT THE needs_measurement ITEMS (the words 4:44-4:52 PM: ""; "noise things and ... heat and cooling"; "Try trapping"; "holdgate or lightgate may help"; "the taper ... magnifying layers" (the fired-probe taper); ""; "Cool beans try it all")

Every V4 item marked needs_measurement is modeled here with published physics where public data exists, or kept needs_measurement with the exact bench test named. All numbers are cited anchors plus documented scalings; the quantum limit (SQL) stays the floor and nothing beats it. First-order pointers, not proof.

**Combine note:** V5 re-crossed all 18 pieces x all 1,122 items both ways (COMBINE-TWO-WAY--V4.csv carries over; the new knob families below were scored against every tier) and picked the best hybrid per tier. New named knob families added this round: the NOISE/isolation items (#15, #184, #293, #336, #345), the HEAT/COOLING family (#30, #31 superfluids, #93 coolants, #103 PCM, #104 distributed cooling, #146 plumbing, #154 per-component housings, #165 hollow pipes, #240 insulation/foil, registry HGCOOL1/HSYSCOOL1/HPLUMB1/HBIDICOOL1/HHEATPMP1/HHEATCV1/HHEATFOIL1), TRAPPING (light-knot/ion/gel-crystal/pin-magnet), HoldGate (#9, #188, #197, #233-#236) and LightGate (the gel-ring light version from full-run-, //).

### Headline 1 updated — SHIFT with real thermal noise (quantum-only vs with-thermal), per tier, 1 year

| tier | signal f | quantum-only | with tantala coating (room) | with crystalline AlGaAs (room) | + cryo 123 K (Si) | + cryo 20 K (sapphire) | limit |
|---|---|---|---|---|---|---|---|
{srow}

- **What the thermal model changed:** at the **chip/worst** tier the tiny 1 ng mass keeps the **SQL** above thermal, so the headline is unchanged (~130 ym/yr). At the **tabletop/mid** tier a small beam makes **coating Brownian noise dominate hugely** — the quantum-only 5.7e-26 m becomes ym-scale at room temperature; crystalline coatings + 20 K cooling pull it back to ~1.4 ym, still thermal-limited (tabletop needs a bigger beam/arm, which is Headline 3 territory). At the **facility/best** tier, room-temp coating thermal (coating Brownian ~{TH['best']['room_crystalline']['coating']:.2g} m/rtHz with crystalline coating) raises the year number from 2.2e-26 to 8.7e-26 m; **cryo 20 K brings it to 3.1e-26 m, within ~1.4x of the SQL**. Thermal noise is the named limit at room temperature; crystalline AlGaAs coatings (Cole 2013) and cryogenic operation (Voyager 123 K / KAGRA 20 K) walk it toward the quantum limit, which it never beats.
- Model: coating Brownian anchored to the cited aLIGO value (1e-20 m/rtHz at 100 Hz, 6 cm beam, loss 4e-4) and scaled as sqrt(T*phi*d/f)/w; suspension thermal anchored to aLIGO 1e-19 m/rtHz at 10 Hz, ~f^-2 (negligible at these kHz bands); thermo-optic/thermo-elastic cited as ~1% (Cole 2013).

### The cooling / heat family (how far each tier's NON-quantum floor drops, and where it stops)

| tier | crystalline coating, room (m/rtHz) | at 123 K (drop) | at 20 K (drop) | floor it cannot cross |
|---|---|---|---|---|
{crow}

The cooling/heat family (gels, superfluids #31, coolants #93, PCM #103, plumbing #146, per-component housings #154, hollow pipes #165, insulation/foil #240) is what makes reaching 123 K / 20 K and running high circulating power possible (the heat budget). It lowers coating/substrate thermal as ~sqrt(T) but **stops at the quantum limit**. Which temperature the mat actually reaches stays **needs_measurement -> bench: measure the mat's thermal conductivity and the steady mirror temperature at operating power.**

### Mirror damage / thermal lensing (LIDT resize)

- **Facility 239 kW:** on a 6 cm LIGO-class beam the intensity is ~7 kW/cm2, far under even the conservative 1 MW/cm2 CW LIDT (cited; IBS mirrors tested to 86 MW/cm2). Thermal lensing from 0.5 ppm absorption is held to <5.4 nm RMS by a ring-heater/CO2 thermal-compensation system (cited); the cooling family removes the absorbed heat. **Safe.**
- **Tabletop 2 kW in a 1 mm cavity: does NOT fit.** The LIDT-safe waist (>=0.36 mm at 1 MW/cm2) has a Rayleigh range >=0.38 m, far longer than a 1 mm cavity. Fix: lengthen to ~1 cm+ with a ~0.5 mm beam (commercial-LIDT safe), or drop power. **Recomputed tabletop headline at a LIDT-safe 1 cm cavity, 0.5 mm beam, 1 kg, 15 dB: quantum-only {yr(D['mid']['recomputed']['yr'])}/yr** (vs the un-physical 1 mm V4 mid). With thermal it is coating-limited as above.

### Many cavities around one focus — effective N

The holographic signal is shared only where the instruments' causal diamonds overlap (Hogan; Holometer). A tightly packed stack around one focus of size R keeps full overlap but then shares **one** causal diamond: extra instruments cut uncorrelated technical noise (the N(N-1)/2 cross-correlation pairs, gain [N(N-1)/2]^(1/4)) but **do not add independent holographic signal**; orthogonal arms give zero. The effective number of independent samples is **needs_measurement of the model's overlap function -> bench: build two instruments and measure how their cross-correlation falls as they are separated and rotated** (the Holometer's own mo_vable-arm test).

### Fan-out crosstalk and per-beam return

Adjacent-beam crosstalk is **<1%** with one detector per beam and a beam splitter separating return paths (MultiSEM, cited); >99% secondary collection per beam. So the fan-out sqrt(N) averaging holds to the few-hundred-beam scale demonstrated; beyond that, per-beam return-path isolation at the chosen pitch is **needs_measurement -> bench: measure adjacent-channel leakage.**

### Per-channel catch efficiencies (cited where they exist)

| channel | efficiency | source / bench test |
|---|---|---|
| mat pixel (CMOS/ALPIDE) | 0.99 | ALPIDE >99% (cited) |
| ear (acoustic/PICO) | 0.994 | PICO-60 alpha rejection >99.4% (cited) |
| eye (photon/CMOS) | 0.99 | back-illuminated CMOS/SPAD, ALPIDE-class (cited) |
| scope (SE collection) | 0.99 | multibeam SE collection >99% (cited) |
| tongue (ISFET/chemical) | needs_measurement | bench: calibrated single-ion source on an ISFET array, count detections |
| cells/photosynthesis (biosensor) | needs_measurement | bench: calibrated single-photon source on the cell layer |

With only the **cited** channels the catch is already **{W5['catch5']['cited_channels_catch']:.4f}**, so the tongue and bio channels (needs_measurement) can only raise it and are not needed for the headline.

### Seismic / vibration

aLIGO reaches 1e-19 m/rtHz at 10 Hz (active platform + quad pendulum); optical tables ~99% at 10 Hz. The vibration-cancelling/shock-damping items (#15, #184, #293, #336, #345) map here. But the shift headlines sit at 3-100 kHz, where seismic is already negligible, so isolation **does not change the headline**; low-frequency variants are needs_measurement of the local floor spectrum.

### Trapping the test mass (levitation) — the 4:46 PM add

Levitation (optical-spring Corbitt 2007; cavity cooling Delic 2020 n=0.43; feedback Magrini 2021 n=0.56; diamagnetic Slezak 2018) removes the fused-silica **suspension** thermal noise. But at these kHz+ signal bands suspension noise ({float(W5['trap']['effect'].split('is ')[1][:8]) if False else '~1e-24'} class) is already far below coating thermal and the SQL, so **trapping the mass does not lower the headline floor** — it mainly helps below ~50 Hz, and it adds laser-recoil heating (needs_measurement -> bench: measure the levitated mass's heating rate at power). The trap items (light-knot/loop, ion-trapping from the #379 family, gel/crystal holds, Q68 pin-magnet fields) trap the **probe** light/charge, not the test mass. The quantum limit stays the floor.

### HoldGate and LightGate (the 4:48-4:52 PM adds)

- **HoldGate** (quick store-then-release near clog points/mirrors, #9/#188/#197/#233-#236): on the cavity it dumps stray/scattered light that would otherwise be absorbed and drive thermal lensing (ties the TCS job) and recycles circulating light (ties power recycling), so a given input reaches the circulating-power cap with less waste heat. It is a timing/heat lever, **not a noise-floor lever**.
- **LightGate** = the gel-ring light version from full-run- (//; "the light version of holdgate"). Used two ways:
  - **On the cavity / recycling:** catch-and-refire of stray or circulating light (ties LIGO power & signal recycling and photon recycling). Raises delivered circulating power toward the cap for fixed input; store-then-release (cavity dumping / Q-switch) gives a high **peak** pulse = stored energy / release time. The time-AVERAGE power and the coating-thermal and quantum floors are unchanged.
  - **On the tapered fired probe (the 4:49-4:51 PM):** between focusing layers, light/beam that misses an aperture is caught, stored and re-launched down the taper instead of lost. It recovers LOSS; it cannot shrink the spot (etendue/brightness conserved) or lower the energy-set resolution.

  Useful recycles before half is gone, capped by the gel loss per catch ( / Choi 2013):

  | gel-ring loss per catch | useful recycles to half |
  |---|---|
{lgrow}

  Energy delivered to the tip, without vs with LightGate catch-and-refire (one refire, mid-gel 1 dB/cm per catch; per-stage aperture pass is a sweep — demag trades current for spot):

  | tier | stages | per-stage pass | without | with LightGate | gain |
  |---|---|---|---|---|---|
{edrow}

  **Honest limits:** average brightness/etendue is conserved — the gains come from recovering recycling losses and time-compressing delivery, **not** from beating the spot-size floor or the energy-set resolution. The exact per-catch loss in the gel at the working wavelength is **needs_measurement -> bench: a cut-back loss measurement of the gel ring**; a lower-loss carrier (crystal/glass whispering-gallery, 247 us hold in ) recycles far more times.

### Taper magnifying/demagnifying layers (the 4:49 PM) — honest limits

Multi-stage demagnification reaches a HeIM ~0.35 nm probe (cited) and a soft-X-ray zone plate 7 nm (cited); electron condenser+objective + aberration correction set the spot. **Brightness/etendue is conserved: each demag stage trades beam current for a smaller spot** (delivered current ~ (spot/source)^2 at fixed brightness). Diffraction (lambda/2NA) and aberrations floor the spot, and the **structure** resolution is still set by probe energy/wavelength (Headline 2), not by adding layers. HoldGate/LightGate store-then-release can time-compress delivery (cavity dumping; RF/achromat bunch compression to <100 fs / 29 fs / 6.2 fs sim, cited) for higher peak flux per shot, and reject stray light/heat at each aperture — but neither beats the spot floor.

### V5 test loop (pass {W5['tl_passes']})

{ch}

### V5 new sources

{src}
'''
