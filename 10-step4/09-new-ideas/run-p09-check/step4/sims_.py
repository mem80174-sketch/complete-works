# : fail-safe closed vs open vs both-as-modes, with a kept-back
# store/reuse reserve for an emergency click-into-place latch move on power loss.
# the answers (): closed seems better; if the right state is open, ; backup power; store/reuse as emergency click; Syldrun always save
# enough reuse storing for power-off close or open; or both, tests decide.
# Mechanism of how the reserve is delivered (pulse, spring release, piezo, etc.) is an
# optional design choice, labelled as such — not the invention.
# All types and direction modes are kept as modes. ASSUMED inputs flagged. Model-only. Bench test.

def W(w, m, b, unit, verdict, note=''):
    return {'worst': w, 'mid': m, 'best': b, 'unit': unit, 'verdict': verdict, 'note': note}

# Pump-style bands: for reserve NEEDED, worst = largest reserve (hardest case), best = smallest.
# E_sw mid 1 J is the  L1 ASSUMED switch energy for a bistable (not a measured flood-gate).
E_SW_J = (5.0, 1.0, 0.2)          # ASSUMED J per unit actuation (worst / mid / best)
ETA_REUSE = (0.25, 0.50, 0.80)    # ASSUMED store/reuse-to-click conversion
MARGIN = (2.0, 1.5, 1.2)          # ASSUMED safety factor on the reserved energy
# Small pre-armed snap ( L4 spring 0.2/1/4 mJ) plus an ASSUMED release pulse:
E_RELEASE_ARMED_J = (0.20, 0.05, 0.01)  # ASSUMED; optional design choice if a spring is already armed

# Type bookkeeping. n_eff is how many unit actuations must succeed for the emergency move.
# Counts come from prior tests where they exist; otherwise ASSUMED and labelled.
# source: the-words vs test-option vs optional design choice
TYPES = [
    # name, n_eff_w/m/b, e_unit (use E_SW or E_RELEASE_ARMED), source, note
    dict(name='snap-gate', n=(1, 1, 1), e='E_SW', source='test-option ( best FoM shape: bistable snap-gate);  self-moving latches',
         note='Single snap-gate. If unarmed, same unit energy as a bistable click. Pre-armed spring row is separate.'),
    dict(name='snap-gate, pre-armed spring (optional design choice)', n=(1, 1, 1), e='E_ARMED', source='optional design choice built on  L4 spring numbers + an ASSUMED release pulse',
         note='optional design choice: mechanical spring already armed (L4 0.2/1/4 mJ); reserve is only a release pulse, not the full 1 J click. Not the specified mechanism.'),
    dict(name='bistable', n=(1, 1, 1), e='E_SW', source='the-words / filed PPA-17 cl. 75 (zero-hold bistable);  L1',
         note='Stays in last state on power cut (L1). Emergency click needs stored energy to change state.'),
    dict(name='strips', n=(8, 8, 8), e='E_SW_STRIP', source='the-words  /  strips; test  used 8 strips (13% space, 5.7% fail-to-seal)',
         note='n=8 from . Each strip ASSUMED 0.25 of a full unit (smaller pieces). All 8 must move to seal in that model.'),
    dict(name='big+small', n=(2.0, 1.2, 1.2), e='E_SW', source='the-words  big and small pieces; test  pilot-operated big+small (seal winner 0.5% ASSUMED)',
         note='n_eff mid 1.2 ASSUMED (pilot 0.2 + main 1.0) if the small one trips a stored move of the large one. Worst treats both as full units (n=2). Pilot-trip mechanism is an optional reading of "pilot-operated," not a new claim that the owner designed the linkage.'),
    dict(name='diverse pair', n=(2, 2, 2), e='E_SW', source='test-option  diverse-shape pair + 2-of-3 (0.35% fail vs same-shape pair 0.73% vs single 5%)',
         note='Two different-shape latches must be movable. 2-of-3 is a three-body vote, listed as its own row.'),
    dict(name='same-shape pair', n=(2, 2, 2), e='E_SW', source='test-option  (same-shape pair 0.73% fail)',
         note='Kept as a mode so lesser pair options stay available ( licensing).'),
    dict(name='2-of-3 vote', n=(3, 2, 2), e='E_SW', source='test-option  diverse pair + 2-of-3; public voting art',
         note='Worst: all 3 must be clickable. Mid/best: 2-of-3 so two moves are enough. This is three bodies, not a double latch.'),
    dict(name='ladder', n=(3, 3, 2), e='E_SW', source='optional design choice (unfiled PN-4 F6 latch ladder;  yes-to-all).  /  I2.',
         note='optional design choice, not the named invention. Mid n=3 (first + diverse second + strip stage kept as a mode). Best n=2 drops the strip stage (I2: strip was space, not reliability).'),
]

MODES = ['closed', 'open', 'both (one emergency move)', 'both (enough to click and correct)']

def _unit_energy(e_kind, band):
    # band 0=worst, 1=mid, 2=best (for needed reserve, high E is worst)
    if e_kind == 'E_SW':
        return E_SW_J[band]
    if e_kind == 'E_ARMED':
        return E_RELEASE_ARMED_J[band]
    if e_kind == 'E_SW_STRIP':
        return E_SW_J[band] * 0.25  # ASSUMED scale for a strip vs a full gate
    raise ValueError(e_kind)

