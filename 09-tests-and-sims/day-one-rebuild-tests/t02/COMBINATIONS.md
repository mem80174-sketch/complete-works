# Combinations from the full day-one set

Every dossier in dossiers/ and private/ was screened for a physical bearing on this computing package and rack. Code: common/combinations.py. Raw output: raw/combinations.json.

## Screened in and modeled
- Super cable: removing one 98 percent conversion stage saves up to 2694 W per rack, if the remaining stage is as efficient.
- H-tree superlink: removes path skew, at the cost of longer average paths (7 against 4 grid units).
- Overflow lane: shoulder lanes give 0.20 ticks of delay against 0.17 for low-power idle.
- Three-tier interconnect: copper below about 76 mm and light above, so copper inside the package.
- LightGate: a silicon nitride loop holds light for 0.7 to 2.0 ns before losing half of it.
- Prism face spacer: an air gap behind a glass face lowers the critical angle from 67 to 44 degrees compared with water.
- Tiny seed: a 1300 W/mK spreader has about a third of copper's spreading resistance in a simple estimate.
- Liquid cooling fin block and Chaos cooling paths: a 20 percent better cold plate saves about 19 W of leakage per 1 kW package.
- Hybrid battery and capacitor store: about 6 L of supercapacitors carry the 60 kW peak, where batteries alone would need about 12 kWh.
- Heat-activated split cells: 55 C rack exhaust is far below what oxide-ion cells need.
- Ground versions of the rocket engine, Super battery and New fuel and power mixes as on-site supply: a 60 percent fuel cell needs 220 kW of fuel per rack and rejects 88 kW of heat.
- Four-mode computing and shared memory pool: the optical link wins for pool links longer than about 66 mm.
- Dataplex: 132 kW of 55 C heat per rack is available for reuse.
- Color-coded optical processor core: would need to save 55 W per package to offset the optical link.
- Syldrun control layer: at most 0.38 percent in this model, paying off only under 2.5 W per package.

## Screened out by group
- Other computing hardware (16 entries): Alternative processors, memories or lane encodings. They would replace parts of this package rather than add a measurable term; gel and new-material versions need bench measurements.
- Software, security and AI (15 entries): Software and security layers. They run on the hardware and do not change its link energy, power loss or cooling physics.
- Quantum computers (4 entries): Separate cryogenic or photonic machines, not parts of this rack.
- Consumer devices (5 entries): Products that could host the package, not inputs to it.
- Robots and construction (8 entries): Could build or service a facility; no effect on the tested physics.
- Buildings, water and civil works (24 entries): Site-level systems outside the package and rack.
- Ships and marine (7 entries): No bearing on a computing rack.
- Space (10 entries): Space systems. The engine's cooling channels are represented by the cooling upgrade case.
- Industry and materials (13 entries): Industrial processes and structural materials; no measured property that changes these results.
- Health and other (14 entries): Unrelated applications or catalogs of add-ons for other hosts.
- Private materials and processes: screened in private/COMBINATIONS-PRIVATE.md.
- Civilian nuclear and non-weapon defense items: screened on relevance in the private file.
- Left out entirely: the sealed outline-only defense ideas and weapon-delivery parts, which stay names only.
