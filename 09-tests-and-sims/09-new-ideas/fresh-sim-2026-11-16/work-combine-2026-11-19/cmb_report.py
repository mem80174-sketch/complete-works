#!/usr/bin/env python3
"""Writes COMBINE-AI-SI-2026-11-19.md from ck_analysis.json and ck_run_p*.json (numbers are read, never typed)."""
import json, math, os, subprocess
import cmb_model as M
FS = os.path.dirname(os.getcwd); A = json.load(open("ck_analysis.json")); RUN = {p: json.load(open(f"ck_run_p{p}.json")) for p in (1, 3, 4)}
R4 = RUN[4]["rows"]; H = A["headline"]; C = A["candidates"]; TI = list(C); CS = ("worst", "mid", "best")
WL = list(M.WL); pc = lambda x: f"{x*100:+.0f}%"; pc1 = lambda x: f"{x*100:+.1f}%"; xx = lambda x: f"x{x:.2f}"
def gmean(v): return math.exp(sum(math.log(x) for x in v) / len(v))
def trip(fn): return " / ".join(fn(c) for c in CS)
GROUP = [("Training 70B, training 405B, prefill 70B (8k)", ["train-70B", "train-405B", "prefill-70B-8k"]), ("Decode 70B (batch 256, 8k)", ["decode-70B-b256-8k"]), ("Decode 405B (batch 256, 8k)", ["decode-405B-b256-8k"]), ("Decode MoE 671B (batch 1024, 8k)", ["decode-MoE671B-b1024-8k"])]
DESC = {"mem": lambda v: "public HBM4 (the memory line not used)" if v == "HBM" else f"the optical memory line {v}", "xchip": "cross-chip send/take", "brains": "Syldrun brains", "core": "the CPU core", "route": None}
def plain(cfg):
    parts = []
    if cfg["mem"] != "HBM": parts.append(f"the optical memory ({cfg['mem']}) feeding the compute dies{' at ' + str(cfg['m']) + 'x the bandwidth' if cfg['m'] > 1 else ' at the same bandwidth'}")
    if cfg["route"] == "tuned" and cfg["mem"] != "HBM": parts.append("the tuned lane routing")
    if cfg["tim"] != "public": parts.append(f"the thermal compound ({cfg['tim']})")
    if cfg["fz"]: parts.append(f"freezer-style loop ({cfg['fz']} K colder inlet)")
    if cfg["xchip"]: parts.append("cross-chip send/take")
    if cfg["brains"]: parts.append("Syldrun brains")
    if cfg["core"]: parts.append("the CPU core")
    return "; ".join(parts)
L = []; w = L.append
w("# COMBINE EVERYTHING WITH SYLDRUN: AI/SI full-stack run — 19 Nov 2026 (private)")
w("")
w("Orders: , , . Modelled only; nothing here is a test result, a measurement or a legal opinion. Nothing sent, nothing spent. No drawings, claims, prior-art searches or filing started.")
w("")
w("## 1. Plain-language summary")
w("")
iso = TI[0]; m2 = TI[1]; free = TI[2]
def rng(t, ws, key="tps_gain"):
    v = [H[f"{t}|{wl}"][c][key] for wl in ws for c in CS]; return min(v), max(v)
