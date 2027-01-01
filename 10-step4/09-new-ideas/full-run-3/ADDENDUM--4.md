# ADDENDUM — REMAINING SIMS AND FIXES (NO RUN)
 (America/Los_Angeles). project: "?";: .

**NO full run, combine, loop or max loop ran.** A run-setup folder was created just before the stop (backups, start checksums, a knob file, an unexecuted copy of the combine script). It is renamed `09-new-ideas/NOT-A-RUN--loops-setup-partial/` and is not a run. Sent PDFs unchanged (V3, ADDENDUM- and all earlier). not appended; no master rows added or edited. BT-1/BT-2, rockets, engines and - engine talk are out. Nothing into #386 or ppa-385. Example inputs marked NOT the are not the. On-paper math is not tank, sea, class or won't-sink proof.

## Q20 split (new file Q20-TABLE--V4)
Same classification as the verified V3 count (111 own / 257 generic / 7 needs_sim / 19 private):
- **111** own dedicated sims from earlier (unchanged)
- **11** new item-specific first-order sims from the words: #21, #56, #61, #64, #78, #81, #97, #126, #127, #148, #152 (PARTIAL or geometry PASS; any number that needs the sizes is still needs_sim)
- **4** rule checks, NOT physics: #44, #88, #120, #124
- **249** generic pointer (NOT item sims)
- **19** private, named only (#30, #43, #294, #296-299, #303, #304, #306-315)
- 0 rows with nothing. Total 394.

## The 7 that were needs_sim
| row | added | result |
|---|---|---|
| #44 Tiers for selling | rule check that every tiered item goes C then M then P | 2,589 of 2,590 pass; 1 exception (INV289: keyword scores fall C > M > P because of a negation flag; tier sets still nested). Not physics |
| #61 C2 pocket-trigger: various speeds | queue model of modes | blocked share 0.45 / 0.07 / 0.0009 at 0.5x / 1x / 2x pocket speed, load 0.9, 8 slots (NOT the). Real size/speed needs_sim |
| #64 C2 pocket-trigger: storing mode | same model, storing vs passing through | blocked 0.89 / 0.45 / 0.07 when holding 90 / 50 / 0 %. Needs the pocket size |
| #88 Syldrun inventorship-preservation | rule check that each master row keeps the words and a source cell | 335 of 394. **Finding:** rows #268-#326 sit in a 4-column table (Invention / Owner / Status). Master not edited; flagged |
| #120 Standing ingest rule | rule check that every row maps to a registry entry | 391 of 394. #43, #303, #304 are sealed rows held as private pointers by design |
| #124 Apply-all for #122/#123 | rule check that it is applied | 3 registry entries serve them; partners in 28 tiered items |
| #126 Card 2 store redesign | volumetric light/pixel/colour store | 53 / 12 / 3 layers to match ~500 bits per µm² (650 nm 2 colours / 532 nm 8 / 405 nm 256, NOT the). Crosstalk and read speed need a bench |

## The 257 generic rows
- 8 now have item-specific sims from structure in the words: #21 golden-ratio/egg shapes, #56 power cube "or whatever shaped", #78 CD/DVD grating, #81 coated prism faces, #97 coating everywhere, #127 double wall, #148 split and rejoin, #152 rack/box packing.
- **249 stay generic.** A deep search of each row's text and its logged t-id messages found no quantities usable as inputs; the only numbers were "100%"/"99%" goal or attribution words in 6 rows. The inputs each row needs are in GAPS-GENERIC-249-.csv. None were invented.

## Ship / boat
| sim | label | W / M / B | verdict |
|---|---|---|---|
| sim_q392_hull_sphere_capsule_ | item_specific_first_order | 0.168 / 0.0973 / 0.128 | PARTIAL: sphere/capsule (the candidate shapes) carry the pressure at much less shell mass than a long unstiffened cylinder; the mats have no prope |
| sim_q394_wave_making_at_200m_ | closed_first_order | 2.67e-08 / 4.59e-48 / 4.44e-190 | PASS as closed first-order: at the 200 m the submerged mode makes essentially no surface waves, so powering there is friction + form drag; surface mod |
| sim_q392_kg_ceiling_walnut_ | item_specific_first_order | 0.443 / 0.944 / 1.33 | PARTIAL: gives the KG limit for passive stability without inventing KG; the gyro (#390, "stays upright at all times") can add active righting above th |

- **Closed on paper:** at the 200 m top the submerged mode makes essentially no surface waves, so powering there is friction plus form drag. Not a speed prediction.
- **Hull:** the words are "common mats plus all mine options" , "the build mats and parts themselves", and capsule as the candidate . Sphere and capsule ends carry the pressure at about 10-17% of displacement for the three public common materials (NOT the example 15 m hull, safety factor 1.5); the long unstiffened cylinder takes 29-60%. the materials have no property data (needs_sim). Stacked egg/pinecone geometry  is not invented (needs_sim).
- **KG:** the passive-upright ceiling is KM/R 0.44 to 1.33 across walnut n=3-9. The KG is not given (needs_sim). The gyro (#390, "stays upright at all times") can add righting above it at a power cost.
- **Still needs_sim, exact gap:**
  - Hull: the material, thickness, stiffeners.
  - Shell centering: closed loop and wattage need the mass, gap and disturbance.
  - Hard-to-sink: NOT proven ("perhaps"); needs the size and a damage case.
  - Afloat reserve: no spec on record.
  - Walnut: Cd (CFD/tank) and KG.
  - Surface powering: the size and speed.
  - #382 strength: bench.
  - Type-specific numbers: the sizes.
  - Keels and ridges: roll, trim, slamming and underwater control need the KG and sizes (/ modes kept, not locked).
  - C M P: M stays sealed and is not simmed.

## Fixes
- Q20 V4 disambiguates 28 colliding row names (including #61 "various speeds" and #64 "storing mode").
- Live-add notes include / keels and ridges and /.
- Recording-only and generic entries are not counted as closed.
- The master 4-cell rows #268-#326 and the INV289 score order are reported, not changed in place.

Registry: 4017 sims, executed_true 3975. 42 are not executed, including the 14 private sims left sealed.
