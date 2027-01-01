# SOURCES-VERIFIED - five flagged primary sources

Run: onward (America/Los_Angeles), project approved. No claim text. Nothing filed, sent or posted.
Labels: [PUBLISHED], [DERIVED], [UNVERIFIED/PAYWALLED]. Local copies are in sources/.

## 1. Conde (2004) LiCl aqueous specific heat capacity - Verified Primary (author report)
Citation of the journal article: Manuel R. Conde, "Properties of aqueous solutions of lithium and calcium chlorides: formulations for use in air conditioning equipment design", International Journal of Thermal Sciences 43(4), 367-382 (April 2004), doi 10.1016/j.ijthermalsci.2003.09.003 [PUBLISHED citation, Crossref record sources/cr_conde.json]. The Elsevier article itself was not opened [UNVERIFIED/PAYWALLED].
Primary copy read: Manuel R. Conde-Petit, M. Conde Engineering, "Aqueous solutions of lithium and calcium chlorides: - Property formulations for use in air conditioning equipment design", cover "M. CONDE ENGINEERING, 2004", 29 PDF pages (printed pages up to 27 / 27). Downloaded from the Internet Archive copy of the author's site:
https://web.archive.org/web/20060317045918id_/http://www.mrc-eng.com/Downloads/Aqueous%20LiCl&CaCl2%20Solution%20Props.pdf
(original URL http://www.mrc-eng.com/Downloads/Aqueous%20LiCl&CaCl2%20Solution%20Props.pdf; PDF created 27 Jan 2006). Local: sources/conde_mrc_2006archive.pdf. A later 2014 re-issue of the same report (studyres.com/doc/14266263) shows the same Table 10 values in its text layer; its direct download was behind a bot check.
Equations (printed page 15 / 27, read from the page image, sources/conde_pdf17-17.png) [PUBLISHED]:
- Cp_sol(T, xi) = Cp_H2O(T) x (1 - f1(xi) x f2(T))
- Cp_H2O(theta) = A + B theta^0.02 + C theta^0.04 + D theta^0.06 + E theta^1.8 + F theta^8, with theta = T / 228 - 1 (T in K)
- f1(xi) = A xi + B xi^2 + C xi^3 for xi <= 0.31 (LiCl; whole range for CaCl2); f1(xi) = D + E xi for larger concentrations
- f2(theta) = F theta^0.02 + G theta^0.04 + H theta^0.06, theta = T / 228 - 1
Table X (printed page 16 / 27, sources/conde_pdf18-18.png), LiCl-H2O [PUBLISHED]: A 1.439 80, B -1.243 17, C -0.120 70, D 0.128 25, E 0.629 34, F 58.522 5, G -105.634 3, H 47.794 8. CaCl2-H2O: 1.637 99, -1.690 02, 1.051 24, 0.0, 0.0, 58.522 5, -105.634 3, 47.794 8.
Water cp parameters (Figure 21 inset, "Modified Sato (1989) Equation") [PUBLISHED]:
- theta <= 0 C: A 830.54602, B -1247.52013, C -68.60350, D 491.27650, E -1.80692, F -137.51511
- theta > 0 C: A 88.7891, B -120.1958, C -16.9264, D 52.4654, E 0.10826, F 0.46988
- Figure 21 caption: "Specific thermal capacity of liquid water for temperatures down to -35 °C."
Valid range: the text states the LiCl branch change at xi = 0.31 and cites LiCl measurements up to 90 C (Ruterjans et al.). No single numeric concentration or temperature validity window for the cp fit is printed in the text read.
Comparison with run_20_and_benchmarks.py lines 41-46: all 8 coefficients identical, delta 0 for each (DELTA-repository-notes). The code's branch rule (w <= 0.31 cubic, else linear) matches the printed rule. The code's f1/f2 names are swapped relative to Conde's labels, which does not change the product.
Side note: the run multiplies by the NIST liquid-water cp (cpw), not by Conde's modified Sato water cp. That is a water-reference choice, not a coefficient error; its size is in DELTA-repository-notes.

## 2. INNIO Jenbacher biogas engine electrical efficiency - Verified Primary
Official datasheets read (local copies in sources/):
- 2025 EN, "JENBACHER TYPE 6", (c) Copyright 2025 INNIO, document IJB-125006-EN (from URL): https://innio.com/images/medias/files/167/ijb_ets_t6_a4_en_2025_screen_ijb-125006-en.pdf
- 2023 US, "JENBACHER TYPE 6", (c) Copyright 2023 INNIO, IJB-123006-EN-US: https://www.jenbacher.com/wp-content/uploads/2025/02/innio_ets_t6_us_en_2023_screen_ijb-123006-en-us.pdf
- 2020 EN, "Jenbacher type 6", (c) Copyright 2020 INNIO, IJB-120006-EN: https://www.kts-eng.com/wp-content/uploads/2021/03/innio_br_t6_2020_a4_en_screen_ijb-120006-en.pdf (distributor-hosted copy of the INNIO sheet)
- 2021 DE, "Jenbacher Baureihe 6", (c) Copyright 2021 INNIO, IJB-121006-DE: https://www.energas-gmbh.de/wp-content/uploads/2019/05/INNIO_BR_T6_Update_A4_DE_2021_Screen.pdf (distributor-hosted copy)
Biogas electrical efficiency eta_el (%), full load, ISO 3046 [PUBLISHED]:
| sheet | NOx class | J612 50 Hz | J612 60 Hz | J616 50 Hz | J616 60 Hz | J620 50 Hz | J620 60 Hz |
|---|---|---|---|---|---|---|---|
| 2025 EN | 500 mg/m3N | 44.6 | 44.3 | 44.8 | 44.5 | 44.8 | 44.5 |
| 2025 EN | 250 mg/m3N | 43.6 | 43.3 | 43.8 | 43.6 | 43.8 | 43.5 |
| 2020 EN | 500 mg/m3N | 43.8 | 43.4 | 44.0 | 43.6 | 44.1 | 43.8 |
| 2020 EN | 250 mg/m3N | 42.9 | 42.5 | 43.1 | 42.8 | 43.2 | 42.9 |
| 2021 DE | 500 mg/m3N | 44.4 | 43.9 | 44.6 | 44.1 | 44.8 | 44.3 |
| 2021 DE | 250 mg/m3N | 42.9 | 42.5 | 42.9 | 42.4 | 43.2 | 42.9 |
| 2023 US (60 Hz only) | 1.0 g/bhp.hr | - | 44.1 | - | 44.3 | - | 44.5 |
| 2023 US (60 Hz only) | 0.5 g/bhp.hr | - | 43.2 | - | 43.3 | - | 43.6 |
2025 J620 biogas outputs: 3,349 kW (50 Hz) and 3,326 kW (60 Hz) [PUBLISHED].
Finding: the Dec 11 note "about 43.2-43.4 % for the Jenbacher J620 (search summary of the 2020 Type 6 datasheet)" mixes rows. On the 2020 sheet, 43.2 % is J620 biogas at 250 mg/m3N, 50 Hz; 43.4 % is J612 biogas at 500 mg/m3N, 60 Hz. The run's best case used eta 0.434, which matches no J620 biogas cell on any of the four sheets (nearest J620 cells: 0.432 on 2020/2021, 0.435 and 0.436 on 2025/2023). Effect on 045 output: DELTA-repository-notes.

## 3. SCHOTT N-BK7 optical glass - Verified Primary
Official datasheet: "Optical Glass Datasheet SCHOTT N-BK7", glass code 517642.251, "As of 01-Dec-2023, subject to change": https://media.schott.com/api/public/content/41e799d0bf874807a0bb8e702fbb75b5?v=54856406 (local sources/schott_nbk7.pdf). Cross-checked with the older SCHOTT sheet "As of 09/19/2007" (https://advancedoptics.com/N-BK7TechnicalDataSheet.pdf, sources/nbk7_2007.pdf) and the SCHOTT shop page https://us.shop.schott.com/advanced-optics/en/Optical-Glass/SCHOTT-N-BK7/c/glass-SCHOTT%20N-BK7%C2%AE.
[PUBLISHED]: nd 1.51680 (587.6 nm); vd 64.17; nF - nC 0.008054; ne 1.51872 (546.1 nm); ve 63.96; nD 1.51673 (589.3 nm).
Internal transmittance at 546 nm: 0.998 per 10 mm, 0.996 per 25 mm [PUBLISHED]. Density rho 2.51 g/cm3 [PUBLISHED, 2007 sheet and refractiveindex.info SCHOTT catalog entry].
Comparison: run used n_bk7 = 1.5168, identical to 1.51680, so uncoated face R 0.0421646 is unchanged. The run's tau10 = 0.998 per 10 mm was labeled [ASSUMED] catalog-typical; it equals the published 546 nm value 0.998. Note: if the relay works near 546 nm, ne 1.51872 applies; face R would be 0.0424137 [DERIVED], a change of +0.000249142 (DELTA-repository-notes).

## 4. Beris et al. (1985) - Partial
Citation: A. N. Beris, J. A. Tsamopoulos, R. C. Armstrong, R. A. Brown, "Creeping motion of a sphere through a Bingham plastic", Journal of Fluid Mechanics 158, 219-244 (September 1985), doi 10.1017/S0022112085002622 [PUBLISHED citation, Crossref sources/cr_beris.json].
Primary text reached: the publisher abstract on Cambridge Core, https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/creeping-motion-of-a-sphere-through-a-bingham-plastic/58DA7E990C0D389D714EC311337CB0E0 (local sources/cambridge_beris.html). It states [PUBLISHED]: "... depending on the dimensionless value of the critical yield stress Yg below which the material acts as a solid. ... The sphere will fall only when Yg is below 0.143". The abstract does not print the definition of Yg.
Full text: Unpaywall reports is_oa false, closed; Semantic Scholar openAccessPdf CLOSED. ResearchGate timed out. So the definition inside the 1985 paper is [UNVERIFIED/PAYWALLED].
Secondary open copy: A. Kashani, J. L. Provis, B. B. G. van Deventer, G. G. Qiao, J. S. J. van Deventer, "Time-resolved yield stress measurement of evolving materials using a creeping sphere", Rheologica Acta 54(5), 365-376 (2015), doi 10.1007/s00397-015-0839-x, accepted version at https://eprints.whiterose.ac.uk/id/eprint/86459/1/Kashani%20et%20al.%20Rheol%20Acta%202015%20for%20White%20Rose%20Repository.pdf (local sources/kashani2015.pdf). Eq. 2 there: Yg = 2 tau_y pi R^2 / F, with critical Yg = 0.143 attributed to Beris et al. 1985 [PUBLISHED, secondary].
Result: critical 0.143 now confirmed from the primary abstract; definition still rests on the 2015 restatement. No Dec 11 number changes (needed yield stress coefficient 0.0953333 R delta-rho g).

## 5. Fong and Glover (1984) steel spacing - Paywalled, no open equivalent with spacing values found
Citation: H. S. Fong and S. G. Glover, "Grain boundary Widmanstatten ferrite spacings in 0.2 pct C steel", Metallurgical Transactions A 15(9), 1643-1651, September 1984, doi 10.1007/BF02666348 [PUBLISHED citation, Crossref sources/cr_fong.json].
Access: Unpaywall is_oa false; Semantic Scholar CLOSED. Publisher abstract (Springer preview, https://link.springer.com/article/10.1007/BF02666348) [PUBLISHED]: "The frequency of occurrence of various spacings at which ferrite secondary sideplates form along their allotriomorphic bases, as seen on a surface of polish in a pure 0.2 pct C steel transformed at 721, 731, 741, and 752 °C, has been experimentally determined. By a statistical analysis it was possible to deduce the range and frequency distribution of the actual spacings between the sideplates. The results are consistent with the Townsend and Kirkaldy theory of sideplate spacings based on the Mullins and Sekerka interfacial stability model." The abstract gives temperatures but no spacing values. Spacing values remain [UNVERIFIED/PAYWALLED].
Open candidates checked, none reprints the Fong-Glover spacing values:
- Bhadeshia, "Critical assessment: diffusion-controlled growth of ferrite plates in plain-carbon steels" (open PDF, https://www.phase-trans.msm.cam.ac.uk/2002/Widmanstatten.pdf): cites Townsend and Kirkaldy 1968, no Fong-Glover spacing numbers.
- Bhadeshia, "Widmanstatten ferrite" chapter text (https://ebrary.net/200492/engineering/widmanstatten_ferrite): cites Fong and Glover 1982 for sideplate angles, not spacings.
- Cao, Wu, Zhang, Zhang, "Three-Dimensional Morphology and Analysis of Widmanstatten Sideplates Ferrite", Metals 12(3), 523 (2022), doi 10.3390/met12030523, open access (https://www.mdpi.com/2075-4701/12/3/523): EH40 steel cooled at 7 °C/s; sideplate adhesion-surface length measured 6.75 µm, perpendicular height calculated 6.15 µm; second value 7.05 µm [PUBLISHED]. These are sideplate sizes, not sideplate spacings, and were already on file as S16.
Best route to the numbers: a library or publisher copy of Metall. Trans. A 15(9) 1643-1651. The 382 steel-spacing gap stays open; no spacing number was added.

## Leftovers to watch
- Conde: branch continuity at xi = 0.31: cubic 0.3232735893 vs linear 0.3233454, gap 0.0000718107 [DERIVED]. Small, but not exactly continuous.
- Jenbacher: biogas basis on the product page is 65 % CH4 / 35 % CO2; efficiency depends on gas composition, so a food-waste biogas with a different CH4 share may differ.
- N-BK7: wavelength choice (nd vs ne) matters only for uncoated faces.
