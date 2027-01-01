# Inner and outer earth detector network (candidate 057, master #409)

Run: super combine Dec 10, 2026 (PT). Placeholder claim directions only; no final claim text.

## Improvements from this run
- Power: 1.0 / 2.3607 / 2.4709 sensor duty supported by leftover vibration vs a linear catcher (DERIVED from MODELED (reuses DCX5 / CH3-CATCH))
- Signal: 0.707107 / 0.316228 / 0.1 noise amplitude left after damping (DERIVED (reuses CH3-DAMP))
- Location: 1.0 / 0.5 / 0.25 relative location scatter vs 4 stations (DERIVED (location scatter ~ 1/sqrt(N) for N stations, N 4 / 16 / 64; 4 is the minimum for a 3-D fix, PUBLISHED practice))
- Surge to reuse loop: 0.7 / 0.85 / 0.95 share of a surge returned to the reuse loop or held (DERIVED, recapture rule; converter efficiency ASSUMED)

## Cross-ties
- DC buried halls (host)
- 053 CH3 catchers
- 046 pipe sensing
- F7 ear maps
- 

## Overlap with filed applications
- PPA-19 work units as described there; DC docket host.

## Sealed-term scan of packet text
- 0 hits

## Leftovers to watch, rechecked (exact gaps kept)
- none carried for this packet

## Two versions and build chain
- Today version (existing equipment) and Version B (the units, worded only as in filed PPA-19) both required; build chain: stage 1 today parts, stage 2 upgraded parts, stage 3 the units. Already present in the packet spec except where noted in Improvements.

## Verdict
- BUILD packet 057 (draft in packets-draft/057-earth-detectors/); run supports it as its own field
