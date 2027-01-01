# PRIVATE FULL SECURITY-STACK AUDIT BENCHMARK (first-order modeled)

Modeled, not measured. Baseline = after temp-cloud + staged-commit undo. No 100.000% claim.

| case | overall | filed-mechanisms-only overall | full stack incl. sealed overall | write | filed-only write | full-stack write |
|---|---|---|---|---|---|---|
| worst | 99.84975% | 99.918575% | 99.952213% | 99.88475% | 99.937325% | 99.963963% |
| middle | 99.94894% | 99.979668% | 99.989423% | 99.95974% | 99.983508% | 99.991643% |
| best | 99.98691% | 99.996466% | 99.998349% | 99.98891% | 99.996906% | 99.998589% |

## Filed mechanisms only: residual by class (absolute probability)
- worst: {'stolen_key_write': 5.375e-05, 'readonly_exposure': 0.0001875, 'irreversible_external': 5.5e-05, 'supply_chain_implant': 0.000195, 'side_channel_openings': 0.000173, 'temp_escape': 0.00015} | overall residual 0.00081425
- middle: {'stolen_key_write': 6.916e-06, 'readonly_exposure': 3.84e-05, 'irreversible_external': 8.48e-06, 'supply_chain_implant': 6.36e-05, 'side_channel_openings': 5.752e-05, 'temp_escape': 2.84e-05} | overall residual 0.00020332
- best: {'stolen_key_write': 5.72e-07, 'readonly_exposure': 4.4e-06, 'irreversible_external': 5.84e-07, 'supply_chain_implant': 1.3e-05, 'side_channel_openings': 1.288e-05, 'temp_escape': 3.9e-06} | overall residual 3.5336e-05

## Full stack including sealed/private: residual by class (absolute probability)
- worst: {'stolen_key_write': 3.6875e-05, 'readonly_exposure': 0.0001175, 'irreversible_external': 3.25e-05, 'supply_chain_implant': 0.000105, 'side_channel_openings': 0.000116, 'temp_escape': 7e-05} | overall residual 0.00047788
- middle: {'stolen_key_write': 5.296e-06, 'readonly_exposure': 2.22e-05, 'irreversible_external': 4.88e-06, 'supply_chain_implant': 2.76e-05, 'side_channel_openings': 3.4192e-05, 'temp_escape': 1.16e-05} | overall residual 0.00010577
- best: {'stolen_key_write': 5.27e-07, 'readonly_exposure': 2.4e-06, 'irreversible_external': 3.44e-07, 'supply_chain_implant': 4.84e-06, 'side_channel_openings': 6.896e-06, 'temp_escape': 1.5e-06} | overall residual 1.6507e-05

## Assumptions
- remaining fraction, filed only: {'worst': {'stolen_key_write': 0.3, 'readonly_exposure': 0.45, 'irreversible_external': 0.3, 'supply_chain_implant': 0.55, 'side_channel_openings': 0.7, 'temp_escape': 0.35}, 'middle': {'stolen_key_write': 0.18, 'readonly_exposure': 0.3, 'irreversible_external': 0.18, 'supply_chain_implant': 0.4, 'side_channel_openings': 0.55, 'temp_escape': 0.22}, 'best': {'stolen_key_write': 0.08, 'readonly_exposure': 0.18, 'irreversible_external': 0.08, 'supply_chain_implant': 0.25, 'side_channel_openings': 0.4, 'temp_escape': 0.12}}
- remaining fraction, full stack: {'worst': {'stolen_key_write': 0.15, 'readonly_exposure': 0.25, 'irreversible_external': 0.15, 'supply_chain_implant': 0.25, 'side_channel_openings': 0.4, 'temp_escape': 0.15}, 'middle': {'stolen_key_write': 0.08, 'readonly_exposure': 0.15, 'irreversible_external': 0.08, 'supply_chain_implant': 0.15, 'side_channel_openings': 0.28, 'temp_escape': 0.08}, 'best': {'stolen_key_write': 0.03, 'readonly_exposure': 0.08, 'irreversible_external': 0.03, 'supply_chain_implant': 0.08, 'side_channel_openings': 0.18, 'temp_escape': 0.04}}
- physics/information floor (absolute): {'worst': {'stolen_key_write': 2e-05, 'readonly_exposure': 3e-05, 'irreversible_external': 1e-05, 'supply_chain_implant': 3e-05, 'side_channel_openings': 4e-05, 'temp_escape': 1e-05}, 'middle': {'stolen_key_write': 4e-06, 'readonly_exposure': 6e-06, 'irreversible_external': 2e-06, 'supply_chain_implant': 6e-06, 'side_channel_openings': 1e-05, 'temp_escape': 2e-06}, 'best': {'stolen_key_write': 5e-07, 'readonly_exposure': 8e-07, 'irreversible_external': 2e-07, 'supply_chain_implant': 1e-06, 'side_channel_openings': 2e-06, 'temp_escape': 3e-07}}
- Remaining fractions and floors are ASSUMED first-order judgments, not measurements. Sealed/private credit is private only and is not for Bundle 10.
