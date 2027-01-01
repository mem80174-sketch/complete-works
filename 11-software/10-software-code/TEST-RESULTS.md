# Test results (18 Nov 2026, run)

Private. CPU/numpy stand-ins only; numbers marked (A) are assumptions, not measurements.

## Unit tests (stdlib unittest): `python3 -m unittest discover -s tests -t . -v`

```
Ran 50 tests in 12.651s
OK
```

## Full kit (S7 = all 8 suites x worst/middle/best), seed 1

| Suite | Worst | Middle | Best | Key numbers (worst / middle / best) |
|---|---|---|---|---|
| codes | PASS | PASS | PASS | IDs 20000/2000/300; all 8 codes round-trip |
| rounding | PASS | PASS | PASS | vendor-chain mismatches 0/0/0; exact mismatches 0/0/0; max difference width 143/133/138 bits |
| routing | PASS | PASS | PASS | veins depth 5/4/3; link-failure f 0.04/0.01/0.001; observed 0.9918/0.99975/1.00000 vs analytic 0.9920/0.99960/1.00000; wrong slots 0 |
| checks | PASS | PASS | PASS | single-slot damage missed: 0/0/0 of 60300/12300/2700 trials |
| timing | PASS | PASS | PASS | word-exact with latch+assigned delays: 1.0000 / 1.0000 / 1.0000; without the latch: 0.051 / 0.397 / 0.986 |
| dmz | PASS | PASS | PASS | teeth 64/16/4; all 9/9/9 checks true (wrong code, replay, non-meshing, forgery, one-key all refused) |
| relay | PASS | PASS | PASS | payload 1048579/4096/1 bytes; model latency 7.0/1.5/0.15 ns; model residue per bit 1e-06/1e-12/1e-18 |
| pipeline | PASS | PASS | PASS | list size 20000/2000/260; completion 0.995/1.000/1.000; wrong results 0/0/0; HoldGate held 186/160/155 |

Total: 24/24 suite runs passed.

## Notes
- Pipeline worst case = silent bit flips (p=0.003 per slot) plus the timing model at 3x sigma, 2 retries; bar >= 99% completion (expected give-up about 0.3%). No run ever matched a wrong instruction or produced a wrong result.
- Timing control: 'no latch' shows why the latch matters (word-exact falls to 5% worst / 40% middle). The 'latch without assigned delays' control only fails at the best-case slot time because the stand-in long-path delay (100 ps) exceeds that case's latch window; it is a stand-in number, not a finding.
- Domino and mahjong checks caught 100% of single damaged slots in word or check (stand-in tile rules).
- Relay: takeover before the wipe is refused; previous CUDA buffer ends all zero; DMZ ends empty (software buffers).
- Nothing here was run on Nvidia hardware or a real chip.

## Claims check
Claims v9-v11 md5 sums unchanged after the build (compared with the sums taken before starting):

```
66a68b41822707b683d1d50b45e4b952  09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v9.md
1db53e092f737cdc07fc9c4b201daad5  09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v10.md
bf97ece11552815f8a1fc79c07d5f85e  09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v11.md
```

## Update 18 Nov 2026: to parts added
- `python3 -m unittest discover -s tests -t .`: **69 tests, OK** (13 s). New: overflow (split, grow, by 0 or 1, every code names the non-numbers, divide with float32, policy), shadows (hit rate above the fixed 16 in worst/middle/best skew, timers, sealed link refuses wrong key and damage), layers and policy (the order 5 6 4 1 2 3, quick-dump, rule check), memory and filters (store/load with cloud fallback, cloud holds ciphertext only, arithmetic matches vendor float32, open classes raise TODO(project), filter chain).
- Kit S7: 24/24 pass.
- A bug the tests found and that is fixed: `divide_totaled` and `identity_op` failed on numpy float32 inputs.
- Nothing here ran on Nvidia hardware or a real chip; SealedLink is a stand-in (HMAC stream), not production cryptography; the cloud server is a dict.

## 18 Nov 2026 (–)

`python3 -m unittest discover -s tests -t .` — **88 tests, 0 failures**. All figures in `../09-new-ideas/fresh-sim-2026-11-16/work-allinv-2026-11-18/cards_1069_1079_check.json` are modeled.

## 18 Nov 2026 (–)

`python3 -m unittest discover -s tests -t.` — **105 tests, 0 failures**. New classes: `TestVendorRoundedSplit`, `TestHybridFilterOrder`, `TestCompareNonNumbers`, `TestTempClouds`, `TestSubObserver`, `TestShadowBrain`. Modeled checks: `work-allinv-2026-11-18/card1__check.json`, `card4_nonnumber_check.json`, `card5_temp_clouds_check.json`, `card6_hybrid_order_check.json`, `brains___check.json`; optimal amounts: `work-optimal-2026-11-18/ck/final.json` (verify rerun `verify_final.json`, identical). SealedLink and ShadowBrain crypto are stand-ins, not production cryptography.

## Update 18 Nov 2026 (after to)

```
Ran 136 tests, OK  (python3 -W ignore -m unittest discover -s tests -t . ; every __pycache__ removed first)
24/24 suite runs passed (python3 -m swstack.tool kit --tier S7)
```

Claims v9 to v11 md5 sums unchanged (66a68b41..., 1db53e09..., bf97ece1...).

## 18 Nov 2026 (after closures and persisted learning)
```
Ran 162 tests ... OK   (clean rerun after removing every __pycache__)
```
Kit S4 6/6, S5 12/12, S6 18/18, S7 24/24 suites pass in worst, middle and best. Golden hashes IDENTICAL (with the DMZ shield switched off; the shield changes the wire word so kit worst/middle random outcomes differ by design). Fuzz: 99,000 calls (earlier modules) and 74,000 calls (new modules): 0 unexpected, 0 silently wrong. Claims v9, v10, v11 md5 unchanged. Report: `SOFTWARE-OPTIMAL-AMOUNTS-2026-11-18-REFINED.md/.pdf`.


## Update 26 Nov 2026 (about 1:13–): weekly Syldrun pass 

`python3 -W ignore -m unittest discover -s tests -t .` — **173 tests, 0 failures** (14.420 s; was 162 on 18 Nov). New classes: `TestAskFirstGate` (/ #302), `TestSelfDiag` (#1048 / #133; fault library OPEN, rates needs_sim), `TestParkLevelInterlock` (/ #305 / #1). Kit S7: 24/24 pass. Ask-first 2,000 trials × 3 seeds: 0 unapproved, full undo restores start. Interlocks 5,000 trials × 3 seeds: 0 violations. Claims v9–v11 md5 unchanged (66a68b41..., 1db53e09..., bf97ece1...). Nothing here ran on Nvidia hardware or a real chip. Log: `../syldrun-weekly/LOG-2026-11-26.md`.

## Update 26 Nov 2026: picks #17–#19 applied

`PYTHONDONTWRITEBYTECODE=1 python3 -W ignore -m unittest discover -s tests -t .` — **176 tests, 0 failures** (3 new: token/forged/reused approvals refused; irreversible tier; lower-before-drive and rejoin-needs-park). Kit S7 24/24. Stand-in code only; no hardware.

## Update 29 Nov 2026 : weekly Syldrun pass

`python3 -W ignore -m unittest discover -s tests -t .` (after removing `__pycache__`) — **194 tests, 0 failures** (was 176; 18 new). New: `swstack/failsafe.py` — old/new/both selector , reroute with spares + safe stop , two shutoff paths + stored-energy trip (#175/#176,), own-inventory gate (#240/#245, adopted). Fixed (reproduced first): the ask-first and interlock trial audits now count violations independently of the code they check. Kit S7 24/24. Stand-in code only; no hardware; timing and rates needs_sim. Log: `../syldrun-weekly/LOG-2026-11-29.md`.
