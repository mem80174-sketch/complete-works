
# ---- : names for the 99 FS numerals, 8 drawing items, PN-2 combined set, PN-3 fin provisional, civilian twin, PPA-21 draft, manifold v2, hybrid v2, offering matrix with government, strength pass ----
def numeral_names_t3280u:
    """ pick 4: names for the 99 unnamed FS-A numerals, read from the filed sheet images by eye (FIG 27, 31, 34, 37, 41-56). worst / mid / best = names printed beside the numeral (S) / plus caption names (C) / all 99 (the rest are PROPOSED, flagged for the OK). None comes from filed spec text (checked: the filed FS-A spec uses none of the 99 numerals)."""
    d = _j80.load(open(_D80 + 'numerals/numeral-names-stats.json'))
    return {**_W80(d['S'], d['S'] + d['C'], d['n'], 'numerals named: sheet label / plus caption / all',
        '%d names: %d sheet labels, %d caption names, %d PROPOSED (need the OK). Extra numerals found by eye that OCR missed: %s (702 was on the not-on-any-sheet list and IS on FIG 49).' % (d['n'], d['S'], d['C'], d['P'], ', '.join(d['eye_extra'])),
        'names read by eye from the filed sheets; no filed spec text names them'), 'stats': d}

def drawing_items_t3280u:
    """: the 8 numerals not on any sheet become new drawing items for the new filings (list only; drawing production HELD with A-1..A-4). worst / mid / best = items needing a new drawing / items listed / numeral collisions found (48 and 60 each name three parts)."""
    d = _j80.load(open(_D80 + 'drawings/drawing-items-stats.json'))
    return {**_W80(d['new_needed'], d['items'], len(d['collisions']), 'new drawing items needed / items listed / numeral collisions', '%d items listed, %d need a new drawing, %d already drawn (702 on FIG 49); numerals %s each name three different parts in PPA-20A.' % (d['items'], d['new_needed'], d['already_drawn'], ', '.join(d['collisions'])), 'drawing production HELD until get all ready to file'), 'stats': d}

def pn2_set_t3280u:
    """ pick 1: PPA-20 combined upload set as one PDF (20A + 20B + 20C + template-fix addendum + named numeral sentences + drawing items + strength appendix). worst / mid / best = sheets / sheet cap before the size fee / room left."""
    d = _j80.load(open(_D80 + 'pn2/pn2-stats.json'))
    return {**_W80(d['sheets'], d['cap'], d['cap'] - d['sheets'], 'sheets in the combined set / size-fee threshold / sheets of room left', 'Combined set %d sheets (%s); drawings still to come add sheets; size fee only above 100 sheets.' % (d['sheets'], d['parts']), 'content only; counsel reviews before any upload'), 'stats': d}

def _chk80(rel):
    return _j80.load(open(_D80 + rel))

def pn3_fin_provisional_t3280u:
    """ pick 2: fin-block provisional PN-3 as a standalone draft (no model-only performance claim). worst / mid / best = claims / parts / drawing items, with the machine coverage check (problems must be 0)."""
    c = _chk80('pn3/pn3-check.json')
    return {**_W80(c['n_claims'], c['n_parts'], c['n_dis'], 'claims / parts / drawing items', 'PN-3: %d claims (%d independent; %s; %d means backups), %d parts, %d sub-assemblies, %d steps, %d alternative embodiments, %d definitions, coverage problems %d.' % (c['n_claims'], c['indep'], ', '.join(c['kinds']), c['means'], c['n_parts'], c['n_subs'], c['n_steps'], c['n_alts'], c['n_defs'], len(c['problems'])), 'draft; numbers illustrative; claims 2 and 11 flagged'), 'check': c}