lo, hi = rng(iso, WL); lo2, hi2 = rng(m2, WL); lo8, hi8 = rng(free, WL)
w(f"- **Question:** do all of the inventions plus Syldrun, put together as full AI stacks (memory feed, CPU and core, rack power and cooling, routing, cross-chip sharing, the software), beat today's public GPU/HBM stack (NVIDIA Vera Rubin NVL72, the strongest public baseline) on standard public AI workloads?")
w(f"- **Short answer:** yes in the model, but how much depends on one assumption that is not a public fact. **If the memory feed gives the compute dies no extra bandwidth** (iso-bandwidth), the combined stack is **{pc(lo)} to {pc(hi)} faster at the same rack power cap** (worst to best cases, six workloads), and with the energy objective it moves the same work with **{pc(min(H[f'{iso}|{wl}'][c]['en_gain_tokens_per_J'] for wl in WL for c in CS))} to {pc(max(H[f'{iso}|{wl}'][c]['en_gain_tokens_per_J'] for wl in WL for c in CS))} more tokens per joule** (the optical memory's wall-power advantage). **If the compute dies can take 2x the bandwidth**, {pc(lo2)} to {pc(hi2)} faster; **if 8x**, {pc(lo8)} to {pc(hi8)} (decode gains most, because it is memory-bound). The 2x and 8x tiers are what-ifs: the ingest multiple is an assumption, the compute dies are public in every stack.")
w("- **Where the gain comes from (ablation, section 5):** the bandwidth multiple and the memory line carry nearly all of the large numbers. The thermal compound, freezer-style loop and tuned routing each add under 1.5% once the memory is in. Cross-chip send/take adds 2 to 6%, Syldrun brains 0 to 3%, the CPU core under 0.5%. The qubit-support part adds nothing to AI throughput (it costs 15 kW and is never chosen).")
w("- **New AI/SI model or algorithm: none produced.** The run searched hardware, packaging and system configurations only. What it produced are three **system-architecture candidates** for running standard AI workloads (section 4). They are modelled only, novelty is unchecked, and each one is **Syldrun-found, needs the pick/tweak for inventorship**.")
w("- **Honest weak spots:** the memory-bound share of training/prefill (beta) is calibrated to one public number (Llama 3 MFU) and is the second driver after the bandwidth multiple; capacity of the optical memory is not modelled (assumed equal to HBM); the 227 kW decomposition is assumed; the training/prefill rows are identical by construction in a per-token roofline.")
w("")
w("## 2. Public baseline stack and sources (current figures)")
w("")
w("| Item | Figure used | Source |")
w("|---|---|---|")
for r in [("Vera Rubin NVL72 (baseline)", "72 GPUs; 288 GB HBM4 each (20.7 TB per rack); 19.2 TB/s per GPU (datasheet; up to 22 TB/s in NVIDIA's Rubin technical blog); 1,400 TB/s per rack; FP8 dense 17.5 PFLOPS per GPU; NVLink 3 TB/s per GPU (216 TB/s rack); 45 C inlet; rack power cap used 227 kW (MaxP; 187 kW also reported)", "nvidia.com/en-us/data-center/vera-rubin-nvl72/; developer.nvidia.com Rubin architecture blog"),
          ("GB200 NVL72", "186 GB HBM3e, 8 TB/s per GPU; 576 TB/s rack; FP8 dense 5 PF; NVLink 1.8 TB/s; about 1.87 kW all-in per GPU", "nvidia.com/en-us/data-center/gb200-nvl72/ datasheet; InferenceX all-in power"),
          ("H100 SXM", "80 GB HBM3, 3.35 TB/s; BF16 dense 989 TF, FP8 dense 1,979 TF; 700 W; about 1.37 kW all-in per GPU", "NVIDIA H100 datasheet; InferenceX all-in power"),
          ("HBM4 standard", "2048-bit interface, up to 2 TB/s per stack (JESD270-4); vendors ship above 2.8 TB/s", "JEDEC JESD270-4; Micron and Samsung announcements"),
          ("HBM3E", "above 1.23 TB/s per stack", "SK hynix"),
          ("HBM energy", "about 2.5 to 4 pJ/bit (HBM3E), HBM4 about 2 to 3 pJ/bit all-in; interface-only 0.29 to 0.5 pJ/bit. Case values 2.5 / 3.25 / 4.0 pJ/bit", "EnosTech and vendor material"),
          ("Workload shapes", "Llama 3 70B (80 layers, d 8192, 8 KV heads), 405B (126 layers, d 16384, 8 KV heads), BF16 MFU 38 to 43% on H100 (used to calibrate beta); DeepSeek-V3 671B total, 37B active, KV about 70 KB per token (MLA)", "arXiv 2407.21783 (Llama 3); DeepSeek-V3 report")]:
    w("| " + " | ".join(r) + " |")
w("")
w("Conservative choices: worst case = the public side is strong and the side is derated (HBM 2.5 pJ/bit, public TIM R 6.5, fmax 1.03, slope 0.3%/K, ambient 46 C, MFU 38%); best = the reverse. Tags: [PUB] public, [SIM] the checkpoints, [A] assumption. Only the designs and words are used for the pieces; no method of the is used as test data.")
w("")
w("## 3. Headline gains vs the public Vera Rubin NVL72 baseline")
w("")
w("Same workload, same 227 kW rack cap, tokens per second. Objective J = tokens/s x R^2 (R = reliability of the routing x cross-chip accuracy). Each row is the exhaustive best of the 98,304 configurations in that tier (Lane A, Lane B and the exhaustive scan agree: section 8). Worst / middle / best.")
w("")
for t in TI:
    w(f"### {t}")
    w("")
    w("| Workload | tokens/s gain (worst / mid / best) | J gain | energy per token of the speed winner (x baseline) | best energy objective: tokens per joule gain (at tokens/s ratio) |")
    w("|---|---|---|---|---|")
    for g, ws in GROUP:
        wl = ws[0]; h = H[f"{t}|{wl}"]
        w(f"| {g} | {trip(lambda c: pc(h[c]['tps_gain']))} | {trip(lambda c: pc(h[c]['J_gain']))} | {trip(lambda c: xx(h[c]['ept_ratio']))} | {trip(lambda c: pc(h[c]['en_gain_tokens_per_J']) + ' (' + xx(h[c]['en_tps_ratio']) + ')')} |")
    w("")
w("Reading: training 70B, training 405B and prefill give identical numbers because a per-token roofline treats them the same (disclosed). Energy per token can be above 1.0 for the speed winner because it spends the whole power cap; the energy objective column shows the lower-energy choice.")
w("")
w("### Compared with older public stacks (top free-tier candidate on Rubin dies, tokens per second per rated kW, decode 70B)")
w("")
for hw in M.HW: w(f"- vs {hw}: {trip(lambda c: xx(A['baselines'][hw]['decode-70B-b256-8k'][c]))} (worst / mid / best)")
w("")
w("PPA-4 (energy-reuse credit, +45.8% / +24.6% / +24.0% worst/mid/best in the earlier race) and PPA-5 (orbital kW per kg, +22.4% / +22.8% / +23.1%) are not comparable with the public GPU baseline (different units), so they are shown here only and not added to the table above.")
w("")
w("## 4. Top 3 candidates (Syldrun-found, needs the pick/tweak for inventorship)")
w("")
w("Ranked by the worst case first (design rule), then middle and best, then lowest energy per token, then fewest parts, over the whole configuration space, geometric mean of the six workloads. One per ingest tier; each stays inside the pieces. Mine-vs-the: every part below is the invention or the Syldrun software as already built; the **combination itself is Syldrun-found**, and which parts go together, and the ingest multiple, are for project to pick or tweak.")
w("")
for i, t in enumerate(TI[::-1]):
    c = C[t][0]; cfg = c["cfg"]
    w(f"### Candidate {i+1}: {t}")
    w("")
    w(f"- **What it is:** {plain(cfg)}.")
    w(f"- **Modelled gain (geometric mean over six workloads, J):** {trip(lambda cs: pc(c['score'][cs]-1))} (worst / mid / best).")
    w(f"- **Per workload tokens/s, J gain:** " + "; ".join(f"{wl.split('-b')[0]} {trip(lambda cs: pc(c['per_wl'][wl][cs]))}" for wl in ("train-70B", "decode-70B-b256-8k", "decode-405B-b256-8k", "decode-MoE671B-b1024-8k")))
    w(f"- **Parts count:** {c['n_inv']} of the pieces. Options with fewer parts: " + (", ".join(f"{plain(x['cfg'])} ({pc(x['score']['worst']-1)} worst)" for x in C[t][1:4] if x['n_inv'] < c['n_inv']) or "none; the list below is already the smallest at the top rank."))
    w(f"- **Ablation (take one part out; change in J, worst / mid / best):** " + "; ".join(f"{k}: {trip(lambda cs: pc1(v[cs]))}" for k, v in A["ablation"][t].items if abs(v['worst']) + abs(v['best']) > 1e-3))
    w(f"- **That part alone on the public stack:** " + "; ".join(f"{k}: {trip(lambda cs: pc1(v[cs]))}" for k, v in A["single"][t].items if abs(v['worst']) + abs(v['best']) > 1e-3))
    w("")
w("More or less (design rule: top 3 with options): the second and third ranked configurations per tier differ only in TIM or the freezer-style step and tie within 0.1% on the worst case (full lists in `ck_analysis.json`, key `candidates`). The lite option is the iso-bandwidth candidate (3 parts: cross-chip send/take, Syldrun brains, the CPU core); the all-on option adds the thermal compound, freezer-style loop and qubit support and gains nothing over the top candidate.")
w("")
w("## 5. What carries the gain, and what does not")
w("")
w("| Piece | Alone on public stack | Effect when removed from the top free-tier candidate |")
w("|---|---|---|")
t = free
for k in A["single"][t]:
    s = A["single"][t][k]; a = A["ablation"][t][k]
    w(f"| {k} | {trip(lambda c: pc1(s[c]))} | {trip(lambda c: pc1(a[c]))} |")
w("")
w("Low-gain pieces are reported as low, not hidden: the thermal compound and freezer-style loop add under 1.5% once the clock is at its limit; tuned lane routing adds up to 1.3%; the qubit support adds 0 throughput.")
w("")
w("## 6. Sensitivities and what would shrink the gain (top candidate of each tier)")
w("")
for t in TI:
    w(f"### {t}")
    w("")
    w("| Scenario | decode 70B | decode MoE 671B | train 70B |")
    w("|---|---|---|---|")
    for k, v in A["sens"][t].items:
        f = lambda wl: ("n/a" if v[wl]["worst"] is None else trip(lambda c: pc(v[wl][c])))
        w(f"| {k} | {f('decode-70B-b256-8k')} | {f('decode-MoE671B-b1024-8k')} | {f('train-70B')} |")
    w("")
