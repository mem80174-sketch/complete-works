# RUNS-DEC11-GEL (packet JX-PPA-048): physics check for the Dec 11, 2026 additions

Script: ../packet-B2-runs/dec11-gel/calc_gel.py. Full output: src/PHYSICS-CHECK-DEC11.json. Labels: PUBLISHED, DERIVED, MODELED, ASSUMED. Nothing here was built or measured.

## Carrier mass (module density 2329 kg/m3, silicon value PUBLISHED used as ASSUMED proxy; heavy gel 1000 kg/m3 ASSUMED)
- phi 0.30 (ASSUMED): carrier mass fraction 0.500465 (heavy gel), 0.091063 (10x lighter), 0.047703 (20x), 0.019644 (50x). 5 to 15 percent needs 52.5338 to 176.1429 kg/m3 (19.0354x to 5.6772x lighter).
- phi 0.64 (random close packing, PUBLISHED about): 0.194536 (heavy gel), 0.023582 (10x), 0.004807 (50x).
- Thin skin (no gel between): R 100 um, t 2 / 5 / 10 um: 0.025608 / 0.063389 / 0.124436 (7.5967x / 3.0689x / 1.5633x below 0.194536); R 500 um: 0.005146 / 0.012843 / 0.025608.
## Hold stress (tau at least (2/3)(0.143) R delta-rho g)
- R 100 um: 0.124248 Pa (heavy gel), 0.208389 Pa (100 kg/m3 carrier), 0.215869 Pa (20 kg/m3). R 500 um: 0.621241, 1.041947, 1.079343 Pa. A lighter carrier needs 1.677x to 1.737x the yield stress.
## Heat at 1 kW per litre (ASSUMED)
- Seconds to rise 10 K with no loop: 41.813 (heavy hydrogel), 1.5 (foam-gel 100 kg/m3, 1500 J/kg K ASSUMED), 0.2 (aerogel web 20 kg/m3, 1000 J/kg K ASSUMED). Coolant for 10 K: 1.439278 L/min per kW. Carnot limit 60 C to 20 C: 0.120066.
## Diode-media bounds
- D1 transit f = mu V / L^2 (mu 0.01 to 10 cm2/Vs, L 1 to 10 um, 1 V ASSUMED): 10 kHz to 1 GHz; 111.1111 kHz to 11.1111 MHz at L 3 um, mu 0.01 to 1.
- D2 RC cutoff (GaAs-class, 5 um element, W 0.5 um, Cj 4.4854 fF): 3.5483 THz / 354.831 GHz / 35.4831 GHz at Rs 10 / 100 / 1000 ohm; all cases 3.5483 GHz to 22.177 THz. Contact resistance Rc 10 ohm / 1 kohm / 100 kohm / 1 Mohm: 322.574 GHz / 32.2574 GHz / 354.477 MHz / 35.4796 MHz.
- Alignment field for 10 kT: 27.2016 / 6.8815 / 2.4330 kV/m at a = 1 / 2.5 / 5 um (eps_m 2.0, K 0.5 ASSUMED).
- D3 superconducting f = (2e/h) Ic Rn: 48.3598 / 96.7196 / 241.7989 / 483.5978 GHz at 0.1 / 0.2 / 0.5 / 1.0 mV (ASSUMED). Published RSFQ toggle circuits 770 GHz at 4.2 K.
## Golden-ratio timing (MODELED, 100,000 pulses, window +/-0.01, uniform expectation 2000)
- Golden 2000; 3/2 33,333; 2 50,000; 8/5 12,500; 1.618 rounded 2101; root 2 1999. Smallest gap times N: golden 0.596086, root 2 0.747139 (root 2 not worse at this length).
- Tap loss: 0.001 -> 0.004345 dB (ref -30 dB); 0.01 -> 0.043648 dB (-20 dB); 0.05 -> 0.222764 dB (-13.0103 dB). Branch delay 10 cm vs 16.18034 cm glass n 1.468: 0.302634 ns.
## Leftovers to watch
- Foam and aerogel shock cushioning not modeled (bench item). Yield stress of real foam-gels not looked up. Organic diode GHz claim is title-only (S10). Golden vs root 2 over longer runs and real jitter. Contact resistance values are ASSUMED. Patent search for the new options not run (see PRIOR-ART-CHECK).
