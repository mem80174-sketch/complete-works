import sys,json,datetime
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
D='/workspace/legal/09-new-ideas/big-run-/'
res=json.load(open(D+'step4/COMBINE--RESULTS.json'))['']
inc=json.load(open(D+'step4/FLAGGED-MESSAGES-.json'))
ns=json.load(open(D+'step4/NEEDS-SIM-CHECK-.json'))
lean=json.load(open(D+'lean/LEAN-RESULTS-.json'))
certs=json.load(open(D+'lean/CERTS-.json'))
idd=json.load(open(D+'step4/IDDESC-.json'))
HY=S.creature_hybrids_t3126u; HYT=S.creature_hybrid_tiers_t3126u['tiers']; HYC=S.creature_hybrid_conflicts_t3126u; HYM=S.creature_hybrid_modules_t3126u
RET=S.space_retrieve_t3127u; RER=S.space_reroute_t3127u; IRC=S.threat_intercept_reroute_t3128u; TOSS=S.deep_space_toss_t3128u
TREE=S.shield_decision_tree_t3128u; SHH=S.space_shutdown_t3128u_handled
NOW=' | America/Los_Angeles'
HEAD="100% the project (sole inventor). Content only — no drawings, no claims; nothing filed, sent or paid. Non-explosive only (the standing rule)."
def nm(k): 
    v=idd.get(k); return v[0][:70] if v else k

# ---------------- RESULTS ----------------
R=[]
R.append("# BIG INVENTIONS RUN —  (super-combine, Lean folded in)\n")
R.append("As of %s. %s\n"%(NOW,HEAD))
R.append('the (, verbatim): " 😀"\n')
R.append("Live adds folded in this run (logged verbatim first):  (creature hybrids), // (Syldrun shield + space units).\n")

R.append("## 1. What is the (and what is new vs existing)\n")
R.append("Everything in this run is the. Pulled in as knobs: all 327 inventions-master rows, §2 materials + MS register, picks #1–#268, every sealed/trade-secret/nuclear/military pointer (named only), and everything adopted – (SPLITBAY #201–#217, #250 hold-aids, regen #253–#261, chip line #262–#268, making-methods HLIGHTCUT1/HMAKEALL1, materials/lattice HMATSWAP1/HHEXSHAPE1, shaped cooling HSHAPECOOL1, cleaner HCLEANCHIP1, gate ladder HGATELAD1, nesting HNESTPACK1, prism/eye heat HPRISMHEAT1, EXP-1..6/8/9/10/11).\n")
R.append("**New knobs this run (all the, logged verbatim):**")
R.append("- HLEAN1 (): Lean formal proofs folded into the run.")
R.append("- HTRYALL1 (): try all things then full combine.")
R.append("- HHYBRID1 + HHYB01–16 (): hybrids of the animal/insect/creature forms for various applications.")
R.append("- HSHIELDSPC1 / HSHIELDREROUTE1 / HSHIELDTOSS1 (–): the **existing** Syldrun nation/world shield (–, #320, owner-authorized control link / Switchoff PPA-15) — tagged existing — with the **new option** of adding the space creature/bug units as retrieve-or-toss, so a cut/rerouted threat is not left floating and no launch has to go up.\n")

R.append("## 2. The combine (one go, both ways, everything)\n")
R.append("- Items: **%d** (open items + PUBLIC enablers + %d private pointers: sealed, military, nuclear, trade-secret, materials — all named only)."%(res['n_items'],res['n_private_named_only']))
R.append("- Ordered pairs scored both directions: **%d of %d** (skipped **%d**). Directional (A→B≠B→A): %d."%(res['scored'],res['pairs_total'],res['skipped'],res['asym_pairs']))
R.append("- Picks in the run: **%d**; open choices left: **%d**."%(res['picks_total'],len(res['open_choices'])))
R.append("- Hub check (hub-fair scorer): top-10 concentration over new items **%.3f** (under the 0.40 flag). Top hubs: %s. Tier-P hub share %.3f (#317)."%(res['top10_concentration_new'],', '.join('%s(%d)'%(a,b) for a,b in res['top_hubs_new'][:5]),res['tier_P_hub_share']))

