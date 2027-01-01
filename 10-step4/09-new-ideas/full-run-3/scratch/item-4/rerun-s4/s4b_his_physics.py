#!/usr/bin/env python3
"""First-order honest physics hooks for previously unquantified the levers (//).

Models / pointers, not proof, not lab measurements. No perpetual motion, no free energy.
A store gives back only what was put in, minus losses. Worst / mid / best everywhere.

Every factor below is derived from a named public physical bound or from an already-stated
honesty caveat (not a clean 2x; heat still gates extra watts; coatings cut loss, they do
not create energy). If a lever has no defensible peak-bandwidth mechanism, this module
does not invent a TB/s gain.
"""
from __future__ import annotations

import math

# ---- documented constants (public physics or stated bounds) ----
# Glass-air Fresnel reflectance at normal incidence, n=1.5: ((1.5-1)/(1.5+1))**2 = 0.04
# -> 0.177 dB. A modest AR coat at 0.5% is 0.022 dB. Saving per transmissive surface:
FRESNEL_DB = -10.0 * math.log10(1.0 - 0.04)          # 0.177
AR_DB = -10.0 * math.log10(1.0 - 0.005)               # 0.022
AR_SAVE_DB = FRESNEL_DB - AR_DB                       # 0.155 dB / transmissive surface

# Circular-guide hex vs square lattice: (pi/(2*sqrt(3))) / (pi/4) = 2/sqrt(3)
HEX_IDEAL = 2.0 / math.sqrt(3.0)  # 1.154700...

# Electrical storage round-trip (public class: batteries/caps, not a new invention)
ETA_RT = {"worst": 0.70, "mid": 0.85, "best": 0.92}

# Thermal resistance increment for extra ON-PACKAGE watts, K/W (order-of-magnitude package numbers)
# H4 (the cooling family) cuts this; stores/chargers do not.
THETA_K_PER_W = {
    "worst": {"noH4": 3.0, "H4": 0.8},
    "mid":   {"noH4": 1.0, "H4": 0.35},
    "best":  {"noH4": 0.5, "H4": 0.2},
}


def _cs_pick(cs, w, m, b):
    return {"worst": w, "mid": m, "best": b}[cs]


def store_knobs_on(lv):
    """Any of the store / charger / buffer knobs. One energy-balance, not stacked as free watts."""
    return bool(set(lv) & {"HSTORE1", "HPWR1", "HD1F", "HD1G"})


def apply_optical(cs, lv, *, coup, loss, xt_pen, his_geom):
    """Return (coup, loss, xt_pen, notes). Coatings/lenses/gratings cut or add loss; no new energy."""
    notes = []
    # HPC1: per-surface AR/HR chosen per face. Only a loss cut.
    if "HPC1" in lv:
        n_surf = _cs_pick(cs, 2, 4, 6)
        dB = n_surf * AR_SAVE_DB
        # best: a bit of extra scatter-cut / HR on bounce faces (~0.3 dB), still not energy creation
        if cs == "best":
            dB += 0.30
        elif cs == "mid":
            dB += 0.10
        loss = loss - dB
        notes.append(("HPC1", "loss_dB", -dB, f"{n_surf} transmissive faces AR-coated (Fresnel 4%->0.5%); loss down {dB:.3f} dB, no new energy"))

    # HD1H / HD1M focusing: can improve coupler match; each added uncoated surface has Fresnel cost
    # unless HPC1 is on. Diminishing if both focus knobs are on.
    focus_db = 0.0
    focus_n = 0
    if "HD1H" in lv:
        focus_db += _cs_pick(cs, 0.30, 0.60, 1.00)
        focus_n += 1
    if "HD1M" in lv:
        add = _cs_pick(cs, 0.30, 0.60, 1.00)
        focus_db += add if focus_n == 0 else 0.40 * add
        focus_n += 1
    if "HD1I" in lv:  # taper / gather-then-accelerate; 50% if a focus stage already present
        add = _cs_pick(cs, 0.20, 0.50, 0.80)
        focus_db += add if focus_n == 0 else 0.50 * add
        focus_n += 1
    if focus_db:
        surface_loss = (2 * FRESNEL_DB if "HPC1" not in lv else 2 * AR_DB) * min(focus_n, 2)
        net = focus_db - surface_loss
        coup = coup - net
        loss = loss - net  # loss already included pre-hook coup
        notes.append(("focus_HD1H/M/I", "coup_dB", -net, f"coupling improvement {focus_db:.2f} dB minus {surface_loss:.2f} dB surface cost; concentrates existing light, does not add energy"))

    # HMP1: more prisms => more folding (handled in feed) and more loss + alignment
    if "HMP1" in lv:
        extra = _cs_pick(cs, 0.40, 0.20, 0.10)
        loss = loss + extra
        notes.append(("HMP1", "loss_dB", extra, "extra prism surfaces add insertion/alignment loss; no new energy"))

    # HDF1: grating mux/demux — typically extra insertion loss, often better channel isolation
    if "HDF1" in lv:
        il = _cs_pick(cs, 1.20, 0.60, 0.30)
        xt_scale = _cs_pick(cs, 0.85, 0.70, 0.55)
        new_xt = xt_pen * xt_scale
        loss = loss - xt_pen + new_xt + il  # replace old xt_pen already in loss, add IL
        xt_pen = new_xt
        notes.append(("HDF1", "grating", None, f"grating IL +{il:.2f} dB, crosstalk penalty x{xt_scale:.2f}; demux of existing colours, no new energy"))

    return coup, loss, xt_pen, notes


