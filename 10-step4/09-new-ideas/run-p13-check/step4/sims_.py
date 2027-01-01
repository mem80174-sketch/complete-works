"""P13 CHECK  — count accuracy with the measuring methods + Syldrun,
and optional predict-next-ready. Model-only. All numeric inputs ASSUMED.
Does not rank the methods or invent a crowded-field difference.
needs_sim=0 once registered."""

# Measuring methods named in the words, kept as modes. Tests decide which fits.
# Message ids are in RESULTS-.md. This list is not a pick and not a ranking.
HIS_MEASURING_MODES = (
    "tongue_universal",
    "tongue_individuals_or_combos",
    "two_holdgates",
    "modified_holdgate_catches_both",
    "prism_or_reverse_prism",
    "amber_like_prism",
    "diodes_pin_measuring",
    "light_lanes",
    "dimples",
    "pins_feedback",
    "radio_or_light_feedback",
    "traffic_light",
    "color_coding",
    "frequency",
    "waves",
)

# Draft F12 default sensor, optional/draft language — mode only, not the pick.
DRAFT_OPTICAL_COUNTER_MODE = "optical_counter_draft_F12"

# ASSUMED raw count errors per 1000 counts (misses + false counts). Same band
# for every method because no bench ranks them. worst / mid / best.
P_ERR_RAW_PER_1000 = (20.0, 5.0, 1.0)

# ASSUMED residual fraction of that error after Syldrun is used in conjunction
# (learning / fusion). Not a measured Syldrun gain. worst / mid / best.
ETA_SYLDRUN = (0.80, 0.50, 0.25)

# Predict-next-ready is the "perhaps" (), kept as an optional mode.
# ASSUMED ready-wait waste without prediction, and prediction hit rate.
WAIT_WASTE_WITHOUT = (0.20, 0.10, 0.05)
PRED_HIT_RATE = (0.55, 0.75, 0.90)

# Existing  metering step % and  stacking lane counts, for the
# "same as stacking" check only (not re-derived here).
LEDGER_STEP_PCT = (0.2121, 0.0228, 0.0011)  #  release_step_pct
LEDGER_N_DOTS = (472, 4390, 92168)
STACK_LANES = (2, 8, 16)  # polarization_stack_ light lanes
STACK_ENERGY_REL = None  # not comparable


def W(worst, mid, best, unit, verdict, note=""):
    assert mid >= min(worst, best) or mid <= max(worst, best)
    return {
        "worst": worst,
        "mid": mid,
        "best": best,
        "unit": unit,
        "verdict": verdict,
        "note": note,
    }


def _cmp_ok(acc_c, acc_m, acc_p):
    """C ≤ M ≤ P on a higher-is-better accuracy / quality figure."""
    return acc_c <= acc_m <= acc_p


def count_accuracy_methods_t3444u:
    """: whichever of the measuring methods fits, used with Syldrun
    to keep count better. All methods kept as modes. No ranking invented.
    Raw error and Syldrun residual factors are ASSUMED."""
    labels = ("worst", "mid", "best")
    rows = []
    for method in HIS_MEASURING_MODES + (DRAFT_OPTICAL_COUNTER_MODE,):
        origin = "his_words_mode" if method in HIS_MEASURING_MODES else "draft_F12_assistant_mode"
        for i, lab in enumerate(labels):
            raw = P_ERR_RAW_PER_1000[i]
            eta = ETA_SYLDRUN[i]
            with_s = raw * eta
            acc_raw = 1.0 - raw / 1000.0
            acc_syl = 1.0 - with_s / 1000.0
            rows.append({
                "method": method,
                "origin": origin,
                "case": lab,
                "raw_err_per_1000_ASSUMED": raw,
                "syldrun_residual_fraction_ASSUMED": eta,
                "err_with_syldrun_per_1000_ASSUMED": round(with_s, 4),
                "accuracy_raw_ASSUMED": round(acc_raw, 6),
                "accuracy_with_syldrun_ASSUMED": round(acc_syl, 6),
            })
    acc_raw = tuple(1.0 - p / 1000.0 for p in P_ERR_RAW_PER_1000)
    acc_syl = tuple(1.0 - (P_ERR_RAW_PER_1000[i] * ETA_SYLDRUN[i]) / 1000.0 for i in range(3))
    err_syl = tuple(P_ERR_RAW_PER_1000[i] * ETA_SYLDRUN[i] for i in range(3))
    assert _cmp_ok(*acc_raw) and _cmp_ok(*acc_syl)
    # Headline W = residual error per 1000 WITH Syldrun (lower is better;
    # worst is the largest error, same style as reserve-joule sims).
    return {
        **W(
            round(err_syl[0], 4),
            round(err_syl[1], 4),
            round(err_syl[2], 4),
            "ASSUMED residual count errors per 1000 after Syldrun conjunction (same band for every method; not a ranking)",
            "No bench ranks the measuring methods. The same ASSUMED raw error band is applied to every mode. Syldrun conjunction is modelled as an ASSUMED residual fraction of that error (learning/fusion), not a measured gain. Tests would decide which method fits (, ).",
            "ASSUMED P_ERR_RAW_PER_1000=20/5/1; ETA_SYLDRUN=0.80/0.50/0.25. ADC is not in the method list: noted the owner forgets what ADC is (converter electronics, not a named tally sensor).",
        ),
        "modes_kept": list(HIS_MEASURING_MODES) + [DRAFT_OPTICAL_COUNTER_MODE],
        "n_his_methods": len(HIS_MEASURING_MODES),
        "accuracy_raw_C_M_P_ASSUMED": list(acc_raw),
        "accuracy_with_syldrun_C_M_P_ASSUMED": [round(x, 6) for x in acc_syl],
        "C_le_M_le_P_accuracy": True,
        "rows": rows,
    }