def _reserve_j(n_eff, e_kind, band, copies=1):
    e = _unit_energy(e_kind, band)
    return n_eff[band] * e * MARGIN[band] / ETA_REUSE[band] * copies

def latch_failsafe_reserve_t3421u:
    """Reserve energy (J) that must be kept back from the store/reuse path so that, on power loss,
    an emergency click can move the latch to the fail-safe state. Modes closed / open / both are
    all kept. E_open = E_close is ASSUMED (symmetric click). 'both (one move)' = one direction;
    'both (click and correct)' = 2x, an assistant model choice. Backup power is a second source
    of the same reserve, not a reduction and not an OSHA isolator.
    Returns W of the mid-case bistable 'both (one move)' reserve plus a full table."""
    rows = []
    for typ in TYPES:
        rec = {'type': typ['name'], 'source': typ['source'], 'note': typ['note'],
               'n_eff_worst_mid_best': typ['n'], 'e_kind': typ['e']}
        for mode in MODES:
            copies = 2 if mode.startswith('both (enough') else 1
            # closed, open, both-one-move share the same energy if symmetric
            vals = tuple(_reserve_j(typ['n'], typ['e'], b, copies) for b in (0, 1, 2))
            rec[mode] = {'worst': vals[0], 'mid': vals[1], 'best': vals[2], 'unit': 'J reserved'}
        rows.append(rec)

    # headline: bistable, both (one move) — the stay-put problem the reserve is meant to fix
    bistable = next(r for r in rows if r['type'] == 'bistable')
    wmb = bistable['both (one emergency move)']
    verdict = ('Reserve is computable under ASSUMED inputs and can be kept as a Syldrun '
               'always-save-enough rule (). It does not by itself satisfy OSHA 1910.147 '
               'physical isolation. Closed / open / both stay modes. Bench test.')
    note = ('ASSUMED: E_sw 5/1/0.2 J; eta 0.25/0.50/0.80; margin 2.0/1.5/1.2; strip scale 0.25; '
            'symmetric E_open=E_close.  L1 mid switch was 1 J ASSUMED. Model-only.')
    out = W(round(wmb['worst'], 3), round(wmb['mid'], 3), round(wmb['best'], 3),
            'J reserved (bistable, both as one emergency move, worst/mid/best)',
            verdict, note)
    out['assumed'] = {
        'E_sw_J_worst_mid_best': E_SW_J,
        'eta_reuse_worst_mid_best': ETA_REUSE,
        'margin_worst_mid_best': MARGIN,
        'strip_unit_scale': 0.25,
        'E_release_armed_J_worst_mid_best': E_RELEASE_ARMED_J,
        'E_open_equals_E_close': True,
        'flag': 'ASSUMED / model-only / bench test required',
    }
    out['modes_kept'] = MODES
    out['types_kept'] = [t['name'] for t in TYPES]
    out['table'] = rows
    out['his_vs_assistant'] = {
        'the': ['closed seems better ()',
                'if the right state is open, ',
                'backup power',
                'store/reuse as emergency click-into-place',
                'Syldrun always save enough reuse storing for close or open',
                'or both, whichever tests say is best',
                'keep lesser options as modes ( licensing)'],
        'assistant_options_labelled': [
            'how the reserved energy is delivered (solenoid pulse, spring release, piezo, etc.)',
            'pre-armed snap release-pulse row',
            'pilot-trip n_eff 1.2 for big+small',
            'both (enough to click and correct) = 2x reserve',
            'ladder type (unfiled F6)',
        ],
    }
    return out

def latch_failsafe_modes_t3421u:
    """Direction modes only, all kept. Tests decide closed vs open vs both ( / -style)."""
    r = latch_failsafe_reserve_t3421u
    return W(3, 3, 3, 'count of direction modes kept (closed, open, both)',
             'All three direction modes kept; the owner leans closed but will pick the right one and let tests decide both.',
             'the answer. No mode dropped.')

def syldrun_reserve_rule_consistency_t3421u:
    """Not a physics score. Checks whether 'always keep reserve' is consistent with the Syldrun words."""
    # qualitative: mid=consistent as a requested safety-side rule; not already proven implemented
    return W(
        0, 1, 1,
        'consistency (0=conflict with the words, 1=consistent as a requested rule, not a bench result)',
        'Consistent with the safety-side words as a requested always-save-enough rule; not found as an already-built Syldrun feature; does not replace OSHA isolation.',
        'See ADDENDUM-.md. Sealed items named only.'
    )

def sealed_choices_t3421u:
    """No new sealed choices issued this run (needs_sim was the reserve table). Placeholder count 0."""
    return W(0, 0, 0, 'new sealed choices issued', 'none this run', '')

def adopt_everywhere_t3421u:
    return {'map': {
        'HLATFAILCLOSED': 'latch_failsafe_reserve_ closed mode',
        'HLATFAILOPEN': 'latch_failsafe_reserve_ open mode',
        'HLATFAILBOTH': 'latch_failsafe_reserve_ both modes',
        'HRESERVECLICK': 'kept-back store/reuse reserve for emergency click',
        'HSYLRESERVE': 'Syldrun always-save-enough rule (; consistency check only)',
    }}