def apply_guides(cs, lv, *, kind, guides, dens):
    """Hex packing (HC5) on area arrays only. Edge packing unchanged."""
    notes = []
    if "HC5" in lv and kind != "edge":
        fac = _cs_pick(cs, 1.04, 1.10, HEX_IDEAL)
        guides = max(1, int(round(guides * fac)))
        dens = dens * fac
        notes.append(("HC5", "pack_factor", fac, f"hex vs square circular-guide packing; ideal 2/sqrt(3)={HEX_IDEAL:.4f}; edge geom not changed"))
    return guides, dens, notes


def apply_feed(cs, lv, *, feed_raw, e_st, mem_cap):
    """Second stack, extra paths, multi-prism folding. Bounded, not a clean 2x."""
    notes = []
    muls = []
    if "HD1A" in lv:
        # not a clean 2x: power/heat/SerDes limited (the caveat)
        m = _cs_pick(cs, 1.10, 1.40, 1.70)
        muls.append(m)
        notes.append(("HD1A", "stack_mul", m, "second stack in that spot; not a clean 2x; power/heat/SerDes bound"))
    if "HD1J" in lv:
        m = _cs_pick(cs, 1.05, 1.15, 1.25)
        muls.append(m)
        # extra ports cost some store energy
        e_over = _cs_pick(cs, 1.08, 1.06, 1.05)
        e_st = e_st * e_over
        notes.append(("HD1J", "path_mul", m, f"extra parallel access paths, area/alignment bound; store energy x{e_over}"))
    if "HMP1" in lv:
        m = _cs_pick(cs, 1.00, 1.05, 1.10)
        muls.append(m)
        notes.append(("HMP1", "fold_mul", m, "path folding can reach more banks in the same footprint; worst alignment cancels the gain"))
    if muls:
        prod = 1.0
        for m in muls:
            prod *= m
        # honesty cap: extra-access family does not invent a >2.2x on top of existing H3/P12 layers
        capped = min(prod, 2.2)
        feed_raw = feed_raw * capped
        if capped + 1e-12 < prod:
            notes.append(("access_cap", "capped_at", 2.2, f"product {prod:.3f} capped at 2.2 (area/power/alignment honesty bound)"))
        else:
            notes.append(("access_product", "mul", capped, None))
    return feed_raw, e_st, mem_cap, notes


def apply_thermal_T(cs, lv, T, pcap, extra_onpkg_W):
    """On-package extra watts become heat. Off-package stores do not remove that heat."""
    notes = []
    if extra_onpkg_W <= 0:
        return T, notes
    use_h4 = "H4" in lv
    theta = THETA_K_PER_W[cs]["H4" if use_h4 else "noH4"]
    dT = theta * extra_onpkg_W
    T = T + dT
    notes.append(("thermal", "dT_C", dT, f"theta={theta} K/W, extra on-package {extra_onpkg_W:.2f} W; H4={'yes' if use_h4 else 'no'}; stores do not remove this heat"))
    return T, notes