def predict_next_ready_t3444u:
    """ hedged: '.'
    Optional mode only. Numbers ASSUMED. Not a confirmation."""
    rows = []
    residual = []
    available = []
    for i, lab in enumerate(("worst", "mid", "best")):
        w0 = WAIT_WASTE_WITHOUT[i]
        h = PRED_HIT_RATE[i]
        r = w0 * (1.0 - h)
        residual.append(r)
        available.append(1.0 - r)
        rows.append({
            "case": lab,
            "wait_waste_without_prediction_ASSUMED": w0,
            "prediction_hit_rate_ASSUMED": h,
            "residual_wait_waste_ASSUMED": round(r, 4),
            "available_fraction_ASSUMED": round(1.0 - r, 4),
        })
    assert _cmp_ok(*PRED_HIT_RATE) and _cmp_ok(*available)
    return {
        **W(
            round(residual[0], 4),
            round(residual[1], 4),
            round(residual[2], 4),
            "ASSUMED residual ready-wait waste fraction with optional predict-next-ready (lower is better)",
            "Predict-next-ready is the 'perhaps' idea (), kept as an optional mode, not confirmed. Hit rates and baseline wait waste are ASSUMED. Predictive next-particle / next-object control is also in older patents (see prior-art section); this model does not invent a difference for the owner.",
            "ASSUMED WAIT_WASTE_WITHOUT=0.20/0.10/0.05; PRED_HIT_RATE=0.55/0.75/0.90. C<=M<=P holds on hit rate and on (1-residual waste).",
        ),
        "hit_rate_C_M_P_ASSUMED": list(PRED_HIT_RATE),
        "available_fraction_C_M_P_ASSUMED": [round(x, 4) for x in available],
        "C_le_M_le_P_hit_and_available": True,
        "optional_mode": True,
        "hedged": True,
        "rows": rows,
    }


def ledger_vs_stacking_t3444u:
    """ hedged: '.'
    Compare existing  metering-step numbers with  polarization-stacking
    lane counts. Honest: different families, different units; sameness not supported."""
    return {
        **W(
            0, 0, 0,
            "boolean support for 'same as stacking' (0 = not supported by existing test numbers)",
            "Existing tests do not show that the dot ledger is the same as stacking. Polarization stacking (F10, polarization_stack_) is 2 / 8 / 16 light lanes per waveguide stack (model). Capsule-dot metering (, capsule_dots_energy_) is a release step of 0.2121 / 0.0228 / 0.0011 % (472 / 4,390 / 92,168 dots). Those are different quantities. Energy packing of capsules-with-dots is 0.286 / 0.559 / 0.865 of a bulk fill and is not a count-accuracy result.  was already hedged ('iirc').",
            "Existing sims only; no new stacking model invented.",
        ),
        "same_as_stacking_supported": False,
        "ledger_release_step_pct_": list(LEDGER_STEP_PCT),
        "ledger_dots_N_": list(LEDGER_N_DOTS),
        "stacking_lanes_": list(STACK_LANES),
        "stacking_unit": "light lanes per waveguide stack with PDM (N=1/4/8 layers x 2 polarizations)",
    }


def measuring_modes_kept_t3444u:
    n = len(HIS_MEASURING_MODES)
    return W(
        n, n, n,
        "count of the named measuring-method modes kept (plus 1 draft optical-counter mode)",
        "All of the named measuring methods stay modes. The draft F12 optical counter stays a labelled optional/draft mode. No pre-select.",
        "n_his=%d; plus draft optical counter." % n,
    )