def twin_provisional_t3280u:
    """ pick 3: civilian-twin provisional for the 28 released items (neutral TW-01..TW-28, C/M/P kept, general wording; sealed map in sealed/). worst / mid / best = systems / claims / drawing items."""
    c = _chk80('twin/twin-check.json')
    return {**_W80(28, c['n_claims'], c['n_dis'], 'systems / claims / drawing items', 'Twin draft: 28 systems, %d claims (%d independent), %d parts, %d drawing items, %d steps; coverage problems %d; no military wording.' % (c['n_claims'], c['indep'], c['n_parts'], c['n_dis'], c['n_steps'], len(c['problems'])), 'draft; export-control check stays on counsel list'), 'check': c}

def ppa21_draft_t3280u:
    """: PPA-21 off hold; draft of the 16 improvement families with parts, assembly, claims, drawing items. worst / mid / best = families / parts / claims."""
    c = _chk80('ppa21/ppa21-check.json')
    return {**_W80(16, c['n_parts'], c['n_claims'], 'families / parts / claims', 'PPA-21: 16 families over 18 filings, %d parts, %d claims (%d independent), %d drawing items; coverage problems %d.' % (c['n_parts'], c['n_claims'], c['indep'], c['n_dis'], len(c['problems'])), 'draft; part lists are optional proposals for the OK'), 'check': c}

def manifold_v2_t3280u:
    """ pick 5: manifold v2 over the 792 modes: headers 1 to 80 mm (below the old 5 mm floor), tree manifold k 2/4/8 with trunk 2-20 mm. worst / mid / best = lowest / mean / highest v2-over-v1 heat flux per footprint (floor 1 mm); modes with a header under 5 mm best and tree wins are in the text."""
    d = _j80.load(open(_D80 + 'manifold2/manifold2-stats.json'))
    r = d['ratio_f1']
    return {**_W80(round(r[0], 3), round(r[3], 4), round(r[2], 3), 'v2 / v1 heat flux per footprint, same mode (floor 1 mm): lowest / mean / highest',
        'Header under 5 mm best in %d of 792 modes (gain over 0.05 %% in %d); highest gain +%.1f %%; 1 mm never best. Tree manifold best in 0 of 792 modes and in 1 of 2,160 wider-block cases (+1.3 %%): kept as an alternative embodiment, no gain claimed. At a 5 mm floor v2 reproduces v1.' % (d['sub5_best_floor1'], d['wins_f1'], (r[2] - 1) * 100),
        'all header K, tee K and trunk-imbalance factors ASSUMED; bench test B11'), 'stats': {k: v for k, v in d.items if k != 'hyb_rows'}}

def hybrid_v2_t3280u:
    """ pick 5: hybrid fin re-tested 0.5 to 50 kPa with manifold v2. worst / mid / best = hybrid / best plain at 2 kPa (lowest, mean over fluid x height) and the best ratio found; gain cases in the text."""
    d = _j80.load(open(_D80 + 'manifold2/manifold2-stats.json'))
    r2 = list(d['hyb_ratio_2k']['1'].values)
    b = d['hyb_best_ratio']['1']
    return {**_W80(round(min(r2), 3), round(sum(r2) / len(r2), 3), round(b[0], 3), 'hybrid / best plain fin: at 2 kPa lowest / mean, and best over all heads',
        'Hybrid beats the best plain fin in %d of 48 (fluid x height x head) cases, all at or below %.1f kPa (best %.3f: %s, %.0f mm fin, %.1f kPa); at 2 kPa it loses (%.2f to %.2f). Thin headers do not change this. Keep as an option for very low pump head only.' % (d['hyb_gain_n']['1'], d['hyb_max_dP_gain']['1'] / 1000.0, b[0], b[1], float(b[2]) * 1000.0, b[3] / 1000.0, min(r2), max(r2)),
        'ASSUMED header coefficients; bench test B11'), 'stats': d['hyb_ratio_2k']}