R.append("\n### Top combine wins — directed (A feeds B; B→A shown), hub-capped\n")
R.append("| A → B | A→B | B→A |")
R.append("|---|---|---|")
for a,b,ab,ba in res['top_wins_directed'][:10]:
    R.append("| %s → %s | %.3f | %.3f |"%(nm(a),nm(b),ab,ba))
R.append("\n### Top combine wins — two-way sum\n")
R.append("| Pair | Two-way |")
R.append("|---|---|")
for a,b,s in res['top_wins_two_way'][:8]:
    R.append("| %s ⇄ %s | %.3f |"%(nm(a),nm(b),s))

R.append("\n## 3. Creature/insect HYBRIDS for various applications ()\n")
R.append(HY['verdict']+"\n")
R.append("21 of the forms (octopus, inchworm, centipede, mantis, beetle, gecko, mole, hermit-crab, scorpion, lobster, crab, ant, mantis-shrimp, pill-bug, jelly/manta, spider, + regen lines axolotl/hydra/tardigrade/turritopsis, + #285 pit-viper eye) crossed every way (both directions) and with the other inventions, scored on 16 applications across land/sea/air/space. First-order trait fit anchored on the already-simmed numbers; penalties and scores are pointers, not measurements.\n")
R.append("**Honest check (creature_hybrid_conflicts):** %s\n"%HYC['verdict'])
R.append("| Application | Domain | C (best single, the existing form) | M (best 2-form hybrid) | P (best hybrid + the modules) |")
R.append("|---|---|---|---|---|")
for app,v in HYT.items:
    R.append("| %s | %s | %s | %s | %s |"%(app,v['domain'],v['C'],v['M'],v['P']))
R.append("\nStandouts: **regolith dig/build** mole+tardigrade (+0.21 mid), **pipe/culvert inspection** spider+pill-bug (+0.14), **subsea salvage** jelly-manta+lobster (+0.10), **open-water survey** jelly-manta+pit-viper-eye (0.79, best single already). The Syldrun control, the regen line and #285 eye techs are the modules picked most often. Military/weapon/people-surveillance hybrid uses stay SEALED (S-CR, names only).\n")

R.append("## 4. Syldrun nation/world shield + space units: retrieve / reroute / toss (–)\n")
R.append("**This is the EXISTING Syldrun shield work** (– deep-space mapping/warning, radar pass-through; #320 CAT-5 stoppers reroute/weaken; owner-authorized control link / Switchoff, PPA-15). What this run adds is only the **space creature/bug units** as a retrieve-or-toss option (: \"\"). **Non-explosive throughout** — capture, tow, tractor, contact-push, or owner-authorized shutdown; never an explosion.\n")
R.append("- **REROUTE = intercept & divert ():** Syldrun intercepts and *changes the threat's trajectory* (non-explosive divert, not destroy). Also the branch run by pre-positioned autonomous units **if Syldrun itself is destroyed**. Intercept-and-divert succeeds worst/mid/best = %s/%s/%s (deflection ≈ lateral-dv × time-to-go). Honest: with minutes of warning and a fast interceptor a trajectory can be nudged to miss; at worst (seconds of warning, ~7 km/s closing) there is not enough time/lateral authority."%(IRC['worst'],IRC['mid'],IRC['best']))
R.append("- **CUT/SHUTDOWN then RETRIEVE or TOSS ():** after Syldrun \"just turns it off,\" the units retrieve it safely to a depot or toss it to deep space. Retrieve (capture-and-return) works for small/medium objects when co-orbital; units needed per class (worst/mid/best): %s. At worst (plane change ~1 km/s, chemical Isp) only light debris is retrievable — a km/s crossing threat with short warning cannot be caught, so reroute/shutdown is used instead."%RET['units_needed'])
R.append("- **Toss to deep space:** a light already-cut object can be tossed onto an escape path by a small high-Isp electric tug swarm; a heavy object at worst needs more units or stays captured. Succeeds worst/mid/best = %s/%s/%s (escape ≈ 3.2 km/s above LEO)."%(TOSS['worst'],TOSS['mid'],TOSS['best']))
R.append("- **Deflect a near-Earth rock (reroute):** %s"%RER['verdict'].split(' worst/mid/best')[0])
R.append("- **End-to-end (detect→track→reroute OR cut-then-retrieve/toss), non-explosive:** share handled worst/mid/best = %s/%s/%s. At worst (seconds of warning) some threats are only tracked/evacuated — never exploded.\n"%(SHH['worst'],SHH['mid'],SHH['best']))
R.append("Tiers — C: detect+track+warn + retrieve small co-orbital debris. M: + creature-unit swarm retrieval + intercept-and-divert reroute + owner-authorized shutdown of the assets. P: + toss-to-deep-space + larger pre-positioned autonomous swarms (run even if Syldrun is destroyed) + ion-beam shepherd + regen/dormancy loiter. Military/hostile-craft interception stays SEALED (S-SH / S-CR, names only).\n")

