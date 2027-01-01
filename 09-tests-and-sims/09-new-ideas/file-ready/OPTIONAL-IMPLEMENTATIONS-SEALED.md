# OPTIONAL-IMPLEMENTATIONS- (SEALED: mine, not the)

Tuesday, December 1, 2026 (PT). These are my build details or analysis choices made while getting PN-9B (#378) and PN-9C (#379 exhaust lane) file-ready. They are not the words. Rows marked IN SPEC are standard build details placed in the spec so the item can be made. Each is flagged on the claim-review sheet where it touches a claim, so the owner can Change or Drop it. Rows marked SEALED are not in any spec.

| ID | Option | Where | Status |
|---|---|---|---|
| OI--1 | Show path A at both DDR5-5600 and DDR5-8000 link rates (public speed grades; 8000 is Micron's launch rate) | PN-9B 6.2 and 6.6 (sim figures only) | IN SPEC as analysis, not claimed |
| OI--2 | Apply the control-layer duty to the dynamic parts (towers + interface) only; register driver counted as static | sim method (s1_maximprove.py) | analysis only |
| OI--3 | Thermal pad + aluminium / copper heat spreader over the towers, with a height check against the stick outline | PN-9B 6.2, claim 6 | IN SPEC; flagged on claim 6 |
| OI--4 | Damper 9419, plus a rule that the P lane stays off and the heat falls back to the C / M lanes when the exhaust is below the ceramic's conducting range | PN-9C 6.1, 6.2, claim 12 | IN SPEC; flagged on claim 12 |
| OI--5 | Public default materials: Bi2Te3 / skutterudite / half-Heusler / SiGe by temperature; YSZ, doped ceria, BaZr/CeO3 proton ceramics; ferritic steel interconnect; glass-ceramic seal; tape-cast and sinter steps | PN-9C 6.1, 6.2, 6.6 | IN SPEC, as enablement only; tests choose |
| OI--6 | Example reactant pair (a metal and its oxide in a hydrogen / steam atmosphere, as in public US 5,492,777 and solid-oxide iron-air cells) | PN-9C 6.2 | IN SPEC as a public example only |
| OI--7 | Numeric temperature thresholds for the heat router (for example P above about 500 C, M at 150-500 C, C below) | — | SEALED |
| OI--8 | Named public parts for the bridge / controller (DDR5 PHY IP, a DDR5 register driver, a CXL 2.0 / 3.x controller) and board stack-up | — | SEALED (adds to OI-M5 to OI-M7 in OPTIONAL-IMPLEMENTATIONS-.md) |
| OI--9 | Electrolysis-for-storage at power sites using a Bloom-class cell's own exhaust (same as OI-H7 of) | — | SEALED; also touches held #319 |

Nothing here was filed, sent or posted.
