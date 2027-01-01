# Index — Public watts briefing card (/)

PRIVATE teaching / reference card for the project. NOT A FILING. Not a leftover max card. Sealed energy-door card stays hint-free.

## Files

- Card image (deliver this): (1080 × 7543 px, portrait, large high-contrast type)
- This index:
- Generator:
- Text twin:
- Downloaded public photo assets:

Requested at (21 Nov 2026, America/Los_Angeles): larger font, importance marked by numbers, pictures of the things. Color-priority rule: green = most important / start, grading to red = least.

## Importance ranking on the card (1 = start)

1. Outside supply vs inside efficiency (green, start). Campus: outside supply is the bigger lever for raw megawatts. Product: inside efficiency is the bigger “best in the world” lever, but the product still needs a real power feed.
2. Compute — more work per watt (accelerators + Green500).
3. Cooling density — so the watts can actually be used.
4. Interconnect — joules per bit (co-packaged optics vs pluggables).
5. Power supplies and delivery (80 PLUS Titanium / HVDC).
6. Data-center PUE — facility overhead (least on this product-first card).

## Photo credits (example photos only — never read a number off a photo)

- Box 1: Solar plant and high-voltage substation near Keetmanshoop, Wikimedia Commons, Hp.Baumeler, 2017. Example of outside power, not a claim about that plant’s watts.
- Box 2: NVIDIA H100 accelerator, Wikimedia Commons, Geekerwan, CC BY, 2023. Specs are from official product pages, not from the photo. The Green500 #1 system (KAIROS) is named in the text; that photo is not KAIROS.
- Box 3: Asperitas AIC24 immersion system, Wikimedia Commons. Density numbers in the box are Asperitas / OCP published figures.
- Box 4: Example pluggable optical transceiver, Wikimedia Commons, Dmitry Nosachev, plus a labeled co-packaged-optics diagram (not a product photo). The pluggable is not an Intel OCI chiplet. Do not read specs off the module label.
- Box 5: Example computer power supply, Wikimedia Commons, Danrok, CC BY-SA. A 600 W example photo — not an 80 PLUS Titanium rating, and not a world-best watt number.
- Box 6: Example data-center aisle, Wikimedia Commons, “Network Aisle Front.” Not a Google or Meta hall.

## Cited public figures (sources and dates)

- Google fleet PUE: 2025 fleet-wide average 1.09; 2026 Q1 quarterly fleet 1.08, trailing-twelve-month 1.09; some campuses as low as 1.04 TTM (Lancaster, Ohio). Sources: https://www.datacenters.google/efficiency and the Google 2026 Environmental Report. Google also cites the Uptime Institute 2025 Global Data Center Survey average PUE 1.54.
- Meta 2024 annual PUE 1.08: Meta 2025 Sustainability Report / Environmental Data Index.
- Green500 November 2026 (https://www.top500.org): #1 KAIROS, CALMIP / University of Toulouse–CNRS, BullSequana XH3000 + NVIDIA GH200, 73.282 GFLOPS/W, 3.05 PFLOPS at 46 kW (HPL, not AI tokens).
- NVIDIA H100 / H200 SXM: up to 700 W TDP; peak FP16/BF16 Tensor 1,979 TFLOPS with sparsity (nvidia.com product pages) — about 2.83 TFLOPS/W peak sparse at 700 W; peak datasheet, not sustained application perf/watt. Dense about half if the sparsity footnote applies.
- NVIDIA B200 SXM: up to 1,000 W; peak FP16/BF16 4.5 PFLOPS sparse (NVIDIA Blackwell datasheet, October 2025) — about 4.5 TFLOPS/W peak sparse.
- NVIDIA GB200 NVL72: about 120 kW per rack (NVIDIA). HPE lists 132 kW total (115 kW direct-liquid-cooled + 17 kW air).
- Uptime Institute 2024 survey: average of typical rack densities 8.3 kW. 2025: about 9 kW total-sample average; 7.5 kW with high outliers removed.
- Asperitas AIC24 (Open Compute presentation): compute density 43–66 kW/m² at 32 °C; solution footprint 23–33 kW/m² at 32 °C.
- Intel OCI chiplet, official newsroom 26 June 2024: about 5 pJ/bit vs about 15 pJ/bit for pluggable modules; 4 Tbps bidirectional. Intel Hot Chips / ECOC 2024 presentations: roadmap about 3 pJ/bit (roadmap, not a shipped measurement in project’s hardware).
- Landauer floor at 300 K (textbook, kT ln 2): about 2.87 × 10^-9 pJ/bit. A physical floor, not a practical product number.
- 80 PLUS Titanium, 230 V internal redundant (CLEAResult official tables): at least 90% / 94% / 96% / 91% efficient at 10% / 20% / 50% / 100% load. A newer Ruby tier is slightly higher (for example 96.5% at 50% load in that same class).
- 48 V / HVDC can cut current and copper loss in high-power racks; end-to-end savings vs a modern AC UPS depend on the design — no single public number that always wins.

Peak datasheet ≠ sustained. No free energy. Beating these public ceilings needs measured hardware of project’s own. Headlines unchanged. 100% the project for the inventions named on the card. Public specs and photos stay public.