def apply_power_and_stores(cs, lv, *, cap, mem_cap, thermal=None):
    """HSTORE1 / HPWR1 / HD1F / HD1G: peak-shave and delivery, not a new energy source.

    Sustained cap used by the link is still gated by HEAT (thermal envelope).
    Stores/chargers can: (1) slightly help WORST-CASE electrical delivery if the PDN was
    the weak link; (2) fund short peaks / timing (eff, not a free sustained TB/s).
    Round-trip: you only get back eta_rt of what you stored. One energy-balance if several
    of these knobs are on (no triple-counting).
    """
    notes = []
    eta = ETA_RT[cs]
    thermal_cap = cap if thermal is None else thermal  # heat-limited envelope — stores do not raise this
    elec_cap = cap
    burst_eff_mul = 1.0

    if not store_knobs_on(lv) and "HD1C" not in lv:
        return cap, mem_cap, burst_eff_mul, 0.0, notes

    # (1) HPWR1 chargers: extra electrical *delivery* from off-package sources.
    # Using those watts ON the chip still becomes heat, so sustained cap remains thermal
    # unless we were delivery-limited. Worst case assumes some PDN slack to recover;
    # mid/best packages are treated as already delivery-matched to thermal.
    delivery_recover = 0.0
    if "HPWR1" in lv or "HSTORE1" in lv:
        delivery_recover = _cs_pick(cs, 0.06, 0.00, 0.00)  # only a poor PDN was below the thermal cap
        if delivery_recover:
            elec_cap = cap * (1.0 + delivery_recover)
            notes.append(("HPWR1/HSTORE1", "delivery_recover", delivery_recover, "worst-case PDN slack only; mid/best already matched to thermal; not a heat-budget increase"))

    # Sustained electrical/thermal: cannot exceed heat removal
    sustained = min(thermal_cap, elec_cap)

    # (2) Peak-shave / timing: a buffer can support a brief peak above average electrical
    # delivery, then recharge. Energy balance: peak surplus * duty = eta_rt * recharge * (1-duty).
    # For SUSTAINED (duty -> 1) the boost -> 0. We apply the recovered slice only to `eff`
    # (bursty / peak-shaped traffic), never as a free raise of sustained cap.
    if store_knobs_on(lv):
        # reserved peak-to-average that coordination+buffer can use, after losses
        slack = _cs_pick(cs, 0.08, 0.10, 0.12)
        # equivalent burst-utilization help: eta_rt * slack * (1-duty_on_peak).
        # Use a conservative already-on peak duty so this is not a hidden 2x:
        duty_peak = _cs_pick(cs, 0.85, 0.70, 0.55)
        # energy-balance boost on the *bursty effective* metric only
        # surplus_frac * duty_peak = eta * charge_frac * (1-duty_peak)
        # charge_frac limited to slack; surplus_frac = eta * slack * (1-duty_peak)/duty_peak
        surplus = eta * slack * (1.0 - duty_peak) / max(duty_peak, 1e-9)
        burst_eff_mul *= (1.0 + surplus)
        notes.append(("HSTORE1_family", "burst_eff_mul", burst_eff_mul,
                      f"eta_rt={eta}, slack={slack}, peak_duty={duty_peak}, surplus={surplus:.4f}; funds peaks/timing only; sustained cap stays heat-gated; not free energy"))
        # Store power can also peak-shave the optical-store electrical budget the same way,
        # but sustained mem_cap (heat/average) does not rise.
        notes.append(("HSTORE1_family", "sustained_cap", sustained, "min(thermal, electrical); thermal unchanged by stores"))

    # HD1C pocket regulators: path regulation / burst smoothing — effective traffic, not raw peak
    if "HD1C" in lv:
        # small utilization/smoothing help; does not raise cap or feed_raw
        sm = _cs_pick(cs, 1.00, 1.03, 1.06)
        burst_eff_mul *= sm
        notes.append(("HD1C", "reg_eff_mul", sm, "pocket boosts/regulators smooth/extend bursts; not a raw-peak TB/s raise"))

    return sustained, mem_cap, burst_eff_mul, 0.0, notes


def apply_hpl1(cs, lv, cap):
    """Many-emitter volley + mixed-lane scheduling: recover uncoordinated peak-power margin.

    Not auto-adoption of P8. Does not add energy. Bounded by power/area/alignment.
    """
    notes = []
    if "HPL1" not in lv:
        return cap, notes
    # Uncoordinated arrays leave a peak-current reserve; staggered volleys recover part of it
    margin = _cs_pick(cs, 0.12, 0.10, 0.08)
    coord = _cs_pick(cs, 0.40, 0.70, 0.90)
    rec = margin * coord
    cap = cap * (1.0 + rec)
    notes.append(("HPL1", "pcap_stagger_rec", rec, f"recovers uncoordinated peak-margin {margin} at coordination {coord}; not free energy, not auto-P8"))
    return cap, notes


