# Tamper-protected potted cores, written before running
Feature tested: potted core with a bare heat window and a two-layer tamper mesh that erases keys.
Baseline: commercial FIPS 140-3 level 3 or 4 tamper-responsive module using the same kind of security manager and mesh, and a conventional unpotted heat sink path.
Metric: added thermal resistance of the heat path and key erase time.
Pass: lower added thermal resistance than a commercial module that also exposes the heat face, or faster erase than the commercial security manager it uses.