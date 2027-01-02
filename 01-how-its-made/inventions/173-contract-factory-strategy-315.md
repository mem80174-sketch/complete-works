# Contract-factory strategy (#315)

Organizes outside manufacturing of hardware and processes without disclosing the manufacturing methods.

[All inventions](../../README.md) | [Build guide](../10-trade-secrets-materials-and-making-BUILD-GUIDE.md) | [Full details](../../07-materials-and-making-methods/dossiers/173-contract-factory-strategy-315.md)

## How it works

Purpose: have the secret making methods and hardware built without exposing them.

Strategy: keep the making methods as trade secrets and use a high-security contract factory only for them . Different secrets may go to different partners, each seeing only a slice and none seeing all. The sealed note adds a strong mutual NDA and manufacturing agreement, choosing partners on contract and security rather than reputation, and the owner-code and layered secrets so no partner holds the whole method. A simple bound shows that splitting a method across three partners lowers the chance the whole method leaks, unless they collude or share a weak point.

Vault construction: observe and record builders with cameras and trusted security software; build inside a vault, one person or robot at a time, with each step checked by the next team and the work compartmentalized; keep builders and checkers separate and unknown to each other, with new crews each time; three independent lockbox builds from vetted U.S. hardware and two or three people confirming the hash check; make the room air-gapped with all types of cameras, use vetted American workers under NDAs, and have each crew build only part of a piece. The Dec 17 sealed hybrid run estimated a 12 to 95 times lower chance of a hardware implant escaping. That estimate cites as a vault burn-in, but set a release window for Syldrun's software jail.

Tiers: none.

## Parts, materials and assembly

Private records: [MANUFACTURING-STRATEGY-SEALED.md](../../09-tests-and-sims/09-new-ideas/ref-item14-run/sealed/MANUFACTURING-STRATEGY-SEALED.md), [X1-SPLIT-SECRET-BOUND-SEALED.md](../../10-step4/09-new-ideas/supermax-step4-3/sealed/X1-SPLIT-SECRET-BOUND-SEALED.md) and [SEALED-HYBRID-RESULTS.md](../../04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/SEALED-HYBRID-RESULTS.md).

## Versions, options and tiers

- Nov 25: use a high-security contract factory only for the secret making methods.
- Nov 28: possibly different partners for different secrets.
- Dec 10: compartmentalized sharing with a few partners, and vault construction with separate builder and checker crews.
- Dec 11: air-gapped vault room with cameras, vetted workers and partial builds.

## Specification details

- [Spec 48, lines 1772-1774](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1772-L1774)
- [Spec 60, lines 1347-1349](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1347-L1349)

## Test data

[Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Low-cost conductors (#314)](172-low-cost-conductors-314.md) | [Invention pages](README.md) | [Next: Mobius maps](174-mobius-maps.md)
