# H-tree superlink retest, written before running
Claimed benefit: linked units share spare power, cooling and capacity, so a shared reserve can be smaller than the sum of separate reserves. Equal-length branches give equal delay, resistance and pressure drop. Alternate branches keep units fed after a break.
Data: Google powerdata-2019, 55 power domains in 8 cells, one month at 5 minute intervals.
Metric: reserve needed to serve the 99.9th percentile load, separate versus shared.
Baseline: a standard shared busway or power oversubscription plane (Google medium voltage power plane, Sakalkar et al. ASPLOS 2020; Microsoft POLCA). The sharing gain is the same for any topology that connects the same units, so the H-tree's own contribution is measured as the cost of carrying the shared load.
Topology cost: at equal conductor volume, loss and worst-to-best voltage drop for H-tree versus a tapered bus.
Reliability: share of units lost per single link failure, H-tree, H-tree with alternate branches, and a standard A/B dual feed.
Pass: at least 10 percent lower cost of delivered shared reserve than the standard shared bus, or equal cost with better reliability.
Validation: if all units have identical loads, sharing saves nothing.
