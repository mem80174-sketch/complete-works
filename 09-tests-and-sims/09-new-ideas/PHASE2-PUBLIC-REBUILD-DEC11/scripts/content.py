# -*- coding: utf-8 -*-
# Phase 2 public rebuild content (public-safe). Plain ASCII hyphens only.
import os, json, re
exec(open(os.path.join(os.path.dirname(__file__), 'jsonidx.py')).read())
REPORT = {
 "W3":"063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md",
 "CL":"PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md",
 "VX":"VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md",
 "DD":"063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/063-DIODES-DIAMOND-CONES-REPORT.md",
 "AS":"ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md",
 "HA":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md",
 "HB":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md",
 "HC":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md",
 "HD":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md",
 "The owner":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md",
 "SD":"STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md",
 "CG":"064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md",
}
RTXT = {k: open(B+v).read() for k, v in REPORT.items()}
LEDGER = []   # (value, tag, key, json_file, json_path, report_file)
MISSING = []
def getp(key, path):
    o = json.load(open(B + SRC[key]))
    for part in path.strip("/").split("/"):
        o = o[int(part)] if isinstance(o, list) else o[part]
    return o
def F(key, s, tag="MODELED", path=None):
    if path is not None:
        v = getp(key, path)
        p = path if s in {format(v, ".6g"), repr(v), str(v)} else None
    else:
        p = find(key, s)
    if p is None:
        if tag in ("ASSUMED", "PUBLISHED", "DERIVED") and s in RTXT[key]:
            p = "(report text, input or derived value)"
        else:
            MISSING.append((key, s)); p = "MISSING"
    LEDGER.append((s, tag, key, SRC[key], p, REPORT[key]))
    return "%s [%s]" % (s, tag)

