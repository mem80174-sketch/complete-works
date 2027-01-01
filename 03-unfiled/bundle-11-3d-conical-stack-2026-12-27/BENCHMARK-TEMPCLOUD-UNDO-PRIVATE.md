# PRIVATE TEMP-CLOUD INGRESS + STAGED-COMMIT UNDO BENCHMARK (first-order modeled)

Modeled, not measured. Before = Loop 6/8 containment. No 100.000% claim.

## worst
- write/corruption containment: before 99.8% (residual 0.002) -> after 99.88475% (residual 0.001152)
- overall containment: before 99.75% (residual 0.0025) -> after 99.84975% (residual 0.001502)
- residual before split: {'stolen_key_write': 0.001125, 'readonly_exposure': 0.0005, 'irreversible_external': 0.000375, 'supply_chain_implant': 0.0003, 'side_channel_openings': 0.0002}
- residual after split: {'stolen_key_write': 0.0001125, 'readonly_exposure': 0.00035, 'irreversible_external': 0.00015, 'supply_chain_implant': 0.0003, 'side_channel_openings': 0.00019} + temp escape 0.0004

## middle
- write/corruption containment: before 99.904% (residual 0.00096) -> after 99.95974% (residual 0.0004026)
- overall containment: before 99.88% (residual 0.0012) -> after 99.94894% (residual 0.0005106)
- residual before split: {'stolen_key_write': 0.00054, 'readonly_exposure': 0.00024, 'irreversible_external': 0.00018, 'supply_chain_implant': 0.000144, 'side_channel_openings': 9.6e-05}
- residual after split: {'stolen_key_write': 1.62e-05, 'readonly_exposure': 0.000108, 'irreversible_external': 3.6e-05, 'supply_chain_implant': 0.000144, 'side_channel_openings': 8.64e-05} + temp escape 0.00012

## best
- write/corruption containment: before 99.968% (residual 0.00032) -> after 99.98891% (residual 0.0001109)
- overall containment: before 99.96% (residual 0.0004) -> after 99.98691% (residual 0.0001309)
- residual before split: {'stolen_key_write': 0.00018, 'readonly_exposure': 8e-05, 'irreversible_external': 6e-05, 'supply_chain_implant': 4.8e-05, 'side_channel_openings': 3.2e-05}
- residual after split: {'stolen_key_write': 9e-07, 'readonly_exposure': 2e-05, 'irreversible_external': 4.8e-06, 'supply_chain_implant': 4.8e-05, 'side_channel_openings': 2.72e-05} + temp escape 3e-05

## Loops
- Loop 8 (end): mean composite 99.8768% | marginal -% | containment {'worst': 99.75, 'middle': 99.88, 'best': 99.96}
- Loop 9: + ephemeral Temp ingress isolation: mean composite 99.8845% | marginal 0.0077% | containment {'worst': 99.779375, 'middle': 99.90799, 'best': 99.971715}
- Loop 10: + staged commit, atomic undo, key revocation: mean composite 99.8986% | marginal 0.0141% | containment {'worst': 99.84975, 'middle': 99.94894, 'best': 99.98691}
- Loop 11: refinement pass: mean composite 99.8986% | marginal 0.0% | containment {'worst': 99.84975, 'middle': 99.94894, 'best': 99.98691}
runtime_s 0.0
