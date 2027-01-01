import json,gen,merge,bundle_d
from docs import md2pdf,TODAY,FEEURL,S
ROOT='/workspace/legal/09-new-ideas/chain-coverage-'
def items(b): B=gen.BUN[b]; return ', '.join(B['keys']+['#'+str(n) for n in B['rows']])
p=f'''# BUNDLING PLAN ()

{TODAY}. As few provisionals as practical, grouped by family. **Nothing filed, sent or paid.** PN-5A–D stay out (export hold). Sealed, military and nuclear items stay out (SEALED-LIST-.md). #320 hurricane stoppers on HOLD.

## Fees (checked live today)
Source: {FEEURL} — USPTO fee schedule, effective Jan 19, 2025 (last revised Nov 1, 2026).
- Provisional filing fee, code 3005, 37 CFR 1.16(d): **$65.00 micro** ($130 small / $325 large)
- Provisional size fee, code 3085, 37 CFR 1.16(s): **$90.00 micro** for each additional 50 sheets over 100 (spec + drawings)

## The packets

| Packet | Docket | Family | Items | Sheets (spec + drawings) | Micro fee |
|---|---|---|---|---|---|
| PN-8A | JX-PPA-030 | rack, path, signal, compute + chain links K1–K7 | {items('A')} | {S['A']['spec']} + {S['A']['draw']} = {S['A']['total']} | $65 |
| PN-8B | JX-PPA-031 | energy, buildings, vehicle, materials | {items('B')} | {S['B']['spec']} + {S['B']['draw']} = {S['B']['total']} | $65 |
| PN-8C | JX-PPA-032 | field platforms (HelioMesh, water tunnels, spider family) | {items('C')} | {S['C']['spec']} + {S['C']['draw']} = {S['C']['total']} | $65 |
| **PN-8BC** | JX-PPA-031 | **PN-8B + PN-8C in one filing** | both lists above | {S['BC']['spec']} + {S['BC']['draw']} = {S['BC']['total']} | $65 |
| PN-8D | JX-PPA-033 | strengthening: rows filed only in general wording | {items('D')} | {S['D']['spec']} + {S['D']['draw']} = {S['D']['total']} | $65 |

## Options (pick one)

| Option | What you file | Filings | Micro total |
|---|---|---|---|
| **1 (recommended)** | PN-8A + PN-8BC + PN-8D | 3 | **$195** |
| 2 | Gaps only: PN-8A + PN-8BC (skip the general-wording strengthening) | 2 | $130 |
| 3 | If the space/export check on PN-8C is not cleared yet: PN-8A + PN-8B + PN-8D now, PN-8C later | 3 now + 1 later | $195 now + $65 later |
| 4 | Everything as one omnibus ({S['A']['total']}+{S['BC']['total']}+{S['D']['total']} = {S['A']['total']+S['BC']['total']+S['D']['total']} sheets → 3 size-fee blocks) | 1 | $65 + 3 × $90 = $335 |
| 5 | Each packet separately (A, B, C, D) | 4 | $260 |

Merging past 100 sheets costs more than a separate $65 filing, so option 1 is the cheapest way to cover every gap and every general-only row. Provisionals have no unity rule; counsel can split them later in the nonprovisional.

## Order of filing
1. PN-8A first (holds the chain links that tie every build together).
2. PN-8BC (or PN-8B, with PN-8C after the export check).
3. PN-8D.
All three can go the same day. Each takes its own filing date; none claims benefit from another.
'''
open(f'{ROOT}/BUNDLING-PLAN-.md','w').write(p); md2pdf(f'{ROOT}/BUNDLING-PLAN-.md')
f='''# FUTURE-LOG rules () — keep the whole chain in the files

Standing rule for every new idea, version, part, combo or improvement from now on, so the full chain (down to just-under-market, equal, and up to the best) stays logged and ready to patent.

## 1. Log it the same turn
Add one line to `CHAIN-LEDGER-.csv` (back up the file first) with:
- **ID**: next free item number (#378, #379 …) for a new item; for a version of an existing item use `#<item>-v<n>`; parts `#<item>-p<n>`; combos `CMB-<items joined by +>`.
- **Plain name** next to the number.
- **The words**: quoted exactly, with tNNNNu and date and time (America/Los_Angeles). Never "no words".
- **Tier**: C (just under / equal to today's market), M (equal / a bit over), P (best). Lesser tiers are kept, never replaced.
- **Chain**: which item it improves (up the chain) or feeds (down the chain).
- **Test**: the sim or test ID that chose it (bench tests never block logging).
- **Filed status**: FILED (app no. + quote), GENERAL (app no. + the general wording), or GAP.
- **Bundle**: next open packet (see 3) or SEALED / HOLD.
- **Public?**: any share link, post or demo, with date (starts a 1-year US clock).
- **optional design choices** go in a separate column, labelled "option (project to accept/reject)".

## 2. Check coverage
Run `work/coverage2.py` against `work/filed-text/` (add the text of every new filing there). Hand-check anything it calls GAP or GENERAL. Background and prior-art sentences don't count as coverage.

## 3. Keep a running packet
Gaps go into the next open packet (next docket after JX-PPA-033; the next "PN-9" family set), built with `work/gen/` in the same style: incorporation by reference of every filed app, the words per section, parts with numerals, drawings, assembly, C/M/P modes, optional claims, claim-review sheet, prior-art check with real fetched references only, filing card. Keep each packet ≤ 100 sheets (size fee starts above 100).

## 4. File on a trigger
File the open packet when any of these happens: before any public post, share link, demo, pitch or sale of the item; when it reaches about 90 sheets; or monthly. Re-check fees on the USPTO fee schedule each time.

## 5. Twelve-month clock
Each provisional expires 12 months after its filing date. Keep a list of every filing date; the nonprovisional (or PCT) must claim them before then.

## 6. Always out
Sealed, military and nuclear items; PN-5; anything on HOLD. Never put claim text into a public web search.
'''
open(f'{ROOT}/FUTURE-LOG-RULES-.md','w').write(f)
