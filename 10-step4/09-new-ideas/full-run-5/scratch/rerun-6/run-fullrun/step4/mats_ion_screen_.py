""" card: '[card@15050]'. Screen of EVERY mat entry in the combine catalog (S2, MAT*, mat knobs,
and every inventions-master row whose title names a mat/material/coating/film/foam/gel/skin). Class flags are from public materials
science (keyword class only) -> role per heat type. NOT a measurement; every row needs_bench. Trade-secret / sealed rows named only."""
import json, re
D = json.load(open('IDDESC-.json'))
SECRET = ('TRADE SECRET', 'SEALED', 'named only', 'REDACTED', 'private pointer')
keys = [k for k in D if k.startswith(('S2-', 'MAT', 'HNEWMAT', 'HAMMAT'))]
keys += [k for k in D if k.startswith('INV') and re.search(r'\b(mat|mats|material|materials|coating|film|foam|gel|skin|skins|lining|paste|media|aerogel|ceramic|polymer|fibre|fiber|diamond)\b', D[k][0].lower())]
RULES = [
 ('ION_DEVICE_ALREADY', r'sodium-ion|ion cell|battery|electrolyte|ionic', 'already carries ions: direct fit for field/light gating of the ion path (chip-rack and exhaust heat)'),
 ('LOW_T_PROTON_HOST', r'gel|polymer|hydro|organic|molecule|membrane|breath|sweat|fluid|liquid|paste|media|fats|lard|skin', 'possible low-temperature proton/ion host (public: hydrated polymers and gels conduct at 40-100 C); chip-rack heat lane; needs bench'),
 ('HIGH_T_OXIDE_HOST', r'ceramic|oxide|zirconia|ceria|alumin|aln|pykrete|crystal', 'oxide-ion hop only above ~300-350 C (public); engine/exhaust lane only; at chip heat acts as support/skin'),
 ('ELECTRONIC_CONDUCTOR', r'copper|\bcu\b|metal|wire|superconduct|graphene|graphite|carbon|diamond|bas\b|boron arsenide|cable|aerographite', 'electron/heat conductor: electrode, heat spreader or skin around a cell; not an ion gate itself'),
 ('MAGNETIC', r'magnet|altermagnet|crsb|mnte', 'magnetic class: magneto-ionic coupling is public research; altermagnet-steered ions has no public work (long shot)'),
 ('OPTICAL_THERMAL_FILM', r'radiative|film|coating|prism|light', 'film/coating: light-gating or radiative role; ion role unknown'),
]
rows = []; counts = {}
for k in sorted(set(keys)):
    t = (D[k][0] + ' ' + D[k][1]).lower()
    if any(s.lower() in t for s in SECRET):
        cls, role = 'NAMED_ONLY', 'trade-secret / sealed: named only; tested privately; no open description'
    else:
        cls, role = 'UNKNOWN_NEEDS_BENCH', 'ion behaviour unknown until measured'
        for c, rx, rl in RULES:
            if re.search(rx, t): cls, role = c, rl; break
    counts[cls] = counts.get(cls, 0) + 1
    rows.append({'id': k, 'title': D[k][0][:100] if cls != 'NAMED_ONLY' else 'named only', 'class': cls, 'role': role,
                 'heat_lane': {'ION_DEVICE_ALREADY': 'both', 'LOW_T_PROTON_HOST': 'chip-rack (and exhaust if stable)', 'HIGH_T_OXIDE_HOST': 'exhaust', 'ELECTRONIC_CONDUCTOR': 'both (support)', 'MAGNETIC': 'both (long shot)', 'OPTICAL_THERMAL_FILM': 'both (gate/skin)'}.get(cls, 'test'),
                 'gates': ['heat', 'field/light/strain', 'new magnetism'], 'needs_bench': True, 'label': 'class flag (public-science keyword), not a measurement'})
json.dump({'n_mats': len(rows), 'counts': counts, 'rows': rows}, open('MATS-ION-SCREEN-.json', 'w'), indent=1)
print(len(rows), counts)