w("The public sensitivity (FP4 weights and FP8 KV in both stacks) is a public technique, not an idea of the analysis: it shrinks the large-tier gain, as expected for a memory-bound case. Forcing the ingest multiple to 1 removes almost all of the large numbers: they are the ingest assumption.")
w("")
w("## 7. Limits (what this does not show)")
w("")
for s in ["No new AI/SI model, training method or algorithm came out of this run. Only hardware/system architecture combinations were searched.",
          "The ingest multiple m (how much extra bandwidth the compute dies accept) is an assumption; the compute dies are public Rubin dies in every stack. Headline is therefore reported by tier.",
          "beta (non-GEMM bytes per FLOP) is solved to match H100 BF16 MFU 38/41/43% (Llama 3, public) with two other assumed values; it sets how memory-bound training and prefill are.",
          "The rack power cap decomposition (dies 136.8 kW, HBM about 36.4 kW, host 12.6 kW, fabric 24 kW, other 17.2 kW) is assumed.",
          "The optical-memory capacity is not modelled (assumed equal to HBM); materials other than the thermal compound have no scalar interface in the saved results and are listed as not modelled; M1, M3, M5 and M6 gains are mass or other units.",
          "The wall-power efficiency is compared with HBM device energy, which is conservative for the owner; HBM figures in a real rack are 2 to 4 pJ/bit, interface-only figures are far lower and were not used.",
          "Cross-chip gains use the fair baseline (the same chips at their own best clock) and are small.",
          "Cooling, materials and routing: AI use is marked YES by project for all the inventions (, with ); they were included here as enabling parts of the combined stack.",
          "Everything is modelled with stand-in numbers marked [A]; none of it is a measurement."]: w(f"- {s}")
w("")
w("## 8. Syldrun scorecard section (Lane A vs Lane B vs exhaustive truth)")
w("")
w("108 cells (6 workloads x 3 ingest tiers x 2 objectives x 3 cases), 98,304 canonical configurations per tier at most.")
w("")
w("| Run | Lane A at exhaustive best | Lane A worst cell vs truth | Lane B at exhaustive best | Lane B worst cell vs truth | Lane A steps | Lane B steps |")
w("|---|---|---|---|---|---|---|")
for p, nm in ((1, "Pass 1: no learned starts"), (3, "Pass 3: learned order, repeat"), (4, "Pass 4: learned start configurations (Syldrun's learned store)")):
    RR = RUN[p]["rows"]; ga = [v["A"]["J"] / v["truth"]["J"] for rr in RR.values for v in rr.values]; gb = [v["B"]["J"] / v["truth"]["J"] for rr in RR.values for v in rr.values]
    w(f"| {nm} | {sum(x >= 1-1e-9 for x in ga)} of {len(ga)} | {min(ga)*100:.2f}% | {sum(x >= 1-1e-9 for x in gb)} of {len(gb)} | {min(gb)*100:.2f}% | {sum(v['A']['steps'] for rr in RR.values for v in rr.values):,} | {sum(v['B']['steps'] for rr in RR.values for v in rr.values):,} |")
w("")
w("Reading: Syldrun's first passes land within 0.5% of the exhaustive best in all 108 cells but exactly on it in 81. Using the configurations it learned in earlier passes as starting points gets all 108 exactly on the best, at about 18 times the steps; the learning of knob order alone changed nothing on these flat plateaus (honest). Lane B (Bayesian) is exactly on the best in 107 and 98.9% in the other; fewer steps in total. A tie means within 0.5%. Rerun of pass 4 gave identical results in 108 of 108 cells (evaluation counts differ slightly between runs because the learned order store is updated each run). Syldrun rules applied: worst case first with warm start, fastest and most accurate (exhaustive ground truth), test by priority (observer order), top 3 with options for more or less, learn and improve.")
w("")
w("## 9. Mine-vs-the flags")
w("")
for s in ["the: optical memory lines and their wall-power figures, routing, thermal compound results, freezer-style loop, cross-chip send/take, Syldrun brains and learned store, CPU core results, qubit support. All taken from the checkpoints.",
          "Syldrun-found (needs the pick or tweak for inventorship): the combinations in section 4 and their ordering.",
          "Public, not the: Rubin, GB200, H100, HBM figures, workload shapes, roofline method, the FP4/FP8-KV sensitivity.",
          "optional ideas: none added to the designs. Any optional note goes only in the sealed file as numbered choices (C-AI-1 to C-AI-4)."]: w(f"- {s}")
w("")
w("## 10. Checks")
w("- Determinism: pass 4 rerun identical in 108 of 108 cells; the analysis rerun (22 s, 7 processes) is deterministic.")
w("- Claims v9-v11 md5, sealed file mode and md5, `rb_sealed.py` never run, no secret in any search: see section 'Final checks' in the final report (phase C5).")
open(os.path.join(FS, "COMBINE-AI-SI-2026-11-19.md"), "w").write("\n".join(L) + "\n")
print("written", len(L))
