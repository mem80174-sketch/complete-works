# Cone intake

Whole system: the power and signal entry of a 132 kW, 50 V rack. Metric: loss at the intake and delivered throughput.

## Cone intake for power: loses
- Result: A cone made from the same copper as a straight bar loses 20.0 W at a 4 to 1 taper against 17.1 W. Adding copper lowers loss, but a thicker straight bar with the same copper lowers it more.
- Baseline: Straight copper bar and 97 percent power shelf; the shelf itself loses 4082 W
- Break-even: None for a fixed copper budget
- Left out: Skin effect and connector heating

## Superconducting intake: loses
- Result: Cooling a 0.5 m superconducting intake takes 4663 W to save 86 W of copper loss.
- Baseline: Copper intake
- Break-even: Pays off only beyond about 34 m of run, or with a superconductor that needs no cooling
- Left out: Quench protection and cost

## Cone intake for light: mixed
- Result: A wide cone cannot push more light into a single-mode guide than the guide accepts: a 50 um mouth passes 0.7 percent. A tapered coupler lowers mismatch loss from 1.9 dB toward the edge coupler's level.
- Baseline: Edge coupler at about 0.6 dB
- Break-even: Matches the baseline when built as a long taper
- Left out: The taper curve is a simplified model

## Cone plus indexing release: loses
- Result: A mechanical index at 1 ms per cycle would need 1,000,000,000 bits per cycle to carry 1 Tb/s. For power it adds a contact pair costing 279 W.
- Baseline: Fixed busbar or electronic switch
- Break-even: Useful only for slow reconfiguration
- Left out: Wear and alignment

## Open side with regulator: beats
- Result: Four parallel feeds cut contact loss from 279 to 70 W and bus loss from 114 to 1.8 W. A fuse adds about 139 W on either side.
- Baseline: Single-end busbar feed
- Break-even: Wins whenever the extra connectors cost less than the saved energy
- Left out: Extra connector cost and space


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