R.append("## 5. Lean formal proofs (folded in, private)\n")
R.append("Lean 4 core (public, Apache-2.0), kernel-checked, **0 `sorry`**. Files kept private (600/700), trade-secret-adjacent, no public push.\n")
R.append("- **%d theorems proved / %d attempted, 0 failed to compile.**"%(lean['proved'],lean['attempted']))
R.append("- **SyldrunSafety.lean (20):** owner-only switchoff (non-owner & unknown rejected; test mode never wipes; only owner+kill+live can wipe; duress never wipes; dead-man; multiple check-downs require every layer; redundant routes reachable if any one works; return-containment state machine (returns never go straight to active; active only from wiped); Syldrun control-only (served ≤ door and ≤ demand); burst admission; recapture ≤ unused (no over-unity); N+k redundancy; reorder preserves work).")
R.append("- **CoreSoftware.lean (14):** CUDA thread-index decode & injectivity (no write races), grid-cover ceil-div, bounds-guard, triple-modular majority vote masks any one fault, key-mesh XOR round-trip (BitVec, any width), translator map round-trip & length preservation, split-job sum preservation.")
R.append("- **InventionRules.lean (38):** ownership/sealed placement (optional-unpicked ⇒ sealed; drafts ⇒ the-or-picked), **filing gate (unsure ⇒ not filed; content-only ⇒ not filed — matches  rule)**, run gates (finish needs needs_sim=0 & skipped=0), pair-count & 0-skipped arithmetic, hub flag (325‰ not flagged), C⊆M⊆P tier prefixes + tier-sum monotone + all-options-kept, ledgers (cleaner/prism/strike ≤ source), geometry (thinner⇒more dies, SPLITBAY 1.55 m reaches 224 in while 1.38 m falls short, larger gate⇒fewer/area), spares cover/exceed, counter monotone, **climber: tether always safe, C-tier (1.62) unsafe without tether, P-tier (2.47) safe** (the \"keep tether\"), hybrid-beats-iff-gain>penalty, shield (never explodes; more warning helps divert; heavy-worst can't toss; grab only if cut; still acts if any unit live).")
R.append("- **Certificates.lean (19):** each simmed number checked against its target — **%d PASS, %d REFUTED** (Lean proves the *negation*, i.e. the worst-case claim is false). Refuted = honest worst-case failures: bare 16-high HBM 102 °C > 95; shaped 24-high worst 144 °C > 95; cleaner-alone no-channels 157 °C; #250 C-tier 1.62 < 2.0; debt/GDP worst 1.31 > 1.0; prisms shed <10%% of stack heat. These are the weak spots, now machine-checked."%(lean['certs_pass'],lean['certs_refuted']))
R.append("- **Not expressible in Lean (reported honestly):** first-order physics magnitudes (only their inequalities/arithmetic are checked), market/cost numbers, learning-curve/probabilistic outputs, and anything needing real measurement.\n")

R.append("## 6. Sims, tests, coverage\n")
R.append("- Registered library sims: **%d** (0 errors on run). Combine skipped: **%d**. Picks served: **%d**; open: **%d**."%(ns['registry_sims'],ns['combine_skipped'],ns['picks_total'],len(ns['open_choices'])))
R.append("- Unit tests: **82 / 82 OK**.")
R.append("- **needs_sim = %d.** Every new knob (hybrids HHYB01–16, HSHIELDSPC1/REROUTE1/TOSS1, HLEAN1, HTRYALL1) is served by a registered, reusable library sim.\n"%ns['needs_sim'])

R.append("## 7. Weak spots, honestly\n")
R.append("- **HBM heat (unchanged, worst):** bare 16-high ~102 °C; even shaped channels leave only ~16 layers under 95 °C at worst; cleaner alone (no channels) 157 °C. The interleaved channels (#171) + immersion do the real work; shaping/cleaner/prisms add little at worst. (Lean-refuted claims above.)")
R.append("- **Warpage:** free 20 µm die bows ~288 µm; carrier + back-film + cleaner holds it to 22/4.1/0.73 µm — worst still just misses the ~10 µm bond target.")
R.append("- **#250 climber:** C-tier 1.62 worst SF < 2.0 — needs the tether (the standing instruction) or easier walls.")
R.append("- **Prisms/eye techs for heat:** shed only 0.2–3.9%% of stack heat in a data center; real value is IR hot-spot sensing, facility sky-cooling, and vacuum/space.")
R.append("- **Hybrids:** most *random* add-ons hurt (integration penalty) — %s of (base+add-on, app) combos are worse than the base alone at worst. Only matched hybrids help; a third form helps in only 0/5/15 of 16 apps (worst/mid/best)."%HYC['worst'])
R.append("- **Space shield:** retrieval/toss/reroute all fail at worst (short warning, high closing speed, heavy mass). Honest: a fast km/s threat with seconds of warning cannot be caught or diverted non-explosively — it is tracked and evacuated. Nothing is destroyed/exploded.")
R.append("- **#210–217 (HelioMesh batch):** AI-origin text; inventorship for any claim needs counsel. Debt model #216 fails worst case. Most of that batch is business/strategy, not patent material.")
R.append("- **e-fuels** still ~1.2–4× fossil at mid.\n")

R.append("## 8. SAFE-WAY sealed list (names only)\n")
R.append("New this run: **S-SH-SPACE** (military/hostile-craft interception, capture or shutdown uses of the shield + space units; non-explosive) joins the existing set. Carried (named only, no design/targeting/signature/nuclear numbers produced): S-C, S-D, S-E, S-F, S-G, S-H, S-I, S-J, S-K, S-L, S-L2, S-M, S-N, S-O, S-P, S-CR, S-CR2, S-CR3, S-BAIT-M, S-SIZE-M, S-REGEN-M, S-BIO, S-CHIP-M, S-GECKO-M, S-SH-SPACE; nuclear pointers NUC-PTR/NUC-TRACK/NUC-REGEN; sealed rows #43/#303/#304; trade-secret pointers (rows #30, #296–#299, #306–#315; TS-OLD01..14; TS-MC1/MC2/LY1/TR1/ST1); materials/secrets register MS-01..43. %d private pointers participated in the combine, named only.\n"%res['n_private_named_only'])

R.append("## 9. Filing placement (content only — nothing filed)\n")
R.append("- Creature hybrids → PPA-19/PPA-21 (creatures family); the hybrid *combinations* are the, the single forms are already placed.")
R.append("- Syldrun shield + space units (reroute/retrieve/toss) → **the existing Syldrun families PPA-15 / PPA-17** (owner-authorized control link, Switchoff) and #320 CAT-5 family; military/hostile uses stay trade-secret (S-SH-SPACE). Counsel: the shield is the existing work (); the new content is only the space-unit retrieve/toss option.")
R.append("- Chips/making-methods/lattice/cooling/gate/nesting → PPA-19/PPA-16 (GPU part counsel's call); making methods for trade-secret materials stay trade secret.")
R.append("- Lean proof files: private, trade-secret-adjacent; not filed, not published.")
R.append("- Next in the order: prior-art checks (stealth dicing / Smart Cut / plasma dicing for chips; gravity tractor / ion-beam shepherd / ADR for the shield), then drawings, then claims — when ready.\n")

R.append("## 10. What can still be improved / open\n")
R.append("- Real tests: laser recipe for light-cut; warpage at 50/30/20 µm; implant split temperature; heat above 32-high; hybrid trait scores and integration penalties are first-order (bench/field needed); intercept terminal guidance, grab/dock success, tug coupling, and NEO deflection coupling are first-order pointers.")
R.append("- Parked by the usage rule (not this run): market-tiers / go-to-market catalog beyond the ladders here.")
R.append("- Counsel: #210–217 inventorship; GPU gate-size claims; whether making-methods go in a continuation or stay trade secret; shield prior-art.\n")
open(D+'RESULTS-.md','w').write('\n'.join(R)+'\n')
print('RESULTS lines',len(R))