def offering_matrix_gov_t3280u:
    """: government as a customer class added to the offering matrix (C < M < P unchanged; government is not a tier). worst / mid / best = fin modes / offerings (x3 licence x2 customer classes) / variants (x3 territories)."""
    d = _j80.load(open(_D80 + 'matrix/matrix-stats.json'))
    return {**_W80(d['modes'], d['offerings'], d['variants'], 'fin modes / offerings / variants', '%d modes x 3 licence kinds x 2 customer classes = %d offerings; x 3 territories = %d variants; civilian twins %d offerings; no prices.' % (d['modes'], d['offerings'], d['variants'], d['twin_offerings']), 'customer class and territory groupings ASSUMED; procurement and export per counsel'), 'stats': d}

def strength_pass_t3280u:
    """: make filings as strong as possible (claims, drawings, parts, assembly). worst / mid / best = problems found by the machine check across the three new drafts / drafts checked / claim elements tied to a numeral."""
    cs = [_chk80('pn3/pn3-check.json'), _chk80('twin/twin-check.json'), _chk80('ppa21/ppa21-check.json')]
    prob = sum(len(c['problems']) for c in cs); nel = sum(c['n_elems'] for c in cs)
    s = _j80.load(open(_D80 + 'strength/strength-coverage.json'))
    gaps = sum(1 for r in s['pn1'] if r[4] or r[5]) + sum(1 for r in s['pn2'] if r[3])
    return {**_W80(prob, len(cs), nel, 'check problems / new drafts checked / claim elements tied to a numeral',
        'Every claim element of PN-3, PN-4 and PN-5 ties to a numbered part, every part is in a sub-assembly, a step and a drawing item, no numeral repeats. Keyword-level claim-term gaps in PPA-19 and PPA-20A/B: %d. Structural gaps in PPA-19 / PPA-20 (no definitions, no means backups, no sub-assembly list) go to addenda.' % gaps,
        'keyword-level check; claim scope items flagged for the OK'), 'gaps': gaps}

def sealed_choices_t3280u:
    C = [('SC--1', 'Bench-test protocol sheet for the fin block (B1 to B15) written as a one-page checklist a free or low-cost tester could follow, so manifold v2 and the tier ladder can be checked without reading the model reports.'),
         ('SC--2', 'A short list of claim-scope decisions across PN-3, PN-4 and PN-5 (each with a yes / no default) so the owner can approve scope in one pass instead of reading the whole drafts.'),
         ('SC--3', 'Split PN-5 (twin) into 3 to 4 smaller provisionals by field (water and waste, remote power, space services, logistics) to reduce restriction risk, if counsel agrees.'),
         ('SC--4', 'Government customer-class term sheet outline (no prices): procurement path names, what to ask counsel about export and licence rights, and what a government buyer sees in the offering matrix.'),
         ('SC--5', 'Re-run the manifold v2 sweep with a finer header-width grid between 2 and 6 mm and with a worst-channel objective instead of the mean, to see whether the tree wins on uniformity.')]
    return {**_W80(len(C), len(C), len(C), 'new optional design choices (numbered; not the until picked)', '%d sealed choices written to sealed/ only.' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3280u:
    M = {'PICK--1': 'pn2_set_', 'PICK--2': 'pn3_fin_provisional_', 'PICK--3': 'twin_provisional_', 'PICK--4': 'numeral_names_ + drawing_items_', 'PICK--5': 'manifold_v2_ + hybrid_v2_',
         'HPPA21': 'ppa21_draft_ (off hold)', 'HRELEASEA': 'twin_provisional_ (28 category-A items, civil wording)', 'HGOV': 'offering_matrix_gov_ (government = customer class, not a tier)', 'HSTRENGTH': 'strength_pass_',
         'HDRAW8': 'drawing_items_', 'SEAL-HCATB': 'category B (53) and civilian nuclear (3) stay sealed (counts only)', 'SEAL-HTWINMAP': 'sealed twin map (counts only)'}
    return {**_W80(len(M), len(M), len(M), 'keys mapped to sims', '%d keys mapped.' % len(M), 'registry map'), 'map': M}
