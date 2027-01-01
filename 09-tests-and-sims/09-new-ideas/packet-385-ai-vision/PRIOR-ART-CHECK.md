# Prior-Art and Prior-Patent Check - MYSTERIUM-VIS-001

Docket: `MYSTERIUM-VIS-001` (change-driven AI vision with required safeguards).
Initial screen: Friday, Dec 11, 2026 (PT). Section A prior-patent verification and Section B NPL separation updated: Friday, Dec 18, 2026 (PT).
**PRIVATE: for project and patent counsel only. Do NOT upload to USPTO Patent Center.**

Not a legal opinion or a formal patentability search; counsel to run a formal search. Public material is cited only; nothing public is claimed on its own.

## Section A - Real Prior-Patent Search (Granted Patents and Published Patent Applications)

Every patent document below was opened on Google Patents on Dec 18, 2026, and its publication/patent number and title were confirmed directly from the Google Patents record.

| # | Patent / Publication No. | Document Type | Title (as on Google Patents) | Assignee / Applicant | Publication / Grant Date | Google Patents Link | Relevance & Differentiation |
|---|---|---|---|---|---|---|---|
| P1 | US20260105745A1 | Published application | Machine-Learned Model for Generating an Output Based on Image Frames Adaptively Extracted from a Video | Google LLC | 2026-04-16 | https://patents.google.com/patent/US20260105745A1/en | Closest on frame selection (irregular intervals fed to multimodal model). MYSTERIUM-VIS-001 adds hold-until-change of a held scene representation with control-layer refresh criterion plus the required four-safeguard output gate. |
| P2 | US20260064772A1 | Published application | Smart frame selection via activity-based ranking and optimization | Nvidia Corp | 2026-03-05 | https://patents.google.com/patent/US20260064772A1/en | Ranks and buffers frames by motion/scene change for a video-language model. No held scene representation, no required four-safeguard gate, no plug-in/built-in pair. |
| P3 | US20260162278A1 | Published application | Image token pruning for multimodal foundation models | Intel Corp | 2026-06-11 | https://patents.google.com/patent/US20260162278A1/en | Token-level pruning of static patches via motion vectors/optical flow. MYSTERIUM-VIS-001 selects regions before the model and carries unchanged regions from the held scene representation. |
| P4 | US20240012939A1 | Published application | Method and system for media redaction at an edge device | Iris R&d Group Inc | 2024-01-11 | https://patents.google.com/patent/US20240012939A1/en | Redacts faces and license plates at the edge before upload. MYSTERIUM-VIS-001 makes redaction one of four required, non-disableable gate inputs controlling output release. |
| P5 | EP3761594A1 | Published application | Filtering personally identifiable information from vehicle data | BlackBerry Ltd | 2021-01-06 | https://patents.google.com/patent/EP3761594A1/en | Location-based PII masking before transmission. Same differentiation as P4 (required four-safeguard structural gate). |
| P6 | US11972015B2 | Granted patent | Personally identifiable information removal based on private area logic | Ford Global Technologies LLC | 2024-04-30 | https://patents.google.com/patent/US11972015B2/en | Local PII removal rules before cloud upload. Same differentiation as P4 (required four-safeguard structural gate). |

**Prior-Patent Count:** 6 patent documents opened and verified on Google Patents (1 granted patent, 5 published applications).

## Section B - Non-Patent Literature (NPL) Prior Art

1. **C2PA Content Credentials Explainer and Technical Specification v2.4-2.5** (`https://spec.c2pa.org/`).
   - *Overlap:* Signed provenance manifests bound to media, including video segments.
   - *Differentiation:* Cited only as an example provenance format for the anti-deepfake safeguard (spec 6.6); not claimed on its own.
2. **Gallego, G., Delbruck, T., Orchard, G., Bartolozzi, C., Taba, B., Censi, A., et al. (2022).** "Event-Based Vision: A Survey." *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 44(1), 154-180. DOI: https://doi.org/10.1109/TPAMI.2020.3008413
   - *Overlap:* Asynchronous change-driven event cameras that emit pixel events only on brightness changes to reduce power and bandwidth.
   - *Differentiation:* Does not disclose the held scene representation with control-layer change gating, four-safeguard structural output gate, or mandatory potted active-mesh tamper zeroization.
3. **Lichtsteiner, P., Posch, C., & Delbruck, T. (2008).** "A 128x128 120 dB 15 us Latency Asynchronous Temporal Contrast Vision Sensor." *IEEE Journal of Solid-State Circuits*, 43(2), 566-576. DOI: https://doi.org/10.1109/JSSC.2007.914337
   - *Overlap:* Dynamic vision sensor (DVS) pixel-level temporal contrast detection.
   - *Differentiation:* Single-sensor silicon pixel design without held scene representation, required four-safeguard gate, or tamper-zeroizing hardware encapsulation.

## Strength Assessment (Honest)
Change-based or adaptive frame selection for multimodal models (P1-P3), edge redaction (P4-P6), and provenance records (NPL 1) are each public. What may remain distinct is the hold-until-change rule tied to a held scene representation that the control layer sets and refreshes, offered in both plug-in and built-in forms, joined to a safeguard stage whose four safeguards (privacy, non-military-use, anti-deepfake, limited-surveillance) are required structural elements that gate output (all active or withheld), plus the C0-C4 build chain and tamper-protection encapsulation. Counsel questions 2 and 4 of the Dec 2 cover note remain open and are sharpened by P1 and P2 (2026 publications).
