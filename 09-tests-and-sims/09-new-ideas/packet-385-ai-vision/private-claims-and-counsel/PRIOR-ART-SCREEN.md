# Prior-art check, #385 change-driven AI vision with required safeguards (MYSTERIUM-VIS-001)

Friday, Dec 11, 2026, about 4 to 5 AM PT (America/Los_Angeles). Generic topic words only; no claim text was searched. **OPENED** = the reference page (Google Patents full record, or the publisher or agency page) was opened and its abstract or text read today. **LISTING** = seen only in a search listing or search summary today and not opened. Not a legal opinion or a full search; counsel to run the formal search. Public material is cited only; nothing public is claimed on its own.

Searches run: "patent video frame selection change detection before multimodal language model token reduction keyframe"; "patent on-device redaction faces license plates before sending video to cloud AI privacy"; "C2PA content credentials provenance specification video"; "patent image token pruning multimodal foundation model motion vectors".

| # | Reference | Status | What it shows | What this packet adds |
|---|---|---|---|---|
| 1 | US 2026/0105745 A1, Machine-learned model for generating an output based on image frames adaptively extracted from a video (filed Oct 14, 2024) | OPENED (Justia full text) | frames extracted at irregular intervals based on video content, fed with a prompt to a multimodal model | CLOSEST on selection. Adds hold-until-change of a held scene representation with refresh timer and criterion set by the control layer, plus the required four-safeguard gate that withholds output unless all are active |
| 2 | US 2026/0064772 A1, Smart frame selection via activity-based ranking and optimization | OPENED (patents-review page, abstract and summary) | frames ranked by motion, scene change, bitrate and metadata; top frames buffered for a video-language model | ranking and buffering, no held representation, no safeguard gate, no plug-in or built-in pair |
| 3 | US 2026/0162278 A1, Image token pruning for multimodal foundation models | OPENED (Google Patents abstract) | patches classified moving or static by motion vectors or optical flow; static tokens pruned | token-level pruning; this packet selects regions before the model and carries unchanged regions from the held representation |
| 4 | US 2024/0012939 A1, Method and system for media redaction at an edge device | OPENED (Google Patents abstract) | faces and plates redacted at the edge before media leaves the device | redaction alone is public; packet makes redaction one of four required, non-disableable gate inputs |
| 5 | EP 3 761 594, Filtering personally identifiable information from vehicle data | LISTING | location-based PII masking before transmission | same as row 4 |
| 6 | US 11,972,015 B2, PII removal based on private area logic | LISTING | local PII rules before cloud upload | same as row 4 |
| 7 | C2PA Content Credentials explainer and technical specification 2.4 to 2.5 (spec.c2pa.org) | OPENED (explainer page) | signed provenance manifests bound to media, including video segments | used only as an example of provenance information (spec 6.6, deepfake safeguard); not claimed |

## Strength (honest)
Change-based or adaptive frame selection for multimodal models (rows 1 to 3), edge redaction (rows 4 to 6) and provenance records (row 7) are each public. What may stay the: the hold-until-change rule tied to a held scene representation that the control layer sets and refreshes, offered as both a plug-in and a built-in form, joined to a safeguard stage whose four safeguards are required structural elements and gate the output (all active or withheld), plus the build chain C0 to C4. Counsel questions 2 and 4 of the Dec 2 cover note (safeguards as claim elements; which parts are novel) stay open and are sharpened by rows 1 and 2, which are recent (2026 publications).

## Section B - Non-Patent Literature (NPL) Prior Art (Rule 16 & 16a)

1. **Gallego, G., Delbruck, T., Orchard, G., Bartolozzi, C., Taba, B., Censi, A., et al. (2022).** "Event-Based Vision: A Survey." *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 44(1), 154-180. DOI: https://doi.org/10.1109/TPAMI.2020.3008413
   - *Overlap:* Asynchronous change-driven event cameras that emit pixel events only on brightness changes to reduce power and bandwidth.
   - *Differentiation:* Does not disclose the faceted multi-eye sentinel wake-up architecture pairing event/change lanes with slow-creep cumulative-sum branches, 60-64 GHz radar fusion, shared scene log, and mandatory potted active-mesh tamper zeroization.
2. **Lichtsteiner, P., Posch, C., & Delbruck, T. (2008).** "A 128x128 120 dB 15 us Latency Asynchronous Temporal Contrast Vision Sensor." *IEEE Journal of Solid-State Circuits*, 43(2), 566-576. DOI: https://doi.org/10.1109/JSSC.2007.914337
   - *Overlap:* Dynamic vision sensor (DVS) pixel-level temporal contrast detection.
   - *Differentiation:* Single-sensor silicon pixel design without faceted multi-eye wake-up tiering, slow-creep anomaly detection, or tamper-zeroizing hardware encapsulation.


---

## Section A - Real Prior-Patent Search (Granted Patents and Published Patent Applications) [items 16 and 16a] - added Dec 18, 2026

Added Fri Dec 18, 2026 (PT), for master filing checklist items 16 and 16a (a real prior-patent search of granted patents and published patent applications, listed separately from non-patent literature). PRIVATE: for project and counsel only; not uploaded with the filing. Every document below was opened on Google Patents on Dec 18, 2026, and its number and title were read from the opened record. The numbers come from the references already cited in this screen; no new numbers were added. Nothing above this section was changed.

| # | Patent / Publication No. | Document Type | Title (as on Google Patents) | Assignee / Applicant | Filing / Publication Dates (Google Patents) | Google Patents Link | Screen Ref. |
|---|---|---|---|---|---|---|---|
| P1 | US20260105745A1 | Published application | Machine-Learned Model for Generating an Output Based on Image Frames Adaptively Extracted from a Video | Google LLC | 2026-04-16 | https://patents.google.com/patent/US20260105745A1/en | row 1 |
| P2 | US20260064772A1 | Published application | Smart frame selection via activity-based ranking and optimization | Nvidia Corp | 2026-03-05 | https://patents.google.com/patent/US20260064772A1/en | row 2 |
| P3 | US20260162278A1 | Published application | Image token pruning for multimodal foundation models | Intel Corp | 2026-06-11 | https://patents.google.com/patent/US20260162278A1/en | row 3 |
| P4 | US20240012939A1 | Published application | Method and system for media redaction at an edge device | Iris R&d Group Inc | 2024-01-11 | https://patents.google.com/patent/US20240012939A1/en | row 4 |
| P5 | EP3761594A1 | Published application | Filtering personally identifiable information from vehicle data | BlackBerry Ltd | 2021-01-06 | https://patents.google.com/patent/EP3761594A1/en | row 5 (screen wrote "EP 3 761 594"; Google Patents record EP3761594A1) |
| P6 | US11972015B2 | Granted patent | Personally identifiable information removal based on private area logic | Ford Global Technologies LLC | 2024-04-30 | https://patents.google.com/patent/US11972015B2/en | row 6 |

Count: 6 patent documents opened and confirmed on Google Patents (1 granted, 5 published applications).

Row 7 of the table above (C2PA Content Credentials explainer and specification) is non-patent literature, not a patent document.
