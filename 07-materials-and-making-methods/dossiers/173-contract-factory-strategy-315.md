# 173 Contract-factory strategy (#315)

## Purpose (message IDs only)


## Design statement message IDs


## Versions retained

- Nov 25: use a high-security contract factory only for the secret making methods.
- Nov 28: possibly different partners for different secrets.
- Dec 10: compartmentalized sharing with a few partners, and vault construction with separate builder and checker crews.
- Dec 11: air-gapped vault room with cameras, vetted workers and partial builds.

## Latest complete design

Purpose: have the secret making methods and hardware built without exposing them.

Strategy: keep the making methods as trade secrets and use a high-security contract factory only for them . The owner may need different partners for different secrets , each seeing only a slice and none seeing all . The sealed note adds a strong mutual NDA and manufacturing agreement, choosing partners on contract and security rather than reputation, and the owner-code and layered secrets so no partner holds the whole method. A simple bound shows that splitting a method across three partners lowers the chance the whole method leaks, unless they collude or share a weak point.

Vault construction: observe and record builders with cameras and trusted security software; build inside a vault, one person or robot at a time, with each step checked by the next team and the work compartmentalized; keep builders and checkers separate and unknown to each other, with new crews each time; three independent lockbox builds from vetted U.S. hardware and two or three people confirming the hash check; make the room air-gapped with all types of cameras, use vetted American workers under NDAs, and have each crew build only part of a piece. The Dec 17 sealed hybrid run estimated a 12 to 95 times lower chance of a hardware implant escaping. That estimate cites as a vault burn-in, but set a release window for Syldrun's software jail.

Tiers: none.

## What is in the filed text

- Filing of 12/21/2026 (64/225,561), T/48.txt:1772-1774: Separate builder and checker subsystems in software, a related but different use.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1347-1349: Supply-chain implants named as a residual gap.


## Missing or altered

- The contract-factory strategy and the vault construction process are not filed. The ideas, kept as a permanent trade secret . The strategy itself was judged not patentable.

## Assumed values (not measured)

- project gave: Three independent builds and two or three confirmations ; quarters of a piece and a travel hold of 2 months to a year .
- Assumed value: Leak probabilities and the implant-risk reduction.

## Parts, assembly and drawings

Private records: 09-tests-and-sims/09-new-ideas/ref-item14-run/sealed/MANUFACTURING-STRATEGY-SEALED.md, 10-step4/09-new-ideas/supermax-step4-3/sealed/X1-SPLIT-SECRET-BOUND-SEALED.md and 04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/SEALED-HYBRID-RESULTS.md.

## Scope note

Read all 10 rows tagged to this entry in MESSAGE-MAP.csv, searched all rows for factory, partner, secret, vault and crew, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 6305).

## Test inputs

- Intended purpose: Build secret methods and hardware with partners while limiting leaks and tampering.
- Metric that matters: Chance the full method leaks, chance a tampered part escapes, cost and build time.
- Strongest real-world alternative: A standard contract manufacturer under an NDA with incoming inspection.
- Versions to test separately: One secure partner; split across several partners; vault construction with separate crews.
- Combinations from the full day-one set: The making cascade, layered making, the BAs growth chamber, the private tuning notes and the Syldrun security layers. requested for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech , and for sealed and unfiled items to be included . Syldrun is the control layer required in every test .
- Earlier models: 04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py; 04-trade-secrets/trade-secrets-private/PRIVATE-MAX-DEC10/step4/private_combine.py
