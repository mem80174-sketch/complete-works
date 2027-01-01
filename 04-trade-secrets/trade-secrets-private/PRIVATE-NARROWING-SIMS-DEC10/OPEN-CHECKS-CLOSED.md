CONFIDENTIAL - TRADE SECRET OF the project

# THREE OPEN CHECKS FROM PRIVATE-DEEP-DEC10 - CLOSED OR UPDATED

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. No over-unity. Defensive protection only: zero weapon, blast or nuclear-yield numbers. No property of any of the unbuilt recipes is used or invented; the materials enter only as swept unknowns, and outputs are target windows. Code: sims/narrowing_sims.py; every number below is in sims/NARROWING_SIMS.json.

## Check 1. NIJ 0101.07 44 mm backface limit - verified in the primary source
- Source opened tonight: NIJ Standard 0101.07, Ballistic Resistance of Body Armor, ojp.gov/pdffiles1/nij/307346.pdf (text extracted from the PDF).
- [PUBLISHED] Sec 6.1.3.1: "Each individual BFD measurement (BFDi) <= 44.0 mm" or "(44.0 mm <= BFDi <= 50.0 mm) and (BFDave + k1*s <= 44.0 mm)". Sec 6.1.3.1.1: "A BFDi measurement greater than 50.0 mm shall be considered a failure." App. C: when any BFD exceeds 44.0 mm there must be 95% confidence that 80% of all BFD depths are 44.0 mm or less.
- Correction to our earlier file: the PDF cover is dated OCTOBER 2023 (earlier note said November 2023, from the NIJ web page / secondary summary), with Addendum 1 dated November 12, 2024. Both dates are kept.
- Also verified: tumble-conditioned soft armor BFD is recorded with no pass/fail limit (sec 6.1.4); clay drop check 19.0 mm +/- 3.0 mm (App. B).
- Threat table checked in the primary NIJ 0123.00 PDF (ojp.gov/pdffiles1/nij/307347.pdf): RF1 M80 147 grain 2780 ft/s (847 m/s); RF3 M2 AP 165.7 grain 2880 ft/s (878 m/s).

## Check 2. IBM 2025 malicious insider cost - verified in the primary source
- Source opened tonight: IBM Cost of a Data Breach Report 2025, ibm.com/downloads/documents/us-en/131cf87b20b31c91 (free download, no paywall hit).
- [PUBLISHED] Key findings: "USD 4.92M - Average cost of malicious insider attacks"; "malicious insider attacks resulted in the highest average breach costs among initial threat vectors: USD 4.92 million. Third-party vendor and supply chain compromise followed closely at USD 4.91 million." Figure 9 bars: malicious insider 4.92, third-party vendor and supply chain compromise 4.91, phishing 4.80, stolen credentials 4.67, insider error 3.62 (USD millions).
- [PUBLISHED] Global average 4.44 million USD confirmed in the same PDF.
- Leftover to watch: one body sentence in the report reads "second costliest (USD 4.91 million) after malicious insider threats (USD 4.91 million)" - an internal typo in IBM's text; key findings and Figure 9 both say 4.92. We use 4.92 and note the typo.
- Also from the PDF: phishing replaced stolen credentials as the most common initial vector in IBM's data (16%), and supply chain compromise was second most prevalent (15%). This is IBM's sample; Verizon DBIR 2025's 22% credential abuse stays as its own figure.

## Check 3. Syldrun correlated-failure (shared weak point) model [MODELED]
Model: the same five attack classes, coverage weights and 0.5 detect chance as PRIVATE-DEEP-DEC10 [ASSUMED]; 3 or 5 extra full-coverage layers at 0.5 detect [ASSUMED]. Two shared-weak-point models:
- Beta-factor (common-shock) model from reliability engineering (IEC 61508 style): with chance rho the layers fail together, so residual = rho x (best single layer miss) + (1 - rho) x (product of misses). This is the harsh case.
- Gaussian-copula Monte Carlo, 200000 draws, seed 41: every pair of layers has correlation rho. This is the softer case.

Residual miss (beta-factor / copula), worst class C3 supply-chain / firmware / side-channel:

| Inter-layer rho | today's layers | +3 layers | +5 layers |
|---|---|---|---|
| 0.0 independent | 0.177979 / 0.17531 | 0.0222473 / 0.022075 | 0.00556183 / 0.005475 |
| 0.1 | 0.235181 / 0.222125 | 0.0700226 / 0.049445 | 0.0550056 / 0.02098 |
| 0.2 | 0.292383 / 0.267245 | 0.117798 / 0.08135 | 0.104449 / 0.04365 |
| 0.3 | 0.349585 / 0.31145 | 0.165573 / 0.117285 | 0.153893 / 0.07267 |
| 0.5 | 0.463989 / 0.39986 | 0.261124 / 0.196055 | 0.252781 / 0.143575 |
| 0.7 | 0.578394 / 0.492805 | 0.356674 / 0.284915 | 0.351669 / 0.23295 |
| 0.9 | 0.692798 / 0.612325 | 0.452225 / 0.392895 | 0.450556 / 0.354305 |

Other classes with +5 layers, rho 0.0 -> 0.3 (beta / copula): C1 0.00208569 / 0.002115 -> 0.15146 / 0.05673; C2 0.00312853 / 0.00329 -> 0.15219 / 0.065955; C4 0.00208569 / 0.002165 -> 0.15146 / 0.05705; C5 0.000926971 / 0.00092 -> 0.150649 / 0.042895.

What this means for the 3 to 5 layers:
- Just 10% shared weak point makes 5 extra layers 9.889838x worse (beta) or 3.831963x worse (copula) on C3 than truly independent layers.
- 5 layers sharing rho 0.3 (0.153893 / 0.07267) do worse than 3 layers that are truly independent (0.0222473 / 0.022075): independence beats count.
- In the beta model every class bottoms out near rho x 0.5 (the best single layer's miss), so with shared roots no number of layers gets below that floor. Design rule for the new layers: different trust roots (separate hardware, separate keys, separate timing source, separate supervisor) matter more than adding a sixth layer.
- Pointers only, not catch rates; Syldrun has never been red-teamed.