def apply_pendulum(cs, lv, e_tune, E):
    """HPEND1: recover a fraction of slow-down / tune energy. Exchange, not creation.

     'boost without adding' is NOT adopted.
    """
    notes = []
    if "HPEND1" not in lv:
        return E, notes
    rec_frac = _cs_pick(cs, 0.05, 0.20, 0.40)
    recovered = rec_frac * max(e_tune, 0.0)
    E = max(E - recovered, E * 0.5)  # cannot erase the rest of the energy budget
    notes.append(("HPEND1", "recovered_pJ_per_bit", recovered, f"recovers {rec_frac:.2f} of e_tune only; energy exchange, not a new source; no perpetual motion"))
    return E, notes


def still_needs_sim(lv):
    """Levers that remain needs_sim: no defensible peak-bandwidth number (or still policy/architecture)."""
    remain = (
        "HS1", "HS2",  # the ideas beyond the existing S1/S2 honesty gates
        "HD1B",  # compression: effective on compressible data only, not raw rate
        "HD1D",  # QR/2D encoding: no specific new code named
        "HD1E",  # short-lived temps: no independent peak effect beyond the store buffer
        "HD1K", "HD1L",  # mechanical spinner/teeth: mechanical rates << baud; no raw TB/s
        "HC2A", "HC2B", "HC2C", "HC2D",
        "HC3", "HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F",
        "HD7", "HAB", "HOW1", "HLS1", "HS5", "HSEED1", "HACDC1",
        "HALSR1",  #  architecture/containment; not a bandwidth number
        "HIPRES1",  # / inventorship-preservation + secure handoff/backups; process, not BW
        "HCARDS1",  #  cards-and-solve pattern; process, not BW
        "HOBS1",    #  view-only observers; oversee teleports from clean rooms; process, not BW
        "HCONV1",   #  converter pair; conservation, no average-heat-gate circumvention; no invented TB/s
        "HFLUID1",  #  air/liquid/gel/supers coolants; no invented h or k
        "HSTRETCH1",#  heat-stretch/thin; no extra TB/s stacked on H4
        "HPCONV1",  #  prism-converter; WDM already in lam sweep, do not double-count
        "HPC1E",    #  coating everywhere; may hurt absorbers/emitters; no invented extra TB/s
        "HLANE1",   #  reversed pre/post lane geometry; count×width sweep; no free heat-gate bypass
        "HGATE1",   #  gate size/shape/count; more gates need more heat removal; no free bandwidth
        "HWAVE1",   #  oscillatory flow + viscosity; extends HOW1; no free heat-gate bypass
        "HGCOOL1",  #  point-cooling at gate + dual-side boost; boost is burst-only in steady state
        "HLANE2",   #  3D stacked/nested lanes; density win, volumetric heat harder unless cooling scales
        "HPCM1",    #  PCM gate-encasement / melt-refreeze buffer; burst/duty-cycle, not sustained average
        "PPCM1",    #  PUBLIC known PCM buffer; same physics; prior art standing alone
        "PCASE1",   #  PUBLIC known low-R casing / spreader; path only, not a heat sink
        "HSYSCOOL1",#  system-wide distributed cooling network; uniformity, not a free heat-sink
        "PSYSCOOL1",# / PUBLIC rack/board/facility cooling practice; prior art standing alone
        "HLMDUAL1", #  liquid-metal dual-use coolant+conductor/shield/MHD; no free energy
        "HHARV1",   #  waste-heat TEG harvest+store+reuse; low eta, not a BW lever  capture/reuse of amp heat recovers a fraction only, net still a loss; no invented ev
        "PLMCOND1", #  PUBLIC liquid-metal conductivity / LM coolant; prior art standing alone
        "PTEG1",    #  PUBLIC thermoelectric harvest; prior art standing alone
        "HSYLCTL1", # / Syldrun control layer; utilization toward limits, not above them
        "HROAD1",   #  Card 1 path/road system; more lanes/stacks do not raise a power-limited path; residual under-layer cooling needs_sim
        "HTUNNEL1", #  coolant-tunnel / aquarium-surround roads; residual heat-removal needs_sim; no invented pcap
        "HCAM1",    #  the idea-direction: cameras inside the inventions; no invented TB/s or catch-rate
        "PCAM1",    #  PUBLIC camera mechanisms; prior art standing alone; not an ev hook
        "HPIXEL1",  #  pixels anywhere + color modification + the prism tech; no invented feed/WDM double-count
        "PPXEL1",   #  PUBLIC color-filter / wavelength-multiplex mechanisms; prior art standing alone
        "HPXSC1",   #  change/spread/combine pixels and combos; needs_sim; no invented feed or over-unity
        "PPXSC1",   #  PUBLIC binning / spatial spreading / combining; prior art standing alone
        "HC2ANS1",  #  Card 2 answer: walls/floor/shapes/shotgun/artillery/light pixels; no invented feed close; energy cap 1.875 worst
        "PENTRY1",  #  PUBLIC multi-face / side-and-bottom entry; prior art standing alone
        "HSTAGE1",  #  staged filters/walls between store entry and exit; each stage adds energy; no invented e_st cut
        "PSTAGE1",  #  PUBLIC repeater / multi-stage filter / SerDes practice; prior art standing alone
        "HWHSE1",  #  store warehouse/garage/tower/vehicles organization; no invented e_st cut; do not double-count H3/HD1A/HD1J/P12/P13/HSTORE1
        "PWHSE1",  #  PUBLIC garage/warehouse/elevator/burst/TSV practice; prior art standing alone
        "HREUSE1",  #  bounce-back / divert / store-for-reuse of unneeded bits; no invented hit rate or e_st cut  reuse of recaptured amp heat cannot fully cancel the added heat; no invented ev
        "PREUSE1",  #  PUBLIC write-back / divert / prefetch-cache practice; prior art standing alone
        "SYLCUD1",  # #109 Syldrun as better CUDA; was unmapped in LEV until  ingest; no invented CUDA/TB/s
        "HRECAP1",  #  standing recapture / never-drop-small-returns; no over-unity; no invented e_st cut  recapture of added amp heat <= unused leftover, each conversion <100%; no invented ev
        "HINGEST1",  #  standing full-master ingest process; not an ev hook
        "HVEND1",  #  vending / pay-per-need tokens, Syldrun manager; no invented e_st cut; controller overhead is a cost
        "PVEND1",  #  PUBLIC pay-as-you-go / gating / QoS metering; prior art standing alone
        "HADAPT1",  # / the adaptive on/off metering; overhead may fall when off; no e_st cut on needed bits
        "HMATRE1",  #  materials redesign softer/harder, conductive/insulating, heat-resistant, power-efficient; no invented kappa/e_st
        "PMATRE1",  #  PUBLIC graded/tunable/switchable materials practice; prior art standing alone
        "HMATSTR1", #  stretch/expand/breathe/tighten materials; not HSTRETCH1; fatigue and actuation energy count
        "PSTLMAT1", #  PUBLIC elastomer/SMA/SMP/membrane/auxetic/CTE-pair practice; prior art standing alone
        "HMATALL1", #  standing apply-all direct+conceptual; not an ev hook
        "HIDLEON1", #  leave idle units on (all or some) for useful Syldrun backfill vs gate-off vs mixed adaptive; leakage+clock-tree heat, not stored energy
        "PIDLE1",   #  PUBLIC clock/power gating and opportunistic idle-fill; prior art standing alone
        "HPIXST1",  #  optical/pixel/color store redesign + optional pinholes; light does not sit still; no invented e_st
        "HPERMB1",  #  permanent marked double-wall bubble / mini endless core; no invented S1/S2 close
        "PBUBBLE1", #  PUBLIC sandbox/airlock/inspect-then-commit practice; prior art standing alone
        "HMLIST1",  #  per-use-type marked list + partner-code match; no invented S1/S2 close
        "PALLOW1",  #  PUBLIC allowlist/expected-type/pairing-token practice; prior art standing alone
        "HREBLD1",  #  decompose-to-smallest and rebuild exact legit templates; no invented S1/S2 close
        "PCDR1",    #  PUBLIC content disarmament and reconstruction practice; prior art standing alone
        "HTASKC1",  #  rebuild to code specific to the correct task; no invented S1/S2 close
        "PINTBND1", #  PUBLIC capability-token / least-privilege / intent-binding practice; prior art standing alone
        "HDEVSP1",  #  per-device/app correct-behavior spec required before use; no invented S1/S2 close
        "PDEVSP1",  #  PUBLIC per-device/app policy catalog practice; prior art standing alone
        "HBEHAV1",  #  learning-brain behavioral fingerprint + step-up; no invented S1/S2 close
        "PBEHAV1",  #  PUBLIC behavioral biometrics and step-up auth; prior art standing alone
        "HDREAM1",  # // dream-world replica + teleport back to entry and real-chain replay; no invented S1/S2 close
        "PHONEY1",  #  PUBLIC honeypot / deception / sandbox-detonation practice; prior art standing alone
        "HKSTAMP1", # / permanent kill-switch stamp with catalog friend/foe; no invented S1/S2 close
        "PCANARY1", #  PUBLIC canary-token / beacon / remote-wipe / DRM practice; prior art standing alone
        "HREGARC1", #  stamp+archives+prior-registration destination check; no invented S1/S2 close
        "PKYC1",    #  PUBLIC KYC / beneficiary-registration / transaction-monitoring practice; prior art standing alone
        "HDRINB1",  #  dream-world inside sealed bubbles, full loop to trigger before real pass; no invented S1/S2 close
        "HSHRID1",  #  persistent non-vanishing hidden shadow-copy riders + human-escalation lawful response; after-the-fact, not first-act close
        "PHESC1",   #  PUBLIC incident-response / lawful remote-assistance after a report; prior art standing alone
        "HHYP1",    #  hypervisor layer on the already-invented CPU core; public Type-1/Type-2 VMMs in PHYP1; no invented ev close
        "PHYP1",    #  PUBLIC Type-1/Type-2 hypervisor / VMM practice; prior art standing alone
        "HVCORE1",  #  virtual / software-defined logical cores for the endless-cores design; public vCPU/SMT in PVCPU1; no invented ev close
        "PVCPU1",   #  PUBLIC vCPU / SMT / software-defined logical cores; prior art standing alone
        "HHYBCORE1",#  hybrid of the CPU core, hypervisor layer, and virtual cores with Syldrun control; public nested virt in PHYB1; no invented ev close
        "PHYB1",    #  PUBLIC hypervisor-plus-vCPU / nested-virtualization stacks; prior art standing alone
        "HREVTM1",  # / reverse-time retrieval bubbles + trail copies; after-the-fact, not first-act close
        "PREVL1",   #  PUBLIC versioning / journaling / compensating-transaction practice; prior art standing alone
        "PCHKPT1",  #  PUBLIC multi-replica / checkpoint / snapshot trails; prior art standing alone
        "HKEYLNK1", #  persistent carried re-entry key/link + last-resort legally gated destructive kill; after-the-fact, not first-act close
        "PKEYCH1",  #  PUBLIC persistent management keys / callback or re-entry channels; prior art standing alone
        "PWIPE1",   #  PUBLIC remote-wipe / kill-pill / MDM self-destruct tokens; prior art standing alone
        "POPTSTO1", #  PUBLIC optical/holographic/delay-line/cavity/pixel-addressed memory; prior art standing alone
        #  super-combine wiring fix: these the knobs are needs_sim in the inventions master
        # and have no ev hook (ach/eff/feed unchanged). Flag them so they cannot be mistaken
        # for quantified ev closes. No numeric ev effect is added.
        "HCLNBUB1",   #  clone-bubble camouflage; after-the-fact / cover, not a BW or S1/S2 ev close
        "HDETER1",    #  known-presence deterrence; attempt reduction needs_sim, not first-act close
        "HEARTHARCH1",#  Earth-layer architecture template; no invented ev
        "HPLUMB1",    #  plumbing flood/empty/seal; no invented ev
        "HSTOMAX1",   #  store-capacity mechanism; no invented ev close of CARD1
        "HTHROTL1",   #  path throttle-check; no invented ev close of 1.167
        "HFEEDDR1",   #  feed-door widening; no invented ev close of 1.198
        "HDVPOW1",    #  digital/visual/recovery energy-door combo; no over-unity, no invented ev
        "HGRAVFL1",   #  gravity/aqueduct/water-wheel; recovery <100%, no free energy, no invented ev
        "HHEXBOX1",   # / open shape-menu racks and boxes; packing estimate, no invented ev
        "HCONRACK1",  #  container-as-rack volumetric fill; geometry estimate, no invented ev
        "HSPHERE1",   # // per-component sphere/capsule housings + drain-and-open; no invented ev
        "HPINLAS1",   #  pinhole lasers anywhere for low-joule send/receive / watt-to-bit; no invented ev or pJ/bit
        "HFREQNR1",   #  frequency-combo no-recycle join; savings cannot exceed avoided overhead minus hardware; no invented ev
        "HCLOCK1",    # / redesigned #33 internal clock + throttle brain; no invented ev, eta, or pJ/tick
        "HBIDICOOL1", # / double-sided / under-and-over cooling; no invented ev or K/W
        "HIMMERS1",   # / gel/mat/fluid/gas encasement instead or with fins; no invented ev or h
        "HPATHDRV1",  #  angled path-drive + door-side allocation; no invented ev or path-cap close
        "HWALLFD1",   #  wall-feed delivery; no invented ev or door close
        "HHEXTILE1",  #  hex-tile cooling channels; no invented ev or K/W
        "HCATCH1",    #  catch-and-shoot buffer/repeater; no invented ev
        "HSTOADJ1",   #  store-adjacent-to-path; no invented ev or 1.198/1.258 close
        "HOPENLANE1", #  one giant open lane plus some fast lanes; no invented ev or 1.167 close
        "HANGLE1",    #  angles-default, prism only when splitting; no invented ev or 1.167 close
        "HSOLIDWG1", #  solid waveguide vs fiber; no invented ev or 1.167 close
        "HCAMPATH1", #  camera/pixel along the path; no invented ev or 1.167 close
        "HCOOKIE1",  #  one-unit cookie; no invented ev or headline close; full invent queued
        "HMAXPACK1", #  cookie packing per room; no invented ev or headline close
        "HLANEASN1", #  slow/fast cam-vs-laser assignment; no invented ev or 1.167 close
        "HMINISTO1", #  mini-stores only where needed; no invented ev or 1.198 close
        "HPDTEL1",   #  telecom/photodiode physics levers; no invented ev or headline close
        "HSPECMIX1", #  UV/radio/IR + long-range mix into path family; no invented ev or 1.167 close
        "HNEWPD1",   #  new diodes/photodiodes/telecoms patentable-candidate; no sim-invented device or ev
        "HMATPLC1",  #  function-placed semi/SC/lasers-angles; no invented ev or headline close
        "HSECTION1", #  sectioned cookie / keep-together chiplets; no invented ev or headline close
        "HNEWOUTDR1",#  new/improved outside power-intake door; delivery only, no invented ev or headline close
        "HQUADPATH1",#  more TwinPaths / quad-path; T=C*u*(1-r) bounded; no invented ev or headline close
        "HIMPHG1",   #  more/improved HoldGates; no invented ev or headline close
        "HSTACKROT1",#  stack and/or rotate paths/gates; rotate adds no C by itself; no invented ev
        "HMAXSWEEP1",#  max-count sweep of paths/gates; T bounded; no invented ev or headline close
        "HUNITIMP1", #  unit-level TwinPath/HoldGate improvement; direction only; no invented ev
        "HINNERHG1", #  inner-door HoldGate/shapes;  shape/nozzle sweep; no invented ev or close
        "HCONVCG1",  #  spin/rotate/conveyor catch-and-store; rotate adds no C; no invented ev
        "HSEMIENDS1",#  semi at entry/exit ends; each pass under 100%; no invented ev
        "HFRONTBUF1",#  optional front buffer only if it helps; else drop; no invented ev
        "HREVOLV1",  #  revolver load-spin-shoot indexer; no extra energy; no invented ev
        "HGUNMECH1", #  historical gun feed/action concepts as sequencing; no invented ev
        "HROTDOOR1", #  rotating door + whirlwind/spray release; no extra energy; no invented ev
        "HPRISMCOL1",#  prism light-to-color onto faster lanes; insertion loss; no invented ev
        "HBOOSTSL1", #  boosts for larger/slower lanes are amplifiers that cost power; no invented ev
        "HPATHMED1", #  solids short / beamed long / angles where needed; no invented ev  bundle/mats/laser/magnetism at tight path; no invented ev  series of path nodes (reflector / Botts' dot style) along the road; no invented ev  roads of best material combos; no invented ev
        "HSTOEDGE1", #  store to rack-edge length; still pass-through <=100%; no invented ev
        "HFOCAL1",   #  tilt to focal point or reverse; geometry only; no invented ev
        "HINTCEPT1", #  interceptors along the way are routing; no invented ev
        "HFAMAPP1",  #  apply +inner-door/prism set across device family; no invented ev
        "HTHICKLN1", #  thick-in-height lanes; C can rise, T=C*u*(1-r) bounded; no invented ev
        "HSTKBRDG1", #  stacked-bridge lanes; stacking concentrates heat; no invented ev
        "HLOSSSPOT1",#  place at greatest-loss node; no invented ev  series of discrete nodes at best spots, not a single node only; no invented ev  distributed drivers/amps at loss spots; each costs power and adds heat; no invented ev – directional stages at fade/return loss, count and shapes by the math; no invented ev
        "HLANESZ1",  #  match lane sizes to spots; no invented ev
        "HSMALLCAR1",#  shrink cars at condense point; bounded u; no invented ev
        "HCONEDR1",  #  cone;  straight + all shapes/nozzles; no invented ev
        "HALL3MAP1", #  apply  approach to all 3 leftovers; no invented ev
        "HBRANCH1",  #  tree/vein/web branch + railroad switches; topology only; no invented ev  minimum routes / best formations by math; no invented ev
        "HDEPOT1",   #  train depot is a pass-through buffer/router; no invented ev
        "HALL3BR1",  #  apply  branching/depot to all 3 leftovers; no invented ev
        "HSYLTIM1",  #  Syldrun timing of switches/feed/hold; u only, no invented ev
        "HSHORTSOL1",#  short solid; // drawing plus both-branches-from-long-path clarify; no invented ev  short/wide paths, store+cache, shrink bits; no invented ev  wide-trunk/thin-branch or reverse; no invented ev  routes as short as possible by math; no invented ev
        "HWPBEAM1",  #  wires/pipes/beams placed by math on distance; no invented ev
        "HTRFSGN1",  #  traffic lights/signs/cop flow-control; u only; no invented ev
        "HSTORPLC1", #  move store toward mid/math node; eta_rt floor stays; no invented ev
        "HSYLIMP1",  #  Syldrun improve pass; u only, cannot invent C; no invented ev
        "HRECYCUNIT1",#  vertical-rack recycle units at loss nodes; recapture<=unused; no invented ev
        "HMATSEL1",  #  SC/Ag-Au/semi placement + shorten returns; cooling cost counts; no invented ev  new semis on long path: role=switch/control not mover; reserved needs_measurement; no invented ev  SC-at-tight-spots sim band needs_measurement; no leftover remap; no invented ev  road-reflector / Botts' dot nodes along/under road and rack; boost+cool; no leftover remap; no invented ev  best material combos on routes; no invented ev  more drivers/amps; heat recapture cannot make them free; no invented ev – materials figured into each driver/amp, plus shapes; no invented ev
        "HRECYCNM1", #  no-mirror recycle-unit variant; still recapture<=unused; no invented ev
        "HPLCOPT1",  #  math-place every element;  lowest-loss role reorder; no invented ev  road-reflector / Botts' dot nodes; math-place each node; no invented ev  shortest/fewest/best-formation routes by math; no invented ev  more drivers/amps at various places; recapture cannot cancel their heat; no invented ev – directional driver/amp roles, as-many-as-needed count, and shapes; no invented ev
        "HRACKACT1", # - active rack, shortcuts, two-way power, dual-feed; no invented ev  nodes under the road with the rack; no invented ev
        "HBIKEDT1",  #  bicycle-drivetrain-inspired selectable ratio / shifter-throttle; no invented ev
        "HPATHFD1",  #  leftover-to-path feed via catcher/converter; recapture <= unused; no invented ev
        "HSCCKT1",   #  controlled short-circuit / shunt or bypass; no boost-as-energy-gain; no invented ev
        "HREGUL1",   #  step-4-composed regulator; architecture only; no invented ev
        "HCAPINC1",  #  composed capacity-increase arrangement; no invented ev
        "HSYLUIMP1", #  Syldrun utilization self-improvement; u <= 1; no invented ev
        "HPINSCR1",  #  pin-screen / sand-screen displacement; no invented ev
        "HMAGLEV1",  #  magnetic / diamagnetic levitation; not lossless; no invented ev
        "HHUBCIR1",  #  central circulate-and-exit pathway hub; spin or field drive, no energy created; no invented ev,
        "HSTACKCUP1", "PSTACKCUP1", "HSTRIPATH1", "PSTRIPATH1",  # #258 full-fill pack; #261 stripped thick-path / light-cable; needs_sim, no invented ev
        "HSFLOAD1", "PSFLOAD1", "HCAPFUEL1", "HIONCV1", "HNEWFIB1", "HNOCABLE1",
        "HTHINESC1", "PTHINESC1", "HHEATFOIL1", "PHEATFOIL1", "HCOATCV1", "PCOATCV1",  # #239/#240/#236 coatings/foil; no invented dB hook
        "HHOSESNK1", "PHOSESNK1",  # #262 pocket-hose inflate/deflate + snake-constrict on cables/paths; needs_sim, no invented ev
        "HCHAMLIN1", "PCHAMLIN1",  # #263 chamber fin/liner mats, circumference lining, thin mag strips, heat/cooling, fills; needs_sim, no invented ev
        "HSUPCABL1", "PSUPCABL1",  # #264 all-in-one outside/inside super cable to energy door; needs_sim, no invented ev
    )
    return [k for k in remain if k in lv]


# Quantified in this module (have a first-order hook). HS1/HS2 gates stay in ev itself.
QUANTIFIED_BY_PHYSICS = (
    "HPC1", "HC5", "HD1A", "HD1J", "HD1H", "HD1M", "HD1I", "HMP1",
    "HPL1", "HDF1", "HPEND1", "HSTORE1", "HPWR1", "HD1F", "HD1G", "HD1C",
)