CIT = {
 "C01": ("Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87.", "https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract"),
 "C02": ("Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359", "https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359"),
 "C03": ("Walsh, M. J. (1983). Riblets as a viscous drag reduction technique. AIAA Journal 21(4):485-486. doi:10.2514/3.60126", "https://doi.org/10.2514/3.60126"),
 "C04": ("Keuning, J. A., Toxopeus, S., Pinkster, J. (2001). The effect of bowshape on the seakeeping performance of a fast monohull. RINA FAST 2001. doi:10.3940/rina.ft.2001.21 (the axe-bow line of work).", "https://doi.org/10.3940/rina.ft.2001.21"),
 "C05": ("Comparative study on added resistance and seakeeping performance of X-bow and wave-piercing monohull in regular head waves. Journal of Marine Science and Engineering 10(6):813 (2022).", "https://www.mdpi.com/2077-1312/10/6/813"),
 "C06": ("US 6,050,208 (Kennedy), Composite structural laminate, issued Apr 18, 2000 (steel-elastomer-steel sandwich plate system, SPS).", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6050208"),
 "C07": ("US 5,778,813 (Kennedy), Composite steel structural plastic sandwich plate systems.", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5778813"),
 "C08": ("Kujala, P., Klanac, A. (2005). Steel sandwich panels in marine applications. Brodogradnja 56(4).", "https://hrcak.srce.hr/457"),
 "C09": ("Holtrop, J., Mennen, G. G. J. (1982). An approximate power prediction method. International Shipbuilding Progress 29(335):166-170. doi:10.3233/isp-1982-2933501", "https://doi.org/10.3233/isp-1982-2933501"),
 "C10": ("Shercliff, J. A. (1962). The Theory of Electromagnetic Flow-Measurement. Cambridge University Press.", "https://catalog.hathitrust.org/Record/007065404"),
 "C11": ("Aplet, L. J., Carson, J. W. (1964). A Faraday effect optical isolator. Applied Optics 3(4):544. doi:10.1364/AO.3.000544", "https://doi.org/10.1364/ao.3.000544"),
 "C12": ("Clapham, P. B., Hutley, M. C. (1973). Reduction of lens reflexion by the moth eye principle. Nature 244:281-282. doi:10.1038/244281a0", "https://www.nature.com/articles/244281a0"),
 "C13": ("Winston, R. (1974). Principles of solar concentrators of a novel design. Solar Energy 16:89-95.", "https://ui.adsabs.harvard.edu/abs/1974SoEn...16...89W/abstract"),
 "C14": ("Theocharous, E. et al. The partial space qualification of a vertically aligned carbon nanotube coating on aluminium substrates for EO applications. National Physical Laboratory publication 6188.", "https://eprintspublications.npl.co.uk/6188/"),
 "C15": ("US 3,514,074 (Self), High energy loss fluid control (multi-stage tortuous-path letdown trim; reissued as RE32197).", "https://www.freepatentsonline.com/3514074.html"),
 "C16": ("US 4,887,942 (Hauge), Pressure exchanger for liquids.", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4887942"),
 "C17": ("Rowe, W. B. (2012). Hydrostatic, Aerostatic and Hybrid Bearing Design. Butterworth-Heinemann. ISBN 978-0-12-396994-1.", "https://shop.elsevier.com/books/hydrostatic-aerostatic-and-hybrid-bearing-design/rowe/978-0-12-396994-1"),
 "C18": ("US 1,952,281 (Ranque), Method and apparatus for obtaining from a fluid under pressure two currents of fluids at different temperatures (vortex tube).", "https://patents.google.com/patent/US1952281A/en"),
 "C19": ("Hilsch, R. (1947). The use of the expansion of gases in a centrifugal field as cooling process. Review of Scientific Instruments 18(2):108. doi:10.1063/1.1740893", "https://doi.org/10.1063/1.1740893"),
 "C20": ("Karnopp, D., Crosby, M. J., Harwood, R. A. (1974). Vibration control using semi-active force generators. Journal of Engineering for Industry 96(2):619-626. doi:10.1115/1.3438373", "https://doi.org/10.1115/1.3438373"),
 "C21": ("Sodano, H. A., Bae, J.-S. (2004). Eddy current damping in structures. The Shock and Vibration Digest 36(6). doi:10.1177/0583102404048517", "https://doi.org/10.1177/0583102404048517"),
 "C22": ("Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437", "https://doi.org/10.1115/97-gt-437"),
 "C23": ("Ligrani, P. M., Oliveira, M. M., Blaskovich, T. (2003). Comparison of heat transfer augmentation techniques. AIAA Journal 41(3). doi:10.2514/2.1964", "https://arc.aiaa.org/doi/10.2514/2.1964"),
 "C24": ("Shoukry, Y., Martin, P., Yona, Y., Diggavi, S., Srivastava, M. (2015). PyCRA: physical challenge-response authentication for active sensors under spoofing attacks. ACM CCS 2015. doi:10.1145/2810103.2813679", "https://dl.acm.org/doi/10.1145/2810103.2813679"),
 "C25": ("NASA Kennedy Space Center, Electrodynamic Dust Shield (Calle et al.), lunar surface demonstration report, NASA NTRS 20250009407.", "https://ntrs.nasa.gov/api/citations/20250009407/downloads/EDS_ESA%20Newsletter%20paper%202025_Final_WithAuthors.pdf"),
}
def cite(*ks): return "; ".join("[%s]" % k for k in ks)

MODEL_NOTE = ("All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing "
              "before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; "
              "[ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; "
              "it is not claimed on its own.")

# Shared Dec 11 levers (strings built once; each registers ledger rows on use)
def L_keygate():
    return ("Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught "
            "the all-channel spoof at " + F("CL","1","MODELED","/L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value") + " with false reject " + F("CL","0.01175") + "; the Dec 11 asymmetric run with five channels, "
            "chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of "
            + F("AS","0.9704") + " over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at "
            + F("AS","0.954") + " with false reject " + F("AS","0.0135") + ". Honest limit: a change that is physically real upstream of admission "
            "is still missed " + F("AS","0.986") + " unless a signed outside reference is added (miss " + F("AS","0.03600000000000003") + ").")
def L_viblock():
    return ("Mount vibration lock: a parallel tuned-mass bypass cut the two-stage mount resonance peak from " + F("CL","24.6427") + " to "
            + F("CL","4.3404695548557894") + "; adding a base-reacting voice coil driven by absolute velocity (skyhook) cut it to "
            + F("AS","1.0525536445110497") + " and the tuned-mass swing to " + F("AS","1.0133088606035368") + " (" + F("AS","7.667772338539571") + " times less).")
def L_tree():
    return ("Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution " + F("CL","1.7795751161996836") + "; the equal-path tree brings it to zero [DERIVED].")
def L_heatch():
    return ("Vertical heat channels: 1 mm graphite with radial edge-on channels gives a best equal-mass hotspot rise of " + F("CL","6.926291465737231") + " K versus "
            + F("CL","51.99723559446349") + " K for copper in the same 2-D model.")
def L_grid():
    return ("Open clear-window rib grid: where a conductive skin is required, graphene ribs around open apertures keep relay transmission "
            + F("CL","0.9840331658487711") + " at 1000 ohm/sq versus " + F("CL","0.9662871949999999") + " for a full sheet; it wins only below one-layer conductance.")
def L_surface_heat():
    return ("Three-way surface rule (heat walls): concave dimples reach thermal performance factor " + F("HD","1.63988","DERIVED") + " to " + F("HD","1.77625","DERIVED")
            + " at the published dimple point " + cite("C22","C23") + ", while rounded-tip riblets on a heat wall score only " + F("CG","0.988313") + ".")
def L_surface_lam():
    return ("Three-way surface rule (laminar): in laminar microchannels (Re " + F("CG","498.008") + " to " + F("CG","996.016") + ") grooves only add wetted area, up to "
            + F("CG","41.4214") + " % more friction, so these walls stay smooth.")
def L_riblet_core():
    return ("Rounded-tip micro-riblets at r_tip/s 0.05 keep a turbulent skin-friction cut of " + F("CG","0.072") + " (razor tips " + F("CG","0.08") + ", r_tip/s 0.02 "
            + F("CG","0.0768") + "), spacing set at s+ 15 " + cite("C01","C02","C03") + ".")
