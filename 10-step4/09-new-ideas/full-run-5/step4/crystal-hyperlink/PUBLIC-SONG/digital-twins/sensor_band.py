#!/usr/bin/env python3
"""SENSOR-BAND note (): which detector sees which band. E_g -> cutoff lambda_c = hc/E_g = 1239.84 nm eV / E_g. Si E_g = 1.12 eV -> ~1107 nm (response falls from ~950 nm); InGaAs 0.74 eV -> 1675 nm (extended ~2.6 um); Ge 0.66 eV -> 1.88 um; thermopile is spectrally flat (window-limited).
Ideal quantum-limited responsivity R = eta q lambda / (h c) (A/W). Used by the light sweep: SWIR 1450 nm needs InGaAs or a thermopile."""
import json, math
from pathlib import Path
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True)
hc = 1239.84; mats = {"Si photodiode": 1.12, "Ge photodiode": 0.66, "InGaAs (standard)": 0.74, "InGaAs (extended, x=0.82)": 0.48}
bands = {"UV-A 365": 365, "blue 450": 450, "green 532": 532, "red 650": 650, "NIR 850": 850, "NIR 1000": 1000, "NIR 1064": 1064, "SWIR 1310": 1310, "SWIR 1450": 1450, "SWIR 1550": 1550}
def R_ideal(lam_nm, Eg, eta=0.8): return 0.0 if lam_nm > hc/Eg else eta*lam_nm*1e-9*1.602e-19/(6.626e-34*2.998e8)
tab = {m: dict(cutoff_nm=hc/Eg, **{b: round(R_ideal(l, Eg), 3) for b, l in bands.items()}) for m, Eg in mats.items()}
tab["Si photodiode"]["note"] = "ideal; real Si responsivity falls steeply above ~1000 nm (thin absorption depth) and is ~0 beyond 1100 nm"
R = dict(label="Sensor-band table", units="A/W, ideal eta=0.8 (real parts differ; check datasheets)", table=tab, rule="Light sweep: UV-A/visible/NIR<=1000 nm -> Si photodiode (BH1750 is visible-only); 1064-1700 nm -> InGaAs (e.g. a 1 mm InGaAs PD, $15-60) or a thermopile (flat, mW-class, ~$10-30 plus a power calibration); Si is blind at the 1450 nm SWIR bin.",
        uv_safety="UV at hobby/eye-safe level only: UV-A LED (365-395 nm), shielded enclosure with interlock, UV-blocking eyewear, no UV lasers; exposure guidelines (ICNIRP UV-A about 10 kJ/m2 per 8 h; verify) must be met at the eye position.")
(OUT/"sensor_band.json").write_text(json.dumps(R, indent=1)); print({m: round(v["cutoff_nm"]) for m, v in tab.items()})
