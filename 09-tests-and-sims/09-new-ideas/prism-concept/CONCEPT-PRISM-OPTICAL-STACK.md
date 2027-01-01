# Written concept / invention disclosure

**Prism optical stack** (working title)

**Status:** Private written concept only. Not a patent application, not a legal opinion, and not a freedom-to-operate or novelty opinion. Novelty below is unproven. Keep on the box. Publish nothing, post nothing, file nothing, and show this to nobody except the project (and a patent lawyer named) until otherwise.

| Field | Value |
|---|---|
| Inventor (conception) | the project, California |
| Document date | 12 November 2026, America/Los_Angeles (Pacific Time); updated the same evening with the 7:10 PM through 8:57 PM, 9:10 PM, 9:16 PM, 9:28 PM, 9:31 PM, 9:43 PM, and decisions |
| Prepared as | A written concept from the dated design decisions, plus engineering notes and implementation options clearly labeled as such |
| Related private notes | `10-step4/09-new-ideas-root/IDEA-PRISM-OPTICAL-STACK.md` |

Every inventive concept in this document is the. Where this write-up adds geometry, materials, math, or a recommended build path, that addition is an **implementation option** or an **engineering note**, not a new invention and not a claim that was conceived that detail.

---

## 1. Purpose

This is a written record of the idea for replacing the data wires in a stacked high-bandwidth memory (HBM-style) device with a light path, using per-layer angled prisms, a 0-path and a 1-path of different lengths, latching storage at the top of the stack, and a bounce / folded path for timing. It also records the later choices, on the same day, to try both many parallel light channels and one fast serialized beam, to add a 0/1 path-assignment flip, to offer bounces on the shorter path as the alternative for closing the timing gap, and — — to use the top latching storage as the deskew buffer so the energy-saving unequal paths can still be lined up in time. At requested for a preferred ("best of the best") combination of all of this, for more advanced versions aimed at high-performance / defense / space-grade use, and for a plain explanation of the lithium niobate "no moving parts" option. Those are written up in Sections 10 and 11. Later the same evening, at 7:41 PM, 7:48 PM, 8:07 PM, and, added per-layer color coding, a 3,000-bit base interface, a hybrid shaft-then-edge route, and a faster shaft laser with few or no parallel channels in the elevator and side-by-side channels at the top. Those are written up as a preferred variant in Section 17. The Section 10 combination is kept intact as the fallback best mode, per the direction to try the new route and, if it is no good, come back to that point but keep notes. At requested to combine everything into one best-of-the-best design, in five commercial widths (2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits; written "2225," and 2,250 is confirmed), and in five advanced widths split into private and military tiers. That product family, and the choice to give the private tiers slightly higher raw performance and the military tiers the hardening at a slight performance cost, is written up in Section 18, with FIG. 7. At requested whether the design could be improved, wanting to keep the speeds but reduce cooling on the top private tiers and make the build easier, cheaper, and faster if possible. At requested that the best engineering estimate be added to what is already on record, to make the best feasible and as unique as possible, and that the fifteen versions be shown again. That improved version — external comb source, fiber only to the base, silicon nitride throughout the tower, thin-film lithium niobate only at a few shaft switches, and the high-rate shaft / edge fan-out — is written up in Section 19, with FIG. 8. The four source and material changes are optional implementation options / engineering notes, not the conception. Section 18 is kept as the alternative family. At approved fiber for source delivery only ("Yes it's ok it's better"). At noted: "." That high-width family — five logical widths from 4,096 to 8,192 bits, still on the Section 19 architecture, sized so the lowest commercial tier clearly beats published HBM4E at 4 TB/s and the top beats an illustrative ~8 TB/s HBM5 reading — is written up in Section 20, with FIG. 9, and is now kept as an alternative. At noted: "." At noted: "." The preferred family under those directions — a 16,384-bit top logical width, three headline widths (8,192 / 12,288 / 16,384) in commercial, private, and military lines (nine versions) — is written up in Sections 21 and 22, with FIG. 10 and FIG. 11. At noted: "?" At noted "Please" to updating this write-up. The three package placements are therefore co-equal preferred embodiments: (1) the standalone optical stack, (2) the stack mounted on the GPU with an interlayer optical die, and (3) the stack beside the GPU on an interposer with an optical hop. None is ranked above the others as the single best-mode placement. The five-width, fifteen-version breakdown of the same 8,192–16,384-bit range is kept as an appendix, not the headline offer. The earlier families remain alternatives.

It is meant to be something the owner can later turn into a full application, after a lawyer reads the closest patents in full.

---

## 2. The problem

In a typical HBM-style package, a processor or GPU sits beside one or more stacks of memory dies on a shared base (an interposer). Data moves sideways on that base and then up and down inside each stack on a large number of vertical metal data wires (through-silicon vias, or TSVs). A stack may have on the order of 1,000 to 2,000 data wires. Those wires, and the energy cost of moving bits on them, are part of what people call the memory wall. Power, ground, and some timing still have to be metal; this idea does not claim to replace those.

the idea is to replace the data wires, not the power wires, with light.

---

## 3. the conception (the words, dated)

These are the design decisions, in the order made them, on 12 November 2026, Pacific Time. They are the invention. The later sections only explain, illustrate, or compare options for building what the owner already described.

**.** "."

**.** Side-of-stack optical storage holds until changed (latching, not refreshed), so energy is not wasted on refresh.

**.** The light source sits at the base of the stack and shines upward. The latching hold-until-changed storage goes on the top layers, which receive the weakest light after bends and losses, so the base does not have to fire all the way up each time.

**.** "."

**.** "."

**.** "."

requested to develop both ways of carrying the roughly 1,000–2,000 bits that one light cannot carry by itself: (a) many parallel light channels / prisms, and (b) one very fast serialized beam. The owner also added a **flip**: the assignment of 0 and 1 to the short and long paths can swap — alternating or adaptive — so the more common bit in a word or cycle gets the short path (for example a flip flag per word or per cycle). described that flip as a way to close "the gap." The flip is the inventive concept. An engineering note in Section 9 compares it honestly to known bus-invert coding, which is prior art for a flag-and-swap energy code, not for this optical-path use.

**.** "Or bounces on the shorter path."

The owner offered folding or bouncing the *shorter* path as the alternative to the flip for closing the timing gap. That short-path bounce is now the conception, dated here, not only an engineering suggestion. Section 9 compares the flip, short-path bounces, and using both.

**.** "."

requested whether the top-of-stack latching storage could be used on the energy-saving option (unequal short and long paths, common bit on the short path) so that timing could still come out lined up, and the path could stay cooler and cheaper. Meaning, in the record already made that evening: keep the paths unequal; let bits from the short and long paths latch on arrival in the top storage; read them out together on the next clock edge. **Engineering note:** the skew must stay under one clock period (or a set number of periods), or the late bit misses its turn. Latch-based deskew is known generally in electronics. The combination with *the* top optical storage, which already holds until changed so the source fires only on a change, is the claim angle. This combination is now the preferred embodiment (Section 10).

**.** "."

requested for a preferred combination of the decisions already on the record, for more advanced versions aimed at high-performance / defense / space-grade use, and for a plain account of the lithium niobate electro-optic (no moving parts) option. The preferred embodiment is Section 10, including that explanation in Section 10.4. The advanced versions are Section 11. Those advanced versions are implementation options that extend the architecture; they are not new inventive concepts on record beyond this request, and they are not a claim that any of this is classified or export-controlled (Section 11.8).

**.** "Color coding for each layer."

Each memory layer is assigned its own wavelength; that layer's prism catches only its color and lets the others pass. This is the answer to how each layer catches only its own bits. **Engineering note / prior art:** Samsung US9449653B2 already uses per-layer wavelength-selective taps, so this is claimed only in combination with the angled-prism short and long paths and the top latching storage (Sections 12 and 17).

**.** "."

The base interface width is 3,000 bits per tower, versus HBM4's 2,048. At the 8 Gb/s per-bit example used for HBM4 in Section 8, that is 24 Tb/s, or 3 TB/s. It is still one stack, with a wider path through it.

**.** "?"

Hybrid routing: a central shaft ("elevator") for the lower about one-third of the stack, then a transition prism redirects to edge columns for the upper two-thirds, for cooling and cost. Also, a faster laser on the short (common-bit) paths, to cut the number of side-by-side lights. requested to keep the prior design as the fallback if this is no good ("").

**.** "?"

A high-rate laser on the short paths up the shaft, with few or no parallel channels in the lower section, fanning out to side-by-side channels on the edges at the top. Section 17 compares channel counts and is honest about whether "no side by side" in the shaft is reachable.

**.** "."

A unified best design, and a product family of fifteen example versions: five commercial widths, five private advanced widths, and five military hardened widths. The commercial widths are 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits per tower. written "2225"; the family uses 2,250 (even 250-bit steps), and that 2,250-bit width is confirmed. **Decision recorded here:** the private (high-performance / AI-lab / supercomputer) tiers get the slightly higher raw performance; the military (hardened) tiers get radiation-hard latches, tamper-evident paths, an extended temperature planning band, and redundant rerouting, at a slight performance cost. The rationale, the example numbers, and FIG. 7 are in Section 18. This is a filing-and-product recommendation, not a claim that any version is classified or export-controlled.

**.** 

requested whether the design was already peak, and whether speeds could be kept while reducing cooling — especially on the top two private tiers — and making the build easier, cheaper, and faster if possible.

**.** 

requested that the best engineering estimate of those improvements be added to the design already on record, to make the best feasible version, as unique as possible so the owner does not have issues, and that the fifteen versions be shown again when done. The four additions — an external / off-stack laser fed by fiber so the stack is passive prism paths; a single comb laser supplying the per-layer colors; silicon nitride throughout, with thin-film lithium niobate only at a few fast switching points in the shaft; and fewer, faster lanes using the high-rate shaft idea — are **optional implementation options / engineering notes, not the conception.** They are written up in Section 19, with FIG. 8, on top of all of the recorded elements. Section 18 remains the alternative family (on-base sources, TFLN more broadly on the private tiers, taller private defaults).

**.** "Yes it's ok it's better."

approved using fiber only to deliver the external source to the base coupler. The intra-stack data path stays free-space (or a solid window), with no fiber in the tower.

**.** 

requested that the bit width be taken as high as is realistically possible, and that lower tiers then be defined under it. The engineering estimate for that top width, the competitive context (published HBM4E at 4 TB/s; HBM5 still not a finished standard), and a fifteen-version family at 4,096 / 5,120 / 6,144 / 7,168 / 8,192 bits, are written up in Section 20, with FIG. 9. That family is now kept as an alternative.

**.** 

requested that the top width be taken as close to 16,384 bits as best-feasible engineering allows, and that the stack then be placed on the GPU or closer. The engineering path that reaches a 16,384-bit logical top, and the on-GPU / closer placement options, are written up in Sections 21 and 22, with FIG. 10 and FIG. 11. The four source and material changes remain implementation options, not the conception; so do the placement options in Section 22.

**.** 

requested that the number of versions be lowered if five of each is not needed, looking at how the competition ships its parts. The headline family in Section 21 is therefore nine versions: three widths (entry / mid / top: 8,192 / 12,288 / 16,384 bits) in each of the commercial, private, and military lines. Memory makers typically offer a small number of SKUs per generation, often a couple of stack-height or density options under one interface organization, not five different bit-widths. Three widths per line is a good / better / best pattern. The five-width, fifteen-version breakdown of the same range is kept as an appendix (Section 21.6). Sections 18, 19, and 20 remain alternative families.

**.** "?"

selected all three placements as main picks: the standalone optical stack already on the record, the stack mounted on the GPU, and the stack beside the GPU on an interposer. The owner also asked whether it would be smart to sell different versions like that. The three are written up in Section 22 as co-equal preferred package embodiments, with a short note on selling them as package variants of the same stack (Section 22.6). Placement details remain implementation options, not the conception.

**.** "Please"

requested that this written concept and the PDF be updated for that 9:43 PM decision.

LED / light is preferred over laser for less heat. The 6:47 PM design then calls for one laser at the base. The 8:07–8:10 PM variant uses a faster laser in the elevator. All of those statements are the. The Section 10 best mode still does not silently pick LED or laser. The Section 17 variant assumes a laser for the high-rate shaft (Section 17.2). Which family required as the primary source remains an open question (Section 15).

### 3.1 Short summary of the combination

1. Replace the roughly 1,000–2,000 vertical data wires / TSVs in an HBM-style stack with light. Power and ground stay metal.
2. A single source at the base fires upward on a free-space path (no fiber).
3. Each memory layer has an angled prism. One entering beam is split into a 0-path and a 1-path.
4. The more frequently used bit value gets the shorter path. The owner also said the 1 gets the longer path, which is the default assignment in the drawings (0 short, 1 long), consistent with zeros often being more common.
5. Latching optical storage on the top layers holds a value until it is changed, so the source fires when a value changes, not all the time. That cuts heat and emitter wear. The top is also where the light is weakest.
6. If the long path does not delay enough for timing, add extra internal reflections (a bounce or folded path inside the prism) so the timing can be brought into line without an active delay element, and still use less light and heat. At 6:53 PM that extra bounce was described for the long path. At 7:12 PM added bounces on the *shorter* path as the alternative for closing the timing gap (Section 9).
7. For throughput, try both: (a) many parallel light channels / prisms, and (b) one very fast serialized beam, so the path can stand in for the roughly 1,000–2,000 data wires (Section 8).
8. A path-assignment **flip** (7:10 PM): 0 and 1 can swap which path they use, alternating or adaptive, with a flip flag per word or cycle, so the more common bit in that word or cycle takes the short path (Section 9).
9. As an alternative to the flip for closing the timing gap: bounces / folds on the shorter path so the two arrivals can be brought together (7:12 PM; Section 9).
10. The top latching storage also serves as the deskew buffer (7:27 PM): bits latch on arrival and are read out together on a clock edge, while the common bit stays on the short, unequal path, provided the skew stays within one clock period. The same cells still hold until changed so the source fires only on a change.
11. A preferred embodiment combining the above (7:29 PM; Section 10), with silicon nitride as the baseline path material and a thin-film lithium niobate electro-optic prism kept as the no-moving-parts alternative, plus advanced high-performance options recorded separately (Section 11). This Section 10 combination is the fallback best mode.
12. Per-layer color coding (7:41 PM; Section 17): each layer is assigned its own wavelength, up to 16 layers, claimed only in combination with the short/long prisms and top storage.
13. A 3,000-bit base interface per tower (7:48 PM; Section 17), about 3 TB/s at the 8 Gb/s per-bit example.
14. Hybrid routing (8:07 PM; Section 17): central shaft for the lower about one-third, then a transition prism to edge columns for the upper two-thirds.
15. A high-rate laser on the short paths up the shaft, with few or no parallel channels in the lower section, fanning out to side-by-side channels on the edges at the top (8:10 PM; Section 17). This preferred variant is tried first; if it is no good, come back to item 11 / Section 10 and keep these notes.
16. A unified best design and a fifteen-version product family (8:19 PM; Section 18, FIG. 7): commercial, private, and military tiers at 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits (2,250 confirmed). Private gets slightly higher raw performance; military gets hardening at a slight performance cost. Section 10 remains the fallback best mode. Section 18 is now the alternative (earlier) family.
17. An improved best-feasible build (8:52 PM and 8:57 PM; Section 19, FIG. 8), adding four implementation options — external comb source, fiber only to the base, silicon nitride throughout the tower, thin-film lithium niobate only at a few shaft switches, and the high-rate shaft / edge fan-out — while keeping the same fifteen speeds. Private and military defaults go to 16 layers so the top private tiers run cooler and are easier to build; taller stacks remain an optional capacity add-on. The earlier Section 18 family is kept as an alternative.
18. Fiber for source delivery only is approved (9:10 PM). A high-width family with a top logical width at 8,192 bits, and four lower widths down to 4,096 (9:16 PM; Section 20, FIG. 9), on the Section 19 architecture. Lowest commercial row 8.192 TB/s; top private row 20.480 TB/s (engineering estimates). This family is now an alternative.
19. A highest-width family with a 16,384-bit logical top, as close as best-feasible engineering allows (9:28 PM; Section 21, FIG. 10). Headline offer of nine versions — entry / mid / top widths of 8,192 / 12,288 / 16,384 bits, in commercial (16 Gb/s), private (18 Gb/s), and military (17 Gb/s, 20% spare lanes, hardened) lines — after requested to lower the count if five of each is not needed (9:31 PM). Lowest commercial row 16.384 TB/s; top private row 36.864 TB/s (engineering estimates, tightened path budget). A five-width, fifteen-version breakdown is kept as an appendix. Sections 18, 19, and 20 remain alternatives.
20. Three co-equal preferred package placements (9:43 PM and 9:44 PM; Section 22, FIG. 8 and FIG. 11): (1) the standalone optical stack already on the record; (2) the stack mounted on the GPU with an interlayer optical die and the comb laser remaining off the 3D assembly; (3) the stack beside the GPU on an interposer with an optical hop in place of the PHY beachfront. None is ranked as the single best-mode placement over the others. Placement details are implementation notes, not the conception, and are claimed only as dependents of the combination (angles 30–32).

---

## 4. Brief description of the drawings

The drawings are simple patent-style black-and-white line figures. They illustrate the idea. Dimensions, layer counts, and angles on the figures are examples, not a finished product design.

- **FIG. 1** is a side view of a stacked memory device. A base or interface die (100) holds a single source (110) that fires upward. Memory dies (201–208 in the example) are stacked above it. A free-space optical path (120) runs up through per-layer angled prisms (210). Power and ground remain metal (130). Latching storage (300, cells 306) sits at the top layers. A per-layer detector (220) is shown as an implementation option.

- **FIG. 2** is one prism (400). A single beam (410) enters and is split (420) into a shorter 0-path (430) and a longer 1-path (440). The long path includes a bounce / folded total-internal-reflection (TIR) segment (450, reflections 452) for timing. Outputs are 460 and 470. Dashed electrodes (480) are shown only as option A (an electro-optic prism).

- **FIG. 3** is a timing diagram, not to a measured scale. Panel (a) shows skew between the short and long paths. Panel (b) shows arrivals aligned after bounce / folded-path compensation. Panel (c) shows the source firing only when a held top-layer value changes.

- **FIG. 4** compares the two throughput options and the two ways of addressing the 0/1 gap. Panel (a) shows many parallel optical channels (510), each a prism column (512), as an example with eight channels drawn. Panel (b) shows one source and beam (520) carrying bits in a row over time (522). Panel (c) shows the path-assignment flip: default assignment (F = 0) and flipped assignment (F = 1), a flip flag (530) sent with the word or cycle, and the remaining arrival skew Δt, which the flip does not cancel. Panel (d) shows the alternative: folds on the shorter path (540) so the 0-path and 1-path outputs (544, 546) can arrive together, with the longer path left without extra folds (542).

- **FIG. 5** is a block diagram of the preferred embodiment (best mode). A base source and path-select (110) on the interface die (100) feeds a hybrid array of about 128–256 lightly serialized channels (620). Per-layer angled prisms (210) split each beam into a shorter 0-path (430) and a longer 1-path (440), with the common bit on the short path. Both paths end at the top latching storage (300), which holds until changed, latches on arrival, and reads out on a common clock edge (610). A fire-on-change line returns to the source. Power and ground remain metal (130). Dashed blocks show options not required in the preferred build: the flip flag (530), short-path folds (540), and a thin-film lithium niobate electro-optic prism (480). This best mode is the fallback if the Section 17 variant is no good.

- **FIG. 6** is the preferred variant of Section 17. Panel (a) is a side view of a 12-layer example: high-rate shaft lasers (740 / 110) in the base (100) fire up a central shaft (120) through the lower about one-third; a transition prism (710) redirects to edge columns (720) for the upper about two-thirds; per-layer angled prisms (210) sit on the shaft below the handoff and on the edges above it; each layer is labeled with a wavelength (730) as an example of color coding; latching storage (300) at the top is fed from the edges; power and ground remain metal (130). Panel (b) is a fan-out schematic: few high-rate shaft lanes (740) enter the transition prism (710), which redirects and demultiplexes or deserializes into more side-by-side edge channels (750) that feed the top storage (300).

- **FIG. 7** is a chart of the product family: example bandwidth per tower (TB/s) against the five interface widths (2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits), for the commercial, private, and military families. The dashed line is the JEDEC HBM4 example of 2.0 TB/s. All values are examples under the stated per-bit rates, not measurements. The speeds are the same in the Section 18 alternative family and in the Section 19 improved family.

- **FIG. 8** is the improved best-feasible version of Section 19. Panel (a) is a side view of a 12-layer example: an external comb laser (800) sits off-stack and feeds unmodulated multi-color light through a source-delivery fiber (810) to a base coupler (820); a few thin-film lithium niobate switches (830) at shaft entry perform 0/1 path-select; the tower paths are passive silicon nitride, with a central shaft in the lower about one-third, a transition prism (710) to edge columns for the upper two-thirds, per-layer angled prisms and per-layer color, and top latching storage (300); power and ground remain metal (130). Panel (b) is the reworked fifteen-version table, with speeds unchanged and engineering-estimate in-stack power and relative build cost before versus after. The Section 18 family is the alternative.

- **FIG. 9** is the Section 20 high-width family, now kept as an alternative. Panel (a) charts example bandwidth per tower against the five logical widths (4,096 / 5,120 / 6,144 / 7,168 / 8,192 bits) for the commercial, private, and military families, with a dashed line at Samsung's published HBM4E of 4 TB/s and a dotted line at an illustrative 8 TB/s reading of “2× HBM4E.” Panel (b) is the fifteen-version table, with estimated in-stack power, external laser power, and relative cost. All values are engineering estimates, not measurements.

- **FIG. 10** is the Section 21 preferred highest-width family. Panel (a) charts example bandwidth per tower against the three headline logical widths (8,192 / 12,288 / 16,384 bits) for the commercial, private, and military families, with the same 4 TB/s and illustrative 8 TB/s reference lines as FIG. 9. Panel (b) is the nine-version table, with estimated in-stack power, external laser power under the tightened (BF) path budget, and relative cost. All values are engineering estimates, not measurements. The five-width, fifteen-version breakdown of the same range is an appendix, not shown on the figure. Earlier families remain alternatives.

- **FIG. 11** is two of the three co-equal preferred package placements in Section 22 (the third, the standalone optical stack, is FIG. 8). Panel (a) is the stack mounted on a GPU or processor logic die, with an interlayer optical die and an off-assembly comb laser feeding the interlayer coupler by fiber only. Panel (b) is the stack beside the GPU on an interposer, with an optical hop in place of the PHY beachfront, and the same off-package comb. Placement details are implementation options, not the conception. None of the three is ranked as the single best-mode placement over the others.

---

## 5. Detailed description

### 5.1 The stack (FIG. 1)

The device is a vertical stack of memory dies on a base. project has not yet fixed whether the prisms sit cut into each die, in a shared transparent column through the stack, or on the edge of the stack. FIG. 1 shows one implementation option: a transparent column (120) through or beside the dies, with a prism (210) at each layer.

The source (110) is at the base and shines up. Light travels on a free-space path (air, or a solid transparent window; not fiber). At each layer the prism steers or taps light so that layer can send or receive its bits. A detector (220) at the layer is an implementation option; the exact receiver is not yet specified.

Metal vias (130) still carry power and ground, and may carry some timing or control. The data TSVs are what this idea replaces.

Because each prism, surface, and length of path takes some of the light, the beam is weaker at the top than at the bottom. That is why project put the latching storage (300) on the top layers: those layers need help the most, and holding values there means the base source does not have to fire all the way up on every cycle.

### 5.2 The splitting prism (FIG. 2)

One beam (410) enters the prism (400). At or just after the entry, the prism splits the light (420) into two ways: a 0-path (430) and a 1-path (440). Only one of those ways is used for a given bit. The more commonly used value takes the shorter path.

A plain, fixed splitter would send light down both ways at once. Something still has to choose which path is "on" for each bit. That is not a new invention; it is a physics constraint on the design. Section 7 compares two implementation options for how that choice is made (an electro-optic prism, or a passive prism with the choice made at the source or a small entrance modulator).

### 5.3 Shorter path for the more common bit

Shorter paths lose less light and can use less source energy for the same received energy. Assigning the more frequent bit to the shorter path is the rule. The drawings use 0 = short and 1 = long as the example default, because the owner also said "the 1 gets the longer."

A worked numerical example is in Section 6.5. At 7:10 PM added a flip that can swap the assignment for a word or cycle so the locally more common bit stays on the short path (Section 9). That flip is the conception, not a later implementation option.

### 5.4 Bounce / folded path for timing (FIG. 2, 450; FIG. 3)

Different path lengths mean different arrival times. The delay of a path of length *L* in a material of refractive index *n* is

\[
t = \frac{n L}{c}
\]

where *c* is the speed of light in vacuum (exactly 299,792,458 m/s). If the two paths have different *nL*, a 0 and a 1 launched together arrive at different times (FIG. 3a).

the direction : if the long path does not delay enough, let the light bounce around more, so you still use less light and heat than you would with an active delay or by simply turning the source up. In the prism, that means extra internal reflections — a folded TIR gallery (450).

**Which arm gets the extra bounces (the words, two dates):**

- At 6:53 PM, if the long path does not delay enough, let it bounce more, still using less light and heat than an active delay. That is right for reaching a *chosen amount of delay* (for example, enough delay to meet a clock). Adding bounces only to the already-long path would make the *difference* between the two arrivals larger, not smaller.
- At 7:12 PM added the other case in the words: "Or bounces on the shorter path." If the goal is *the 0 and the 1 arriving at the same time* (zero skew), extra optical length has to go on the *faster* (shorter) path, or both arms have to be designed to the same *nL*. That short-path bounce is the alternative to the flip for closing the timing gap. It is the conception as of.
- FIG. 3b and FIG. 4d show the equal-arrival case, with matching folds on the faster arm so both paths have the same *nL*. Section 9 compares this with the flip, including the honest loss tradeoff: equalizing *nL* also tends to equalize propagation loss.

The point of using TIR bounces instead of an active delay line (a heater, a powered modulator delay, or a brighter source plus electronic deskew only) is the one provided: you still use less light and heat. TIR at a clean dielectric interface is, in principle, lossless in the reflected power once the incidence angle is steeper than the critical angle. Real surfaces add some scatter, so the number of bounces should be kept modest (Section 6.4).

### 5.5 Latching storage at the top (FIG. 1, 300; FIG. 3c)

The top-layer cells (306) hold a 0 or a 1 until that value is changed. They are not refresh-based. The source is fired when a stored value changes, not continuously, which cuts heat and wear on the emitter. FIG. 3c shows that duty cycle in a simple example.

project has not specified the internal circuit of each cell. Known optical latches and photonic SRAM cells already exist (see Section 12.2). **Engineering note:** many published optical latches still need a small holding light or a small electrical bias to stay set. That does not undo the "holds until changed" choice; it is a build detail. A claim should describe the cell as a latching optical storage element that holds until changed, plus its placement at the top of the stack and the "fire only when the held value changes" use, rather than hanging the invention on one known cell circuit.

### 5.6 What this does not do

It does not replace power or ground with light. It is not, by itself, a complete HBM product design, a manufacturing process, or a guarantee that the combination is patentable.

---

## 6. Path math (examples, with assumptions stated)

All numbers in this section are **examples**. They are not measured on a device, and they are not a promise of performance. They exist to size the paths, the bounces, and the energy idea.

**Common assumptions used below, unless a row says otherwise:**

- Wavelength: 1,550 nm (a common low-absorption telecom window). A shorter LED wavelength would change the indices slightly; the same formulas apply.
- Speed of light: \(c = 299{,}792{,}458\) m/s.
- Delay per millimeter of path: \(t/L = n/c\), or \(n \times 3.3356\) ps/mm.
- Surrounding low-index medium for critical-angle examples: air (*n* = 1.00) or fused silica (*n* ≈ 1.444 at 1,550 nm).
- Example stack: 12 memory layers (a typical modern HBM height is in this range; FIG. 1 draws 8 to keep the figure readable).
- Example bit rate, used only for a timing scale: 10 Gb/s on one optical channel (bit period 100 ps). Real HBM is a wide, many-channel interface; throughput options and cited HBM figures are in Section 8.

### 6.1 Refractive indices and critical angles

Rounded values used in the simple examples, as planned: lithium niobate ~2.2, silicon nitride ~2.0, glass ~1.5. More precise cited figures at 1,550 nm:

| Material | *n* used in examples | More precise cited *n* (1,550 nm) | Delay (ps/mm) | TIR critical angle to air | TIR critical angle to fused silica (*n* = 1.444) | Source for *n* |
|---|---|---|---|---|---|---|
| Lithium niobate (example) | 2.2 | Ordinary 2.211, extraordinary 2.138 (congruent LN, 21 °C) | 7.34 (at 2.2) | 27.0° | 41.0° | Zelmon, Small, Jundt, *J. Opt. Soc. Am. B* 14, 3319 (1997) |
| Silicon nitride (example) | 2.0 | Stoichiometric LPCVD Si<sub>3</sub>N<sub>4</sub> typically ~1.98–2.00 | 6.67 | 30.0° | 46.2° | Typical LPCVD value; see e.g. process reports in the 1.98–2.00 range at 1,550 nm |
| Glass (example) | 1.5 | Ordinary optical glass is often rounded to ~1.5; fused silica is 1.444 at 1,550 nm, 20 °C | 5.00 (at 1.5); 4.82 (fused silica) | 41.8° (at 1.5); 43.8° (fused silica) | — | Malitson, *J. Opt. Soc. Am.* 55, 1205 (1965), fused silica Sellmeier equation |

The critical angle is \(\theta_c = \arcsin(n_\text{low}/n_\text{high})\). For TIR inside the prism, the bounce faces must be hit at an angle *of incidence from the surface normal* greater than \(\theta_c\). Higher-index materials (LN, SiN) have a smaller critical angle than glass, so it is easier to keep a bounce inside the prism, including at reasonably steep folds. That is one reason both option A and option B beat ordinary glass for this shape.

### 6.2 Delay and the extra bounce length

Delay difference (skew) between a long path \(L_1\) and a short path \(L_0\) in the same material:

\[
\Delta t = \frac{n(L_1 - L_0)}{c}
\]

Extra path length needed to add a delay \(\Delta t\):

\[
L_\text{extra} = \frac{c\,\Delta t}{n}
\]

**Example A — a 1.5 mm length difference in silicon nitride (*n* = 2.0).** Take \(L_0 = 0.5\) mm and \(L_1 = 2.0\) mm (example paths, not a layout). Then \(\Delta t \approx 10.0\) ps. To equalize the two arrivals, 1.5 mm of extra optical path is added to the faster arm (or both arms are designed to the same *nL*). In lithium niobate at the example *n* = 2.2, the same 1.5 mm difference is about 11.0 ps, and 1.36 mm of extra LN path would add 10 ps.

**Example B — a bounce gallery that supplies that 1.5 mm.** Two parallel TIR faces a distance *d* apart, with light incident at 45° from the surface normal (an example angle, well above the SiN-to-air critical angle of 30°): each crossing has length \(d / \cos 45^\circ = d\sqrt{2}\).

| Face spacing *d* (example) | Path per crossing | Crossings needed for 1.5 mm |
|---|---|---|
| 50 µm | 70.7 µm | ~21 |
| 100 µm | 141.4 µm | ~11 |
| 200 µm | 283 µm | ~5 |

**Engineering note:** fewer crossings at a wider spacing give the same delay with fewer surfaces to scatter from. If a 10 Gb/s example channel is used (100 ps bit period), 10 ps of raw skew is 10% of a bit period and is already worth compensating; a full 100 ps of designed delay would need about 15 mm of SiN path, which is long for one prism and would argue for a different layout or for handling leftover skew at the receiver.

### 6.3 Surface and bounce loss (assumptions)

These are planning numbers, not device measurements.

**Fresnel reflection at a single uncoated face, normal incidence:** \(R = ((n-1)/(n+1))^2\).

- LN at *n* = 2.2: *R* ≈ 14.1% (0.66 dB) per uncoated air face. Two faces ≈ 1.3 dB before any path loss.
- SiN at *n* = 2.0: *R* ≈ 11.1% (0.51 dB) per uncoated air face.
- Glass at *n* = 1.5: *R* ≈ 4.0% (0.18 dB) per uncoated air face.

Anti-reflection coatings are an implementation option. With a good coating, residual reflection can be a small fraction of a percent per face. Uncoated high-index faces would waste more light than the bounce gallery itself.

**Propagation loss in waveguides (for comparison, if a path is guided rather than free-space inside the prism):**

- Thin-film lithium niobate: on the order of 0.2–0.5 dB/cm in published wafer-scale or foundry work (Zhang et al., arXiv:2007.06498, average 0.27 dB/cm near 1,590–1,600 nm on a 4-inch wafer; other foundry reports around 0.47 dB/cm at 1,550 nm). Best laboratory results can be lower.
- Silicon nitride: typical foundry LPCVD strip waveguides often fall in about 0.1–0.5 dB/cm at 1,550 nm; an 8-inch LPCVD demonstration reported 0.157 dB/cm at 1,550 nm (Yang et al., *Appl. Sci.* 13, 3660, 2023). Ultra-low-loss laboratory SiN can be much lower (dB per meter), which is better than needed here.

**Per-bounce TIR scatter, example range:** a clean, well-polished TIR face can be well under 0.01 dB per bounce. A conservative micro-fabricated face might be more like 0.05–0.2 dB per bounce if roughness is not controlled. **Engineering note:** design the gallery with fewer, longer crossings (see the 200 µm row above) so that even at 0.05 dB/bounce, five bounces add only ~0.25 dB. Twenty-one bounces at 0.2 dB each would add 4.2 dB and would start to fight the "use less light" goal.

### 6.4 Loss budget up the stack (example)

The top layers see the weakest light. That is part of the reason for putting storage there.

Example planning budget, 12 layers, after anti-reflection coating:

| Per-layer leftover insertion (example) | Loss, base to top | Power remaining at the top, if no other loss |
|---|---|---|
| 0.2 dB | 2.4 dB | ~58% |
| 0.3 dB | 3.6 dB | ~44% |
| 0.5 dB | 6.0 dB | ~25% |
| 1.0 dB | 12.0 dB | ~6% |

At 0.5–1.0 dB per layer, the top of a 12-high stack is already dim, and a brighter source would make more heat — the opposite of the goal — unless the top latches mean the source only rarely has to light the whole column. Beam spread, misalignment, and uncoated gaps would make this worse. The budget is tight, and it is a real risk (Section 14).

### 6.5 Energy benefit of the shorter path for the more common bit

If a path has power transmission *T* (source to detector) and the detector needs a minimum received energy \(E_\text{rx}\), the source must launch about \(E_\text{rx}/T\). If zeros occur with probability *p* and take transmission \(T_0\), and ones take \(T_1\), the average source energy, when only one path is used per bit, scales as

\[
p / T_0 + (1-p) / T_1
\]

Assigning the more frequent bit to the higher-transmission (shorter, lower-loss) path minimizes that average.

**Example.** Suppose \(T_0 = 0.80\) and \(T_1 = 0.60\) (about 1.0 dB versus 2.2 dB of path loss — an illustration, not a measurement).

| Probability of 0 | Average source factor, 0 on the short path | Same, but assignment reversed | Optical-energy saving from the assignment |
|---|---|---|---|
| 0.50 | 1.458 | 1.458 | none (equal usage) |
| 0.70 | 1.375 | 1.542 | about 11% |
| 0.90 | 1.292 | 1.625 | about 20% |

This saving is on *optical* energy for the bits that are sent. The latching top storage can be a larger saving: if a held value stays put for an average of *D* bit-times, the source is on about \(1/D\) of the time (plus whatever hold power the latch itself needs). The two savings stack: common bits take the cheap path, and unchanged bits do not fire the source at all.

---

## 7. Options A, B, and C — comparison and recommendation

project asked for the two material / path-select options, plus the bounce idea, and for a pick of which works best, keeping the others as options.

These are **implementation options**, not new inventions. The invention is the combination in Section 3.1. A, B, and C are ways to build the path select and the timing.

### 7.1 Option A — Electro-optic lithium niobate prism

The prism body is thin-film (or bulk) lithium niobate. A small voltage on electrodes (FIG. 2, 480) uses the Pockels effect to change the index and steer or switch the entering beam onto the 0-path or the 1-path. The prism itself is the switch. There are no moving parts. LN modulators in this material family are known to be fast (many published devices run at many gigahertz).

**Strengths.** Closest to "the prism does the 0/1 choice." One body can split and select. High index, so TIR is relatively easy. The bounce gallery of option C can be formed in the same crystal or film.

**Weaknesses.** LN is harder to integrate with a DRAM / HBM process than silicon nitride. It needs drive electrodes and a drive voltage. It is temperature-sensitive and can show photorefractive behavior at higher optical power. Published thin-film LN waveguide losses are typically a bit higher than good SiN. Birefringence means the two polarizations do not see the same index, so delay matching has to be done carefully.

### 7.2 Option B — Passive low-loss silicon nitride paths

The 0-path and 1-path are passive, low-loss SiN (or a SiN prism / window). The choice of path is made at the single base source (for example by a launch angle or a small steering element) or by a compact modulator at the prism entrance. After that, the light just travels.

**Strengths.** Lower typical propagation loss than thin-film LN. SiN is a standard photonic-foundry material and is more familiar next to silicon than LN is. Its thermo-optic coefficient is lower than LN's, so a bounce-tuned delay drifts less with temperature. Uncoated Fresnel loss is also a bit lower than LN, though both want coatings.

**Weaknesses.** The prism body itself is not the switch. Path selection is a separate element at the source or the entrance. That is an extra part, even if it is small. (This is the physics catch already flagged to project: a fixed shape cannot, by itself, flip from 0 to 1.)

### 7.3 Option C — Bounce / folded-path timing (the method)

This is a timing method, not a competing material. It can be applied to A or to B. Extra TIR reflections add path length until the delay is enough, without an active delay element, and with the aim of using less light and heat.

**Strengths.** Passive. No heater and no powered delay line. Fits the short/long path idea. Can be sized with the math in Section 6.2. Uses the same high-index prism materials that already favor TIR.

**Weaknesses.** Each bounce can add scatter loss, so the gallery should use fewer, longer crossings. The gallery takes area. Delay depends on *nL*, so temperature and wavelength (an LED is broader than a laser) shift the alignment. Fabrication tolerance on the bounce length is tight if the skew has to stay a small fraction of a bit period.

### 7.4 Recommendation

**Preferred implementation option: B with C** — passive silicon nitride 0/1 paths, the bounce / folded timing, and path selection at the single base source or a small entrance modulator.

This is the better all-around build for the stated goals of less light and less heat. SiN wastes less of the beam on the way up the stack, which matters because the top is already the dimmest place and that is where the owner put the storage. SiN is also the more practical material to try to put near a memory process, and it holds a tuned delay more steadily as temperature changes, which is what option C needs. Path selection at the source keeps the prism passive and low-loss. The top latch already cuts how often the source fires; the paths themselves should not throw that saving away.

**Alternative, kept as an option: A with C** — a voltage-switched lithium niobate prism, with the same bounce timing if delay still needs to be added. This is the better fit if required the prism body itself to be the 0/1 switch, at the cost of harder integration, drive electrodes, and a little more optical loss and temperature care.

**Alternative, also kept: A or B without the extra folds** — if bounce loss or gallery size becomes a problem, keep the split short/long paths and handle leftover skew at the receiver (a sampling window, or a small designed delay elsewhere). This gives up some of the "bounce until the delay is enough" method, but it remains a fallback.

Glass is not recommended as the prism material. It works optically, but its critical angle is shallower and its index is lower, so the same bounce gallery is harder to keep in TIR and the paths have to be longer for the same delay.

Throughput (parallel channels, a serialized beam, or a hybrid) and the flip versus short-path bounces are compared in Sections 8 and 9. Those are later design choices on the same day; they do not change this material recommendation.

---

## 8. Throughput options — many parallel channels, one serialized beam, and a hybrid

the 7:10 PM direction was to **try both** ways of standing in for the roughly 1,000–2,000 data wires: (a) many parallel light channels / prisms, and (b) one very fast serialized beam. The comparison and the recommended hybrid below are **implementation options**, not a new invention. The conception is to develop both (a) and (b). The numbers are examples, with the HBM figures cited.

### 8.1 What "HBM-class" bandwidth means here (cited examples)

the "1 or 2k wires" lines up with the data width of current HBM-style stacks (data pins only; command, address, and power are extra, and this idea still leaves power and ground as metal).

| Standard or product | Data width | Example per-pin rate | Bandwidth per stack | Source |
|---|---|---|---|---|
| HBM3 | 1,024 bits (16 channels × 64 bits) | up to 6.4 Gb/s | 819 GB/s | JEDEC JESD238, press release 27 January 2022: 6.4 Gb/s "equivalent to 819 GB/s per device"; 16 independent channels |
| HBM3E (industry rate, same width) | 1,024 bits | up to 9.6 Gb/s | 1,228.8 GB/s | Same 1,024-bit width; 1,024 × 9.6 Gb/s ÷ 8 = 1,228.8 GB/s. Rambus HBM3E/3 controller product description (9.6 Gb/s per pin, 1,228.8 GB/s per stack) |
| HBM4 (JEDEC) | 2,048 bits | up to 8 Gb/s | up to 2 TB/s | JEDEC JESD270-4, press release 16 April 2025: "transfer speeds up to 8 Gb/s across a 2048-bit interface," "total bandwidth up to 2 TB/s" |

Check on the HBM3 number: 1,024 × 6.4 Gb/s = 6,553.6 Gb/s ÷ 8 = 819.2 GB/s, which matches the JEDEC figure of 819 GB/s. Check on HBM4: 2,048 × 8 Gb/s = 16,384 Gb/s ÷ 8 = 2,048 GB/s = 2 TB/s. Some vendor HBM4 products are specified faster than the JEDEC cap (for example Micron has quoted greater than 11 Gb/s and greater than 2.8 TB/s per stack). Those are product claims, not the standard's published maximum. The examples below use the JEDEC HBM3 and HBM4 figures, 819 GB/s (6.554 Tb/s) and 2 TB/s (16 Tb/s), as the two bandwidth targets.

### 8.2 Option (a) — many parallel channels

One optical channel (a prism column, or a pair of 0/1 paths) stands in for one data wire, or for a small group of wires, and many such channels sit side by side (FIG. 4a). To match the cited widths at the same rate as a pin:

- HBM3-class: 1,024 channels at 6.4 Gb/s each.
- HBM4-class: 2,048 channels at 8.0 Gb/s each.

**Strengths.** No need to line bits up in time. Each channel can run at a modest, wire-like rate. Latency stays low. A failure of one channel need not take down the whole word.

**Weaknesses.** Packing 1,000–2,000 free-space optical columns, each with a prism at every layer, through a thinned, stacked memory die is the hard part: pitch, alignment, crosstalk, and yield all scale with the channel count. That integration problem is already serious for ordinary optical vias in this field. Option (a) at full width is the most faithful stand-in for the metal bus, and the least realistic to build at that count.

### 8.3 Option (b) — one very fast serialized beam

One source and one path carry the whole word as a stream of bits in time (FIG. 4b). To match the same totals:

- HBM3-class: one channel at 6.554 Tb/s.
- HBM4-class: one channel at 16 Tb/s.

**Strengths.** Only one optical column to align through the stack. The path can be larger and cleaner, which helps the tight loss budget to the top (Section 6.4).

**Weaknesses.** Those per-channel rates are not a realistic build inside a memory stack. Short-reach and silicon-photonic lanes in industry are typically tens of Gb/s, sometimes a few hundred Gb/s per wavelength in published demos; they are not several terabits per second on one in-stack beam. Serialization of a whole 1,024- or 2,048-bit word also adds gather / scatter delay, and a single failure takes down the link. Option (b) is the cleanest optically, and it is rate-limited to the point of being impractical as a sole path.

### 8.4 Hybrid — N parallel channels, each lightly serialized

A middle path (an implementation option): *N* parallel channels, each carrying a short burst of bits. Examples that meet the same totals:

**To match HBM3-class 6.554 Tb/s (819 GB/s):**

| Channels *N* | Rate per channel | Serialization versus a 6.4 Gb/s pin | Comment |
|---|---|---|---|
| 1,024 (option a) | 6.4 Gb/s | 1:1 | Packing-limited |
| 256 | 25.6 Gb/s | 4:1 | In the range of known optical-interconnect lane rates |
| 128 | 51.2 Gb/s | 8:1 | Ambitious, in the direction of faster optical lanes |
| 64 | 102.4 Gb/s | 16:1 | Hard inside a memory stack |
| 1 (option b) | 6.554 Tb/s | 1,024:1 | Not practical |

**To match HBM4-class 16 Tb/s (2 TB/s, JEDEC):**

| Channels *N* | Rate per channel | Serialization versus an 8.0 Gb/s pin | Comment |
|---|---|---|---|
| 2,048 (option a) | 8.0 Gb/s | 1:1 | Even harder packing |
| 256 | 62.5 Gb/s | 8:1 | Same preferred-scale neighborhood as the HBM3 128 × 51.2 Gb/s row |
| 128 | 125 Gb/s | 16:1 | Very hard in-stack |
| 1 (option b) | 16 Tb/s | 2,048:1 | Not practical |

Serialization latency at a light grouping is small next to ordinary DRAM access times (tens of nanoseconds). Example: an 8-bit burst on a 51.2 Gb/s channel takes 8 / 51.2 ns ≈ 0.16 ns. A full-word 1,024:1 serialization is a different story: the electronics, jitter, and a single point of failure become serious.

**Loss.** Full-width (a) means many tight, small apertures and more crosstalk, which fights the already tight budget to the top. A single beam (b) is optically the kindest and cannot carry the rate. A hybrid with fewer, slightly larger channels is the better loss compromise.

**Energy.** Thousands of sources, or one impossible ultra-fast source, are both poor. A hybrid lets one modulator and path be shared across a few bits. The top-of-stack latch (fire only on a change) and, if the paths stay unequal, the short-path assignment and the flip, still apply on top of any of these.

**Integration.** Alignment of prism columns through 8–16 thin dies is unsolved in this write-up, and it gets harder as *N* grows. That is the reason to prefer a smaller *N* until the per-channel rate itself becomes unrealistic.

### 8.5 Recommendation

**Preferred implementation option: a hybrid** — on the order of 100–256 parallel channels, each lightly serialized. A concrete HBM3-class example is about 128 channels at about 50 Gb/s (8:1). A concrete HBM4-class (JEDEC) example is about 256 channels at about 62.5 Gb/s (8:1). Those sizes cut the packing problem by about 8× versus a full-width optical bus, keep the per-channel rate in a range that optical lanes already aim at, and add only a small serialization delay.

**Kept as options, as requested to try both:** (a) a full-width parallel set of 1,024 or 2,048 channels at a pin-like rate, and (b) one serialized beam. (a) is packing-limited. (b) is rate-limited. Neither is the better all-around build.

---

## 9. The flip, and bounces on the shorter path

These two ideas are the, dated 7:10 PM and. The owner first said to, and then offered bounces on the shorter path as the alternative. This section compares them honestly, including using both.

### 9.1 The flip  — the conception

The default assignment puts the more common bit, in general, on the shorter path (drawings: 0 short, 1 long). The **flip** lets that assignment swap for a word or a cycle (FIG. 4c):

- Flip flag *F* = 0: logic 0 takes the short path, logic 1 takes the long path.
- Flip flag *F* = 1: the assignment is swapped (logic 1 short, logic 0 long).

The flag is sent with the word or cycle so the receiver knows how to read the paths. Two ways to choose *F*:

- **Adaptive:** count the bits in the word (or group) and set *F* so the majority value uses the short path. This is the better energy choice.
- **Alternating:** *F* toggles every cycle, with no count. This is simpler, and it is worse for energy when the data already favor one value, because the short path is then given away half the time.

**Engineering note, prior art (not the invention):** a related electrical coding, *bus-invert*, already exists. Stan and Burleson, "Bus-Invert Coding for Low-Power I/O," *IEEE Transactions on Very Large Scale Integration (VLSI) Systems*, vol. 3, no. 1, March 1995, send an invert flag and optionally invert a word to cut the number of transitions (or, in a close variant, the number of 1s) on a metal bus. the flip uses a similar flag-and-swap idea, but it swaps *which optical path* carries which logic value inside the splitting prism, so the majority symbol takes the shorter, lower-loss path. The general method of a polarity flag to save energy is not new. Its use on a short/long optical 0/1 split in this stack is the. A claim should not try to cover bus-invert coding in general.

### 9.2 Energy math for the flip (examples)

If the short and long paths have power transmissions *T*<sub>S</sub> and *T*<sub>L</sub>, a word of *W* bits with *k* ones, and a fixed assignment of 0 to the short path, the source energy for that word scales as

\[
(W - k)/T_S + k/T_L
\]

With an adaptive flip, the number of bits sent on the long path becomes \(\min(k, W-k)\), so at most half the word uses the lossier path, and the majority uses the cheaper one. One flag bit must also be sent.

**Example,** using the same illustrations as Section 6.5: *T*<sub>S</sub> = 0.80, *T*<sub>L</sub> = 0.60, *W* = 8.

| Number of 1s, *k* | Source factor, fixed 0 = short | Adaptive flip (word only) | Bits on the long path after the flip |
|---|---|---|---|
| 0 | 10.00 | 10.00 | 0 |
| 2 | 10.83 | 10.83 | 2 |
| 4 | 11.67 | 11.67 | 4 |
| 6 | 12.50 | 10.83 | 2 |
| 8 | 13.33 | 10.00 | 0 |

The flip helps when ones are the majority (or, if the default were reversed, when zeros are). It never does worse than a fixed assignment on the word itself. The flag is overhead: about 12.5% of an 8-bit group, or about 1.5% of a 64-bit group, plus whatever path the flag itself takes. An alternating flip would not produce the savings in the last two rows; it would only average the two assignments over time.

These savings exist only while the two paths actually differ in loss. That matters in Section 9.4.

### 9.3 Honest verdict: the flip does not close the timing gap

The arrival skew between the two paths is still

\[
\Delta t = n(L_L - L_S)/c
\]

A flip changes *which logic value* travels which path. It does not change the two lengths, so it does not change Δ*t*. In the Section 6.2 example, a 1.5 mm length difference in silicon nitride is about 10 ps of skew. After a flip, that skew is still about 10 ps. FIG. 4c shows the two arrivals still offset.

What the flip *can* do for timing is milder and statistical. Over many bits, 0s and 1s are each sometimes early and sometimes late, so no symbol is systematically the late one. In a serialized stream, an adaptive flip can also keep a long run of the majority value off the long path, which avoids a burst of late bits. That is not the same as a single aligned arrival. The receiver still has two possible arrival times unless the paths are length-matched.

So if "close the gap" means *0 and 1 arrive together*, the flip does not do that. If it means *keep the cheaper path on the common bit, even when the mix changes*, the flip does that well.

### 9.4 Bounces on the shorter path  — the alternative

To actually cancel skew, the two paths need the same *nL*, or leftover skew has to be absorbed at the receiver. The 7:12 PM words put the extra bounces on the *shorter* (faster) path: fold that arm until its delay matches the long arm (FIG. 4d). The extra length is the same formula as Section 6.2,

\[
L_\text{extra} = c\,\Delta t / n
\]

For the 10 ps example in silicon nitride (*n* = 2.0), that is 1.5 mm of extra path on the short arm, which can be a modest TIR gallery (Section 6.2). Then both bits, launched together, arrive together. This is the method that closes the timing gap.

**Honest loss and energy tradeoff.** Delay is *nL*/*c*. Once both arms are designed to the same *nL* in the same material, they have the same propagation delay and, to first order, the same bulk propagation loss. The original reason the common bit was cheaper — a genuinely shorter, lower-loss path — shrinks to leftover differences (scatter from the extra folds, or a messier original long route). Clean TIR can keep that leftover small, which is why bounces still beat an active delay on heat, but it also means there is little loss asymmetry left for the "common bit on the short path" rule, or for the flip, to exploit.

### 9.5 Comparison, and using both

| | Closes per-bit skew? | Optical energy | What it costs |
|---|---|---|---|
| Flip only (paths left unequal) | No. Δ*t* remains. | Yes: the majority bit in a word stays on the genuinely cheaper path. Alternating is weaker than adaptive. | A flag bit, plus a count if adaptive. Receiver must still tolerate two arrival times. |
| Short-path bounces only (equal *nL*) | Yes, if the folds bring *nL* into line. | Timing is closed. The short-versus-long energy advantage mostly goes away. Bounces still avoid a powered delay line. | Area for the gallery; residual scatter; tighter fabrication and temperature care (Section 7.3). |
| Both at full strength | Yes, from the folds, not from the flip. | Little extra energy win once *nL* (and loss) are matched; the flag is then mostly overhead. | The two parts pull in opposite directions: the flip wants a real loss difference, equal *nL* erases most of that difference. |
| Mild combination (fallback) | Partly: folds bring skew inside a receiver window, not necessarily to zero. | Some leftover loss difference can still make an adaptive flip worthwhile. | More moving parts for a smaller, mixed gain. |

### 9.6 Recommendation

**Preferred, if the goal is to actually close the timing gap: bounces on the shorter path (equal *nL*).** That is the 7:12 PM alternative, and it is the method that makes a 0 and a 1 arrive together. It fits the bounce gallery already in the prism, and it still aims at less light and less heat than an active delay.

**Keep the flip as an option.** It is the right tool when the two paths are *left unequal* so the common bit stays cheaper, and leftover skew is handled at the receiver — or when a residual loss difference is left on purpose. It is also how the short-path assignment can follow a changing data mix, which was an open question earlier in the day.

Do not treat a full equal-*nL* fold and a full adaptive flip as if the benefits stack. They solve different problems and partly undo each other. A mild combination (partial fold plus flip) is a fallback, not the preferred story.

**Update, 7:27 PM and.** project asked whether the top storage could be used on the energy-saving (unequal-path) option so the owner could have both lined-up timing and the cooler, cheaper path, and then asked for the best combination of all of this. That combination — unequal short and long paths, with the top latch as the deskew buffer, provided skew stays within one clock period — is now the preferred embodiment. It is written up in Section 10. Short-path bounces (equal *nL*) remain the alternative timing method. The flip remains the energy option for a changing mix. Both are shown as dashed options in FIG. 5.

---

## 10. Preferred embodiment (best mode)

This section is the preferred combination of the dated decisions as of the evening of 12 November 2026, Pacific Time. It is a written-concept "best mode," not a filed application. A later filing would have to disclose the best mode then contemplated (35 U.S.C. 112). Channel counts, materials, and every number below are **implementation options** or **examples with assumptions stated**, not a finished product and not a promise of performance.

### 10.1 What is being combined

The preferred embodiment merges these choices of the:

1. A source at the **base** fires upward on a **free-space** path (no fiber). Power and ground stay metal. The path replaces the vertical **data** TSVs, on the order of 1,000–2,000 wires.
2. Each memory layer has an **angled prism**. Entering light is **split** into a 0-path and a 1-path.
3. The **more common bit stays on the shorter path** (energy savings). The drawings still use 0 = short and 1 = long as the default assignment.
4. **Latching optical storage at the top** does **two jobs** (the  idea): it holds a value until that value changes, so the source fires only on a change; and it is the **deskew buffer**. Bits from the short and long paths **latch on arrival** and are **read out together on a clock edge**, so timing comes out lined up without making the two paths the same length. **Engineering note:** the skew between the two paths must stay within one period of that readout clock (or a set number of periods), or the late bit misses its turn. Latch-based deskew is known generally in electronics. Using *the* top-of-stack optical storage for both jobs — cutting firings and fixing timing — is the combination to claim.
5. Throughput is the **hybrid** of about **128 to 256** light channels side by side, each sending a short burst of bits in a row (Section 8.5). Full-width parallelism and a single ultra-fast beam stay as options.
6. The **flip flag** stays as an **energy option**, for when the mix of 0s and 1s in a word or cycle is the other way around (Section 9).
7. **Bounces on the shorter path** (equal *nL*) stay as the **alternative timing method**, if deskew is not done at the top latch, or if skew would not fit in one clock period (Section 9.4).
8. **Silicon nitride** is the baseline path material (option B, Section 7). **Thin-film lithium niobate** — the electro-optic, no-moving-parts switching prism (option A) — is the alternative. What is and is not "wrong" with that option is in Section 10.4.

The earlier preference for LED / light over laser, and the later mention of one laser at the base, are both still on the record. The preferred embodiment does not silently pick one. The source is a single base emitter per channel (or a small source array), LED or laser still being the open choice (Section 15).

### 10.2 Clean stack-up (FIG. 5)

FIG. 5 is a block diagram of this preferred build. A physical side view of the stack remains FIG. 1. Bottom to top, and in the optical signal path:

| Ref. | Element | Role in the preferred embodiment |
|---|---|---|
| 100 | Base / interface die, on the interposer | Holds the sources, the path-select, and optional flip-flag logic. |
| 110 | Base source and path-select, one per channel, firing upward | Chooses the 0-path or the 1-path (a launch angle or a small entrance modulator in the SiN baseline). Fires when a held top value changes, not all the time. |
| 130 | Power and ground (metal) | Not replaced by light. May also carry some timing or control. |
| 120 | Free-space optical column (air or a solid transparent window; not fiber) | Runs through or beside the stacked dies. Where the prisms sit — cut into each die, in this shared column, or on the edge — is still an open an open question (Section 15). FIG. 1 and FIG. 5 show the shared-column option. |
| 620 | Hybrid channel array, *N* ≈ 128–256, each lightly serialized (example) | Stands in for a wide data bus without 1,000–2,000 separate optical columns and without one impossible terabit beam (Section 8). |
| 201–20N | Stacked memory dies (example: 12 layers) | The memory itself. |
| 210 / 420 | Per-layer angled prism and entry split | Replaces the data TSVs at that layer; splits the entering beam into a 0-path and a 1-path. |
| 430 | Shorter 0-path (default; the common bit) | Lower loss; used for the more frequent value. |
| 440 | Longer 1-path (default) | The other value. Paths stay unequal on purpose, so the common bit stays cheaper. |
| 300 / 306 | Latching optical storage at the top | Holds until changed; latches each arrival; reads the word out together on the clock; sends a fire-on-change command back to 110. |
| 610 | Readout clock (a common edge) | Releases the latched short-path and long-path bits together. |
| 220 | Per-layer detector (implementation option) | Still optional; whether every layer has its own detector is not fixed. |
| 530, 540, 480 | Flip flag; short-path folds; TFLN electro-optic prism | Dashed in FIG. 5. Not required in the preferred build. |

Signal order, in plain terms: the base source fires a bit on one channel, already aimed at the 0-path or the 1-path. The beam travels up the free-space column. At each layer the prism can tap or pass light. The two path lengths are different, so the two values do not arrive at the same instant. At the top, each bit is stored as it lands. On the next tick of clock 610, the held bits are read together, so the timing comes out even. If a held value has not changed, the source is not fired.

### 10.3 Per-bit energy and loss budget (examples, assumptions stated)

All numbers in this subsection are **examples**. They are not measured on a device, and they are not a promise of performance. They use the same planning figures as Sections 6, 8, and 9, gathered here so the preferred build can be sized in one place.

**Example assumptions, unless a row says otherwise:**

- Wavelength: 1,550 nm. Silicon nitride path index *n* = 2.0 (Section 6.1). Speed of light *c* = 299,792,458 m/s.
- Stack: 12 memory layers. Faces are anti-reflection coated. Per-layer leftover insertion: 0.3 dB (a mid-range planning figure from Section 6.4).
- Paths left unequal: illustration transmissions *T*<sub>S</sub> = 0.80 (short) and *T*<sub>L</sub> = 0.60 (long), the same 1.0 dB versus 2.2 dB example as Section 6.5. Default assignment: logic 0 on the short path, logic 1 on the long path. Example probability of a 0: *p* = 0.70.
- Example length difference: 1.5 mm of SiN path, so skew Δ*t* = *n*(*L*<sub>L</sub> − *L*<sub>S</sub>)/*c* ≈ 10.0 ps (Section 6.2).
- Throughput example, HBM3-class (Section 8): *N* = 128 channels at 51.2 Gb/s, 8:1 serialization. The twin HBM4-class (JEDEC) example is *N* = 256 channels at 62.5 Gb/s. The budget below uses the 128-channel, 51.2 Gb/s case unless noted.
- Average hold time at the top latch: *D* = 8 bit-times (an illustration — real data locality would set *D*). The latch may still need a small hold light or electrical bias (Section 14, item 7).
- Flip flag: off in the baseline preferred build. When used, an adaptive flag on a 64-bit group is about 1.5% overhead (Section 9.2).

**Loss, base to top (from Section 6.4):**

| Per-layer leftover insertion (example) | Loss, base to top, 12 layers | Power remaining at the top, if no other loss |
|---|---|---|
| 0.2 dB | 2.4 dB | ~58% |
| 0.3 dB (preferred-build planning figure) | 3.6 dB | ~44% |
| 0.5 dB | 6.0 dB | ~25% |
| 1.0 dB | 12.0 dB | ~6% |

At the 0.3 dB planning figure, a little under half the launched power is left at the top if nothing else is lost. Beam spread, misalignment, and uncoated gaps would make this worse. That is why the preferred build keeps the paths themselves low-loss (SiN baseline) and why the top latch, which already sits where the light is weakest, also cuts how often the source must light the whole column.

**Optical source energy, for the bits that are actually sent.** If the detector needs a minimum received energy *E*<sub>rx</sub>, the source must launch about *E*<sub>rx</sub>/*T* on that path. With only one path used per bit, the average source factor is *p*/*T*<sub>S</sub> + (1 − *p*)/*T*<sub>L</sub> when 0 is on the short path:

| Case (example, *T*<sub>S</sub> = 0.80, *T*<sub>L</sub> = 0.60) | Average source factor | Compared with the assignment at *p* = 0.70 |
|---|---|---|
| Preferred assignment, *p* = 0.70 | 1.375 | — |
| Same paths, assignment reversed | 1.542 | about 11% more optical energy |
| Equal usage, *p* = 0.50 | 1.458 | about 6% more than the *p* = 0.70 preferred case |
| Preferred assignment, *p* = 0.90 | 1.292 | further saving if zeros are even more common |

These figures are on *optical* energy for bits that are sent. They vanish if the two paths are length-matched so thoroughly that the loss difference goes away (Section 9.4). That is one reason the preferred build **leaves the paths unequal** and does the lining-up at the top latch, rather than folding the short path until *nL* is equal.

**Duty cycle from the top latch.** If a held value stays put for an average of *D* bit-times, the source is on about 1/*D* of the time (plus whatever hold power the latch itself needs). For the illustration *D* = 8, that is about one firing in eight, a larger saving than the short-path assignment. The two savings stack: unchanged bits do not fire the source, and when a bit does fire, the common value takes the cheaper path.

The flip flag is not required for this budget. It is the option to keep the cheaper path on the majority bit when a particular word is mostly 1s instead of 0s.

**Skew versus the readout clock (the one hard timing limit).**

| Clock used for readout at 300 (example) | Period | 10 ps example skew, as a fraction of that period | Margin |
|---|---|---|---|
| Channel bit clock at 25.6 Gb/s (4:1, 256 channels, HBM3-class) | 39.1 ps | ~26% | Comfortable if alignment holds |
| Channel bit clock at 51.2 Gb/s (8:1, 128 channels) | 19.5 ps | ~51% | Under one period, but tight |
| Channel bit clock at 62.5 Gb/s (8:1, 256 channels, HBM4-class JEDEC) | 16.0 ps | ~63% | Under one period, tighter still |
| Word / group clock after 8:1 serialization at 51.2 Gb/s | 156 ps | ~6% | Ample |

**Engineering note, not the invention:** a word- or group-rate clock at the latch is the more comfortable readout edge in these examples, because the 10 ps illustration already uses up about half of a 51.2 Gb/s bit period. The rule the owner needs to keep is the one already stated: skew must stay within one period of whatever clock releases the latches. If a later layout makes the length difference much larger, either the clock period has to grow, or the alternative — short-path folds that equalize *nL* — has to be used, at the cost of most of the short-path energy advantage.

This budget is **not** a comparison with today's metal HBM energy per bit. That comparison would need a real design and measurements. It only sizes *the* optical path under the assumptions above.

### 10.4 The lithium niobate "no moving parts" option — what is and is not wrong with it

project asked, option. Nothing is broken about it, and it is still in this document as a real alternative (FIG. 2, electrodes 480; FIG. 5, dashed block 480; option A in Section 7.1). It was not chosen as the *baseline* because, for the stated goals of less light and less heat in a memory stack, passive silicon nitride paths are the better all-around starting point. The honest tradeoffs are these.

**What it is.** The prism body is thin-film (or bulk) lithium niobate. A small voltage on electrodes uses the Pockels effect to change the refractive index and steer or switch the entering beam onto the 0-path or the 1-path. The prism itself is the switch. There are no moving parts — no MEMS mirror, no mechanical shutter, nothing to fatigue by flexing. Devices in this material family are known to be fast (many published modulators run at many gigahertz).

**Where it wins.**

- It is the closest build to "the prism does the 0/1 choice," which is how the owner first described the encoding.
- No moving parts, so there is nothing to wear out mechanically, and it is a better fit than MEMS for shock, vibration, or a sealed stack.
- Switching can be very fast, which helps if a channel is heavily serialized, and it is the natural base for the on-the-fly reconfiguration option in Section 11.
- The same crystal or film can also hold a bounce gallery, if that alternative timing method is used.
- High index, so total internal reflection is relatively easy to keep inside the prism.

**Where it costs, compared with the SiN baseline.**

- **Integration.** Lithium niobate is harder to put next to a DRAM / HBM process than silicon nitride. SiN is a standard photonic-foundry material on silicon. Thin-film LN is real and improving, but it is a different, less familiar integration path beside thinned memory dies. This is the biggest practical objection, not a physics failure.
- **Electrodes and drive.** It needs electrodes on or beside the prism and a drive voltage for every bit (or every symbol) that is switched. That is more electrical I/O and more driver energy than a path-select at the single base source. The "no moving parts" advantage does not mean "no electrical parts."
- **Optical loss.** Published thin-film LN waveguide losses are typically a little higher than good SiN (on the order of 0.2–0.5 dB/cm in wafer-scale or foundry reports cited in Section 6.3, versus good SiN often in a similar band but with a lower typical floor, including the 0.157 dB/cm SiN example there). Uncoated LN also reflects more at an air face than SiN (about 0.66 dB versus 0.51 dB per face, Section 6.3), so both want coatings, and LN wants them slightly more. On a path up twelve layers, small extras add up, and the top is already the dimmest place.
- **Thermal drift and related optical care.** LN is more temperature-sensitive than SiN. Its index, and therefore any bounce-tuned delay, drifts more with heat. It can also show photorefractive behavior at higher optical power. It is birefringent: the two polarizations do not see the same index, so delay matching has to be done carefully. A data-center stack already sits next to a hot GPU, so this matters.
- **Cost and access.** Thin-film LN wafers and foundry runs are, today, typically more expensive and less widely available than SiN. For a first build, SiN is the more practical material to try to buy and process.

**Bottom line, in plain words.** The no-moving-parts lithium niobate prism is a strong alternative, not a rejected idea. It wins if required the prism body itself to be the switch, or if a later high-performance version needs very fast, electrically steered paths (Section 11.1). It loses, as a baseline, on integration next to memory, on extra electrodes and drive, on a bit more optical loss, on temperature care, and on cost. That is why the preferred embodiment uses passive SiN paths with the 0/1 choice made at the base source or a small entrance modulator, and keeps the LN prism on the dashed line in FIG. 5.

### 10.5 Options kept beside the preferred build

- **Flip flag (530).** Use it when the paths stay unequal and a word or cycle may have a majority of the value that is usually rare. Adaptive counting is the better energy choice; alternating is simpler and weaker (Section 9).
- **Short-path folds (540).** Use them if the top latch is not the deskew, or if skew would not fit in one clock period. This closes timing by equalizing *nL*, and it mostly gives up the short-path energy advantage.
- **TFLN electro-optic prism (480).** Use it when the prism itself should be the switch, as in Section 10.4 and Section 11.1.
- **Full-width parallelism, or one serialized beam.** Kept because requested to try both. Neither is the better all-around build (Section 8).

Do not treat a full equal-*nL* fold and the preferred latch-deskew-plus-unequal-paths build as if the energy benefits stack. They are alternatives for the timing job.

### 10.6 Later preferred variant, kept beside this best mode

At 7:41 PM, 7:48 PM, 8:07 PM, and the same evening, project added per-layer color coding, a 3,000-bit base width, a hybrid shaft-then-edge route, and a faster shaft laser with few or no parallel channels in the elevator and side-by-side channels at the top. Those are written up as a **preferred variant** in Section 17, with FIG. 6. At requested to combine everything into a product family of five commercial, five private, and five military widths; that family, which uses the Section 17 route as its recommended packing (with this section as the C-2000 fallback), is Section 18, with FIG. 7. **This Section 10 combination remains the fallback best mode**, per the direction to try the new route and, if it is." This section is not rewritten to match the later width or the later route.

---

## 11. Advanced / high-performance embodiments

These are **implementation options that extend the architecture**. They are aimed at harder settings — defense electronics, large supercomputers, and space-grade gear — where cost, integration difficulty, or special qualification may be acceptable in return for more speed, more layers, a tougher environment, or a path that is harder to probe.

They are **not** new inventive concepts on record beyond the request to include more advanced versions for "top secret" use. Each option below uses known techniques (wavelength multiplexing, radiation-hardened parts, cryogenic photonics, tamper detection, reconfigurable optics) *on top of* the stack. A claim should not try to cover those known techniques in general. They are also **not** a claim that any of this is classified, secret, or export-controlled. Section 11.8 states the honest legal limits, including secrecy-order review and that a lawyer should check export rules if the owner markets to defense.

### 11.1 Thin-film lithium niobate as a fully electro-optic prism

Every (or many) prism in the stack is a TFLN electro-optic body. A voltage selects the 0-path or the 1-path at the prism, with no moving parts. This is option A, taken further than a single entrance switch: path choice, and if wanted a modest analog steer, can happen at each layer.

**Why it can matter in a high-performance setting.** Switching can be very fast. There is no MEMS fatigue. The same electrodes can support the on-the-fly reconfiguration of Section 11.7. For a sealed, high-shock, or space package, "no moving parts" is a real advantage.

**Cost.** All of Section 10.4 applies, and is heavier if every layer has electrodes: more drive lines up the stack, more heat from drivers, harder integration, and more thermal and birefringence care. This is a premium build, not the preferred commercial baseline.

### 11.2 Wavelength multiplexing per channel

Several colors (wavelengths) share one prism column, so one physical channel carries more than one stream at once. This is a known method in optical communications (wavelength-division multiplexing). It could raise the bandwidth of the 128–256-column hybrid without adding that many more columns, which helps the packing problem in Section 8.

**Honest prior-art care.** Samsung US9449653B2 already uses *wavelength-selective* taps so that each memory layer takes only its assigned color from a shared vertical path. That is close in spirit, even though it is not the 0/1 prism split and is not the top latch. A lawyer would have to distinguish a WDM-enhanced version of *the* 0/1 splitting prism from Samsung's per-layer color taps. This option should not be described as if "using more than one color in a memory stack" were new.

**Cost.** Each column needs a way to combine and separate colors (filters, gratings, or other multiplexers), a more tightly specified source (usually a laser, which bears on the still-open LED-versus-laser choice), and tighter temperature control. It also makes the loss budget and the receiver more complicated.

### 11.3 Radiation-hardened optical latches

The top-of-stack latching cells, and the photonic parts they sit with, are built and qualified to tolerate ionizing radiation (total dose, and single-event effects) at levels expected in space or in some military environments. The system combination is still the: the cells sit at the top, hold until changed, fire the source only on a change, and deskew arrivals. The cell internals and shielding are a known radiation-hardening task.

**Cost.** Qualified parts, shielding, and testing are expensive. Some photonic materials and some electronic assist circuits are more radiation-tolerant than others; that choice would have to be engineered and tested, not assumed. This write-up does not pick a part number or a dose rating.

### 11.4 Cryogenic operation

The stack, or the optical path and latches, is designed to run at cryogenic temperatures (for example in a space instrument, or next to a cryogenic computer). Lower temperature can cut some optical loss and some detector noise, and it can change how modulators and latches behave. Silicon photonics and lithium niobate devices have both been studied in the cold; that literature is a starting point, not a result for this stack.

**Cost.** Packaging, fiber-free alignment that still survives thermal contraction, and heat leaks from the nearby electronics are hard. This is not a substitute for ordinary data-center cooling, and it is not a use of the Pykrete material inside the package. Those are different problems. A cryogenic embodiment is a special-purpose build.

### 11.5 Taller three-dimensional stacks (many more layers)

The same architecture is used in a stack that is substantially taller than a typical commercial HBM stack — more memory layers, so the path from the base to the top is longer and dimmer. The top-of-stack latch and the low-loss SiN baseline become more important, not less, because Section 6.4's loss budget grows with every layer. At 0.3 dB per layer, 12 layers leave about 44% of the power; 24 layers would leave about 19%; 32 layers about 11%, before other losses.

**Cost.** Alignment of many thin dies is already unsolved in this write-up at 8–16 layers. It gets harder as the stack grows. If the top is too dim, an engineering fallback is a mid-stack optical assist or a second source, which adds heat and parts and is not part of the preferred "one source at the base" picture. Yield and mechanical stability are open risks.

### 11.6 Tamper-evident, hard-to-probe optical paths

The free-space path is hard to listen to with an ordinary electrical probe, because the data are not on metal data TSVs. A high-performance option is to add a monitor that watches the expected received power, timing, or path integrity, and flags a disruption — for example an object inserted into the column, a shift in alignment, or an unexpected tap. The path can also be packaged so that opening the stack breaks an optical or mechanical seal.

**Honesty.** This is not a claim that the path is impossible to intercept, or that it is a complete security system. Optical side-channels and clever taps exist in the wider literature. The option is "harder to probe than a metal bus, and able to raise an alarm if the path is disturbed," not "unbreakable." Known tamper-evident packaging and power-monitor methods should not be claimed in general; only their use on this intra-stack free-space path.

### 11.7 On-the-fly path reconfiguration

The 0/1 assignment, or the routing among the parallel channels, can be changed during operation — around a failed column, away from a degraded layer, or, in a security setting, away from a path that is suspected of being disturbed. The flip flag (530) is already a limited form of 0/1 reassignment, for energy. A high-performance version generalizes that idea to routing. The TFLN electro-optic prism (Section 11.1), or the path-select at the base, is a natural actuator, because it can switch without moving parts.

**Cost.** Control logic, a map of working channels, and extra drivers. Reconfiguration also has to stay inside the same skew-and-loss rules as the preferred build. This should not be claimed as if reconfigurable optical networks in general were the invention.

### 11.8 Secrecy orders, selling, and export rules (honest limits)

If a U.S. patent application might be detrimental to national security, the Patent Office can send it for review and a **secrecy order** can be imposed under **35 U.S.C. 181**. While an order is in force, the application is not published and a patent is not granted, and the owner can be restricted from disclosing the invention. That can **delay or block licensing and selling**. There is a separate statute about compensation in some cases (35 U.S.C. 183), which is a legal matter for a lawyer, not a promise of payment.

A filing that is written heavily as a defense or "top secret" design is more likely to draw that review than a commercial memory-stack application. That does not mean the owner should hide embodiments. It does mean the owner and a lawyer should decide, before filing, whether the preferred commercial build and these high-performance options belong in one application or are better split, and whether any defense-only detail should stay unpublished as a trade secret instead.

This document **does not** claim that the idea is classified, and it **does not** claim that the idea is controlled under the International Traffic in Arms Regulations (ITAR) or the Export Administration Regulations (EAR). If the owner markets a design, a data package, or a license to defense or to foreign buyers, **a lawyer should check ITAR and EAR** for that particular sale and that particular technical data. No such determination is made here.

---

## 12. Draft claim angles, and distinction from the closest prior art

These are ways to describe what project already conceived, not new inventive concepts and not finished claims. A lawyer would draft real claims after reading the cited patents in full. Do not hang a claim on a known piece by itself.

### 12.1 Suggested angles

These are draft angles, not finished claims. Angle 1 is written on the preferred embodiment (Section 10). Angles 2–14 are dependents, including the alternatives already on the record and the advanced implementation options of Section 11. Angles 15–18 are the later preferred variant of Section 17. Angle 19 is a second independent, written on the unified product-family design of Section 18. Angles 20–22 are dependents for the 2,000–3,000-bit width range and for private-tier and military-tier features. Angles 23–26 (Section 19.6) are the improved source and material arrangement — external comb, fiber only to the base, silicon nitride tower, thin-film lithium niobate only at a few shaft switches — limited to the combination, and must not be drafted to cover external lasers, comb sources, fiber-fed memory packages, or silicon nitride / lithium niobate photonics in general. Angles 27–28 (Section 20.6) extend the logical width range to about 4,096–8,192 bits and add a narrow, implementation-option dependent on how that width is carried to a processor; they must not be drafted to cover a 4,096- or 8,192-bit memory interface, serial D2D, or optical GPU I/O in general. Angles 29–32 (Sections 21.5 and 22.7) extend the logical width range to about 8,192–16,384 bits and add narrow, implementation-option dependents for each of the three co-equal preferred placements (standalone stack, on-GPU stacking with an interlayer optical die, and a beside-GPU optical hop); they must not be drafted to cover a 16,384-bit interface, 32-wavelength WDM, 3D DRAM-on-logic, zHBM, or co-packaged optics in general. A lawyer would draft real claims after reading the cited patents in full. Do not hang a claim on a known piece by itself. Do not draft the advanced or military dependents so broadly that they cover wavelength multiplexing, radiation hardening, cryogenic photonics, tamper-evident packaging, or reconfigurable optics in general.

**Independent (best mode).**

1. A stacked memory device in which the vertical data interconnects between memory layers are a free-space optical path, with a source at the base firing upward, and an angled prism at a memory layer that splits entering light into a first (0) path and a second (1) path, the more frequently used logic value being assigned the shorter optical path, the path replacing electrical data TSVs, while power and ground remain electrical; the free-space path being arranged as a hybrid of a plurality of parallel optical channels, each channel carrying a serialized group of bits, so as to stand in for a wide electrical data interface (on the order of 1,000–2,000 data wires; about 128–256 channels in the examples); further comprising latching optical storage at the top layers of the stack that (a) holds a logic state until that state is changed (not refresh-based), the source being configured to emit when a stored value changes rather than continuously, so as to reduce source duty cycle, wear, and heat, the top placement being the part of the stack that receives the weakest light, and (b) latches a received bit on arrival from the shorter or the longer path and reads latched bits out together on a clock edge, thereby deskewing the two paths, the arrival skew being within one period of that clock.

**Dependents — alternatives already on the record, and baseline materials.**

2. The device of angle 1, in which a path includes a folded or bounce segment of total-internal-reflection surfaces configured so that added internal reflections increase the optical delay for timing, without an active delay element. In one form (the 7:12 PM alternative), the extra folds are on the shorter / faster path so that the 0-path and the 1-path have substantially the same optical path length *nL* and the two arrivals are brought together. This is the alternative timing method when deskew is not done at the top latch, or when skew would not fit in one clock period.

3. The device of angle 1, further comprising a path-assignment flip: a flip flag sent with a word or cycle, the flag causing the assignment of logic 0 and logic 1 to the short path and the long path to swap, either adaptively (so the more common value in that word or cycle takes the shorter path) or by alternation. This is the energy option when the mix of bits changes. Do not draft this angle so broadly that it covers electrical bus-invert coding in general (Stan and Burleson, 1995; see Section 9.1).

4. The device of angle 1, in which the 0-path and the 1-path are passive low-loss paths (for example silicon nitride), and path selection is performed at the source or at an entrance modulator. This is the preferred-embodiment baseline material.

5. The device of angle 1, in which the prism is an electro-optic lithium niobate body (including a thin-film body) whose applied voltage selects the 0-path or the 1-path, with no moving parts. This is the alternative path-select / no-moving-parts option.

6. The device of angle 1, in which the free-space optical path is instead arranged as a full-width set of parallel optical channels, or as a time-serialized stream on one channel (the two extremes requested to try, kept as options).

**Dependents — advanced / high-performance options (Section 11). Limit each one to this architecture.**

7. The device of angle 5, in which a plurality of the per-layer prisms are thin-film lithium niobate electro-optic bodies, so that path selection can be made at more than one layer, still with no moving parts.

8. The device of angle 1, in which a channel carries a plurality of wavelengths (wavelength-division multiplexing) so that more than one stream shares a prism column. A lawyer must distinguish this from Samsung US9449653B2, which already uses wavelength-selective taps so that each memory layer takes an assigned color. Do not claim "using more than one color in a memory stack" in general.

9. The device of angle 1, in which the latching optical storage is radiation-hardened, or is packaged with shielding, for operation in a radiation environment (for example space or a military setting). Do not claim radiation-hardened photonics or memory in general.

10. The device of angle 1, configured for cryogenic operation of the optical path, the latches, or the stack. Do not claim cryogenic photonics in general.

11. The device of angle 1, in which the stack includes substantially more memory layers than a conventional high-bandwidth memory stack, the top-of-stack latching storage and the low-loss path being used as the light at the top becomes weaker.

12. The device of angle 1, further comprising a monitor or seal that detects a disruption of the free-space optical path (for example an unexpected change in received power, timing, or alignment, or the breaking of a package seal), so that the path is tamper-evident and harder to probe than a metal data bus. Do not claim tamper-evident packaging or optical-power monitors in general.

13. The device of angle 1, in which the assignment of paths, or the routing among the parallel channels, can be reconfigured during operation (for example around a failed or degraded channel). The flip flag is a limited form of 0/1 reassignment; this angle is the broader routing option. Do not claim reconfigurable optical networks in general.

14. (Implementation detail, not required.) The readout clock of angle 1 is a word- or group-rate clock after serialization, rather than the fastest bit clock, so that the one-period skew budget is more comfortable.

**Dependents — preferred variant of Section 17 (color, 3,000-bit width, hybrid routing). Angle 1 remains the fallback best mode. Do not draft the color-coding angle so that it covers per-layer wavelength taps in a memory stack in general.**

15. The device of angle 1, in which the free-space optical path is a hybrid route: a central shaft (elevator) through the lower approximately one-third of the stack, a transition prism that redirects the path, and edge columns along the outside of the stack for the upper approximately two-thirds.

16. The device of angle 15, in which a high-rate source on the shorter path is arranged with few or no parallel physical channels in the lower shaft, and in which the transition prism fans the shaft path out into a larger number of side-by-side channels on the edge columns (including by wavelength demultiplexing and/or deserialization), the edge channels feeding the top latching storage.

17. The device of angle 1 or 15, in which each memory layer is assigned a wavelength, and that layer's angled prism is configured to couple its assigned wavelength and to pass others (color coding, up to 16 layers in the examples). Claim this only in combination with the short/long 0/1 prism split and the top latching storage. A lawyer must distinguish this from Samsung US9449653B2, which already uses wavelength-selective taps so that each memory layer takes an assigned color. Do not claim "a color per layer in a memory stack" in general.

18. The device of angle 1 or 15, in which the base / interface presents a data width of about 3,000 bits per stack (an example total of about 3 TB/s at 8 Gb/s per bit). The 3,000-bit figure is the chosen width; the 8 Gb/s rate is the HBM4 example rate, not a measured device rate. Angle 20 generalizes this to the 2,000–3,000-bit family, including 2,250 (confirmed).

**Independent — unified product-family design (Section 18).**

19. A stacked memory device in which the vertical data interconnects between memory layers are a free-space optical path, with a source at the base firing upward, and an angled prism at a memory layer that splits entering light into a first (0) path and a second (1) path, the more frequently used logic value being assigned the shorter optical path, the path replacing electrical data TSVs, while power and ground remain electrical; further comprising latching optical storage at the top layers of the stack that (a) holds a logic state until that state is changed (not refresh-based), the source being configured to emit when a stored value changes rather than continuously, and (b) latches a received bit on arrival from the shorter or the longer path and reads latched bits out together on a clock edge, thereby deskewing the two paths, the arrival skew being within one period of that clock; in which the free-space path is a hybrid route with a central shaft (elevator) through the lower approximately one-third of the stack, a transition prism that redirects the path, and edge columns along the outside of the stack for the upper approximately two-thirds, a high-rate source being arranged on the shorter path in the shaft with few or no parallel physical channels relative to the edge, and the transition prism fanning the shaft path out into a larger number of side-by-side edge channels that feed the top latching storage; and in which each memory layer is assigned a wavelength, that layer's angled prism being configured to couple its assigned wavelength and to pass others (color coding), this wavelength assignment being claimed only in combination with the short/long 0/1 prism split and the top latching storage, and optionally used so that a plurality of those wavelengths also carry parallel data streams in the shaft. Silicon nitride is the baseline path material; a thin-film lithium niobate electro-optic prism, and a path-assignment flip or short-path folds, remain options as in angles 2, 3, and 5. A lawyer must distinguish the color-coding element from Samsung US9449653B2. Do not claim "a color per layer in a memory stack" in general.

**Dependents — product-family widths and tiers (Section 18). Limit the private and military angles to this architecture. Do not claim the known techniques they use in general.**

20. The device of angle 1 or 19, in which the base / interface presents a data width in the range of about 2,000 to about 3,000 bits per stack, or greater, including example widths of 2,000, 2,250, 2,500, 2,750, and 3,000 bits. The 2,250-bit width is confirmed (written "2225"). The per-bit rate is an example (8 Gb/s in the commercial tables; 11 Gb/s and 10 Gb/s in the private and military tables) and is not a measured device rate.

21. The device of angle 19 or 20, configured as a private high-performance tier (for example a supercomputer or AI-lab build): a higher per-bit rate than a military-tier device of the same width, optional thin-film lithium niobate electro-optic prisms as path-select, optional use of a plurality of wavelengths as packed data streams in the shaft, a stack that may include more memory layers than a conventional high-bandwidth memory stack, and optional cryogenic operation of the optical path, the latches, or the stack. Do not claim thin-film lithium niobate modulators, wavelength packing, taller stacks, or cryogenic photonics in general.

22. The device of angle 19 or 20, configured as a military or hardened tier: radiation-hardened or shielded latching optical storage, a monitor or seal that detects a disruption of the free-space optical path so that the path is tamper-evident, operation over an extended temperature range, and redundant or reconfigurable optical channels (including spare shaft or edge lanes) for rerouting around a failed or degraded path, at a modest reduction in per-bit rate relative to a private-tier device of the same width. Do not claim radiation-hardened photonics, tamper-evident packaging, extended-temperature qualification, or reconfigurable optical networks in general. This angle is not a claim that any embodiment is classified or export-controlled; a lawyer should check ITAR and EAR before marketing to defense (Section 11.8).

Angle 1 is the combination to protect as the fallback preferred embodiment (Section 10). Angles 2 and 3 are the recorded alternatives for timing and for a changing energy mix, and should not be required together with each other, or required as if they replaced the latch deskew in angle 1. Angles 4 and 5 are the two material / path-select builds. Angles 7–13 are optional high-performance dependents and should stay narrow. Angles 15–18 are the later preferred variant (Section 17) and should be drafted so that the Section 10 build remains available if the hybrid route is not used. Angle 19 is the unified Section 18 design (hybrid route plus color, with the top latch doing both jobs), which remains available as the alternative family. Angles 20–22 are the width range and the private / military tier options; they should stay narrow, and a first filing can emphasize 19–21, with 22 described generally, because of secrecy-order risk (Section 18.4). Angles 23–26 are the Section 19 improved build of that same combination; a first filing can emphasize 19 and 23 together, with 24 as a preferred source form. Do not draft 23–26 so that they cover an external or comb laser, a fiber-fed memory package, or silicon nitride / lithium niobate photonics standing alone (Section 19.3). Angles 27–28 are the Section 20 high-width range and a narrow GPU-hop option, now for that alternative family; a first filing can keep 27 and 28 available and narrow. Angles 29–32 are the preferred 8,192–16,384-bit range and the three co-equal placement dependents (standalone, on-GPU, and beside-GPU); a first filing can add 29 with 30, 31, and 32 to 23, and should keep 30–32 narrow. Angles 20 and 26 remain available for the alternative 2,000–3,000-bit families.

### 12.2 How this is different from the closest patents already in the notes

This is a distinction for claim drafting, not a finding that those patents are cleared or that no closer art exists. The searches were modest Google Patents and web passes only.

**Samsung US9449653B2** (granted 20 September 2016). A stack of memory chips shares a vertical optical path in a through-via (free space, a buried transparent fill, or a fiber / waveguide). Each layer has a *wavelength-selective* coupling (including a semitransparent or holographic mirror) that taps only its assigned color, plus an optical-electrical converter. Electrical vias remain. It is the closest "per-layer tap on a vertical optical path through a memory stack." It does not teach per-layer prisms that split a beam into a 0-path and a 1-path, does not assign the more common bit the shorter path, does not use a bounce gallery for timing of those two paths, does not place latching storage at the top so the source fires only when a held value changes, and does not use such top storage as a deskew buffer for a short/long 0/1 split. the 7:41 PM color coding now uses a wavelength per layer as well. That element, standing alone, is close to Samsung's taps. The claim angle (Section 12.1, angle 17) is only the combination with the 0/1 splitting prisms, short/long assignment, hybrid shaft-to-edge route, and top latch. A lawyer should read Samsung's figures in full before relying on that distinction. Using the same 16 layer colors as a throughput multiplier in the shaft (Section 17.4, Table C) makes this art closer still, and that packing option should be described narrowly or left as an implementation example.

The hybrid shaft-to-edge route (angles 15 and 16) and the 3,000-bit width (angle 18) were not found, in the earlier modest passes, as a combination with the prism split and top latch. "Not found here" is not "does not exist." A mid-stack optical handoff, edge optical vias, and a wider-than-HBM interface are each the kind of thing a deeper search should look for before filing.

**Micron US20240268131A1** (filed 4 January 2024, published 8 August 2024, pending). An HBM-style stack with optical vias (hollow, filled, or multicore fiber), emitters (LED or laser, including microLED) and photodetectors on the dies, and some reflectors / MEMS mirrors, including a side-mounted interface. Power stays electrical. Closest recent "optical vias inside an HBM stack." The turning elements are vias and mirrors, not a 0/1 splitting prism with a short/long assignment and a bounce timing path, there is no top-of-stack latching buffer that lets the base source fire only on a change, and no such buffer used to deskew a short/long 0/1 prism split.

**Freescale US9094135B2** (granted 28 July 2015). A die stack shares one laser. Unmodulated light is routed through optical TSVs and 45-degree mirrors (some partially reflective); each receiving die modulates its own share. Electrical TSVs remain. This is optical TSVs plus micromirrors, often with in-plane waveguides. The 0s and 1s are made by per-die modulators, not by a prism split into a short 0-path and a long 1-path, and there is no hold-until-changed storage at the top of the stack.

**Wisconsin Alumni Research Foundation US20260177883A1** (filed 20 December 2024, published 25 June 2026, pending). Photonic SRAM: a bistable cell that holds without refresh, written by optical set / reset, usually with a holding / powering laser. This is a memory-cell architecture. It is not cells placed at the top of an HBM-style stack as a change-only buffer for an intra-stack source.

**Sandia US7787719** (U.S. Department of Energy). An optical data latch: cross-coupled optical logic that stores one bit until set or reset, typically with a holding light and a bias. A known latch circuit, not the system combination of a base-fired, prism-split HBM-style stack with top-placed, fire-on-change storage.

**Other nearby art already in the notes, not to be claimed by itself:** Lightmatter US11367711B2 (optical die on a memory stack; intra-stack links stay electrical; two-level intensity signaling is old); TSMC US12210188B2 (prisms in a package wiring layer between side-by-side chips, with edge fiber); Avicena and related LED / free-space links between chips, not per-layer prisms inside the stack; ordinary on-off keying / two light levels; burst-mode or duty-cycled lasers in communications, which are not the same as a top-of-stack latch that holds a bit so an intra-stack source fires only on a change; bus-invert and other polarity-flag energy codes on electrical buses (Stan and Burleson, 1995), which are not a short/long optical path assignment in this stack.

The room, if any, is in the *combination*: per-layer angled prisms on a free-space path replacing the data wires, a 0/1 split with the more common bit on the shorter path, bounce / folded timing without an active delay — including, as the later alternative, folds on the shorter path to equalize arrival — latching storage at the top so the base source fires only when a value changes and, in the preferred embodiment, so those same cells also deskew the unequal paths by latching on arrival and reading out on a clock edge, a path-assignment flip with a flag so the common bit in a word or cycle can stay on the short path, and a parallel, serialized, or hybrid optical channel arrangement to stand in for a wide data bus. It is not in "use light in or near HBM," "optical vias," "two light levels," "a 45-degree mirror," "an optical latch," "latch-based deskew," "parallel optical channels," "wavelength multiplexing in a stack," or "bus-invert coding" standing alone. The advanced dependents in Section 12.1, angles 7–13, are known techniques applied to this architecture and are even narrower.

A later pass the same evening (Section 19.3) also opened Ayar Labs US11700068B2 (a remote comb or multi-wavelength optical power supply feeding a physically separate electro-optical chip, including in a package that may hold HBM electrically), the CW-WDM MSA / ELSFP class of external multi-wavelength lasers, US20250355171A1 (laser-source chips adjacent to memory stacks on an optical interposer), and US20250258606A1 (a remote continuous-wave laser that may reach a photonic memory interface by fiber). Those references occupy external / comb / fiber-fed *sources* and nearby memory-package placement. They do not teach the short/long prism split, top latch, or hybrid shaft-to-edge route. They do mean that angles 23–26 must stay on the combination, not on the source placement by itself.

A lawyer should read Samsung US9449653B2 and Micron US20240268131A1 in full, including the via / mirror / hollow-cavity figures, and should also read US11700068B2, US20250355171A1, US20250258606A1, and Freescale US9094135B2 on the shared or remote source, and should search older optical-TSV and 3D-stack optical-interconnect art more deeply than the passes already done, before any filing.

---

## 13. Sources for the material figures

- I. H. Malitson, "Interspecimen comparison of the refractive index of fused silica," *J. Opt. Soc. Am.* 55, 1205 (1965). Sellmeier equation at 20 °C; *n* ≈ 1.444 at 1,550 nm.
- D. E. Zelmon, D. L. Small, and D. Jundt, "Infrared corrected Sellmeier coefficients for congruently grown lithium niobate and 5 mol. % magnesium oxide–doped lithium niobate," *J. Opt. Soc. Am. B* 14, 3319 (1997). Congruent LN at 21 °C: *n_o* ≈ 2.211, *n_e* ≈ 2.138 at 1,550 nm.
- Silicon nitride index: stoichiometric LPCVD Si<sub>3</sub>N<sub>4</sub> is widely reported near 1.98–2.00 at 1,550 nm; this document uses the rounded example *n* ≈ 2.0 as stated in the task.
- M. Zhang et al., "Wafer-scale low-loss lithium niobate photonic integrated circuits," arXiv:2007.06498 (2020): average 0.27 dB/cm propagation loss near 1,590–1,600 nm on a 4-inch wafer (range about 0.21–0.36 dB/cm).
- Y. Yang et al., "Process development of low-loss LPCVD silicon nitride waveguides on 8-inch wafer," *Appl. Sci.* 13, 3660 (2023): 0.157 dB/cm at 1,550 nm.
- Fresnel reflection, Snell's law, and \(t = nL/c\) are standard optics (see, for example, Born and Wolf, *Principles of Optics*, or any undergraduate optics text).
- JEDEC, "JEDEC Publishes HBM3 Update to High Bandwidth Memory (HBM) Standard," press release, 27 January 2022, https://www.jedec.org/news/pressreleases/jedec-publishes-hbm3-update-high-bandwidth-memory-hbm-standard : JESD238 HBM3, data rates up to 6.4 Gb/s, "equivalent to 819 GB/s per device"; 16 independent channels (with two pseudo-channels per channel).
- JEDEC, "JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard," press release, 16 April 2025, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing : transfer speeds up to 8 Gb/s across a 2048-bit interface, total bandwidth up to 2 TB/s; 32 independent channels.
- Rambus, "Accelerating AI/ML applications in the data center with HBM3," https://www.rambus.com/blogs/accelerating-ai-ml-applications-in-the-data-center-with-hbm3/ : 6.4 Gb/s × 1,024 = 6,554 Gb/s, or 819 GB/s. Rambus HBM3E/3 controller materials cite 9.6 Gb/s per pin on the same 1,024-bit width, or 1,228.8 GB/s per stack.
- M. R. Stan and W. P. Burleson, "Bus-Invert Coding for Low-Power I/O," *IEEE Transactions on Very Large Scale Integration (VLSI) Systems*, vol. 3, no. 1, pp. 49–58, March 1995. Prior art for a flag-and-invert energy code on an electrical bus, cited as an engineering note in Section 9.1, not as the invention.
- IEEE 802.3cu-2021, 100 Gb/s per wavelength optical Ethernet (100GBASE-DR, FR1, LR1, and related "100G Lambda" optics). Cited in Section 17.4 as a commercial 100 Gb/s-per-lane optical family, not as an in-stack result.
- IEEE 802.3df Task Force (200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet), with 200 Gb/s per lane among its objectives; later work continues in IEEE 802.3dj. https://www.ieee802.org/3/df/ . Cited in Section 17.4 as the standards setting for 200 Gb/s optical lanes, not as an in-stack result.
- Marvell Technology, "Marvell Demonstrates Silicon Photonics Light Engine for Low-power, Rack-scale Interconnect in AI Networks," press release, 31 March 2025, https://www.marvell.com/company/newsroom/marvell-demonstrates-silicon-photonics-light-engine-for-low-power-rack-scale-interconnect-in-ai-networks.html : 1.6T light engine, eight channels of 200 Gbps PAM4, demonstrated at OFC 2025 in a 1.6T OSFP LPO module; "< 5 pJ/bit" including laser power under typical operating conditions. A package / module result, not an in-stack measurement. Cited in Sections 17.4 and 17.6.
- "1.6 Tbps FOWLP-Based Silicon Photonic Engine for Co-Packaged Optics," *Journal of Lightwave Technology*, vol. 43, no. 4, pp. 1979 ff. (2025), https://opg.optica.org/jlt/abstract.cfm?uri=jlt-43-4-1979 : 8 × 224 Gbps; 112 Gbaud NRZ (112 Gbps/λ) and PAM4 (224 Gbps/λ). A co-packaged / fan-out-packaged silicon-photonic engine, not an in-stack memory result. Cited in Section 17.4.
- CW-WDM MSA, "CW-WDM MSA Technical Specifications Rev. 1.0," 4 June 2021, https://cw-wdm.org/specifications/ : 8, 16, and 32 wavelength continuous-wave laser-source grids. A source-grid specification for co-packaged and integrated optics, not an intra-stack memory design. Cited in Section 19.3.
- Ayar Labs, SuperNova external light source product page, https://ayarlabs.com/supernova/ : an ELSFP-style external multi-wavelength source (up to 16 wavelengths). A published co-packaged-optics light source, not an intra-stack prism design. Cited in Section 19.3.
- US11700068B2, Ayar Labs, "Integrated CMOS photonic and electronic WDM communication system using optical frequency comb generators," granted 11 July 2023. https://patents.google.com/patent/US11700068B2/en Cited in Section 19.3.
- US20250355171A1, "Integrated Memory Device with Optical Link," published 20 November 2025. https://patents.google.com/patent/US20250355171A1/en Cited in Section 19.3.
- US20250258606A1, "Photonic Memory Fabric for System Memory Interconnection," published 14 August 2025. https://patents.google.com/patent/US20250258606A1/en Cited in Section 19.3.
- Samsung Semiconductor, HBM product page, https://semiconductor.samsung.com/dram/hbm/ : HBM4E, organization 2,048, up to 16.0 Gbps per pin, up to 64 GB and 4 TB/s in a single 16-high stack; HBM4 listed at up to 13.0 Gbps and up to 3,300 GB/s. Cited in Section 20.1. Confirmed 12 November 2026.
- Anton Shilov, "Samsung teases new HBM5 with twice the performance of HBM4E —ambitious data transfer rates could hint at 4,096-bit interface," *Tom's Hardware*, 2 September 2026. https://www.tomshardware.com/pc-components/dram/samsung-teases-new-hbm5-with-twice-the-performance-of-hbm4e-ambitious-data-transfer-rates-could-hint-at-4-096-bit-interface Cited in Section 20.1, including the arithmetic discrepancy noted there.
- Michael Kanellos, "The Rapid Road Ahead for Custom HBM," Marvell, 17 December 2024. https://www.marvell.com/blogs/the-rapid-road-ahead-for-custom-hbm.html Will Chu on an expected 4,096-bit HBM5 interface; Sunny Kang that HBM5 was not yet defined. Cited in Section 20.1.
- Subbu, "HBM's Bandwidth Roadmap and Who Is Positioned to Win It," *Chip Log*, 12 September 2026. https://www.chiplog.io/p/hbms-bandwidth-roadmap-and-who-is Field report from Hot Chips 2026 on custom HBM / serial D2D and zHBM, including the reported four-stack comparison (about 13.6 TB/s to 32 TB/s, about 100 W less DRAM power, 1,200 W budget). Cited in Sections 20.1, 20.5, and 22.
- Samsung Semiconductor, "Advancing High-Performance Compute with Customized Foundry Logic-Memory Integration," foundry tech blog. https://semiconductor.samsung.com/news-events/tech-blog/advancing-high-performance-compute-with-customized-foundry-logic-memory-integration/ Custom HBM with a D2D interface and a foundry-logic base die. Cited in Section 20.1.

---

## 14. Honest weaknesses

1. **A fixed prism cannot switch by itself.** Something still has to choose the 0-path or the 1-path for each bit (option A inside the material, or option B at the source or entrance). That constraint was already explained to project. It does not kill the idea, but it means "the shape alone encodes every bit" is not, by itself, a complete mechanism.

2. **Which arm gets the extra bounces depends on the timing goal.** At 6:53 PM the words put extra bounces on the long path if it does not delay enough. That is right for reaching a *target* delay, and it is not right, by itself, for *canceling* skew. At 7:12 PM added bounces on the shorter path as the alternative for closing the timing gap. Equal arrival needs that extra length on the faster arm, or a matched *nL* design. This is explained in Sections 5.4 and 9 and must not be papered over.

3. **LED versus laser is unresolved, and it matters.** A bounce gallery and a tight 0/1 split want a narrow, well-aimed beam. A laser does that more easily. An LED is what preferred for heat, but a broad, less collimated source will leak in a folded TIR path and will have more timing spread. This is an open choice for the owner, not something this write-up should silently resolve.

4. **One source and ~1,000–2,000 data wires is still a bandwidth problem, even after requested to try both answers.** A single optical channel cannot, at realistic rates, replace that many parallel metal wires (Section 8). requested to develop both many parallel channels and one fast serialized beam. Full-width parallelism is packing-limited; a single terabit-class beam is rate-limited. The hybrid recommended in Section 8 addresses the gap on paper; it is not yet a build, and packing even 100–256 prism columns through a memory stack remains unsolved.

5. **Putting any of this into a real HBM process is unsolved.** Memory dies are thinned, stacked, and aligned at very tight pitch, and the DRAM thermal budget is hostile. Optical vias in stacks are already a hard problem in the prior art for the same reason. Alignment of twelve prism layers, yield, and heat from the nearby GPU are not designed here.

6. **The loss budget to the top is tight** (Section 6.4). If per-layer loss is not kept low, the top storage sees too little light, and the source has to get brighter, which fights the heat goal.

7. **Latching optical cells often still need a hold beam or a small bias** in the published art (Sandia, Wisconsin). "Holds until changed" remains the choice; it may not mean zero hold power.

8. **Novelty of the combination is unproven.** Samsung, Micron, and Freescale are close on a vertical optical path through a stack. Two-level light signaling, optical latches, and TIR delay paths are each old. A modest search did not find the *combination*. That is "not found here," not "does not exist."

9. **Temperature and fabrication will move the bounce delay.** Option C only works if *nL* stays close to the design value.

10. **Several of the first-pass geometry questions are still open** (Section 15). A filing should not pretend those are already decided.

11. **The flip does not close per-bit skew**, and a full equal-*nL* short-path fold mostly erases the loss difference that makes the flip (and the "common bit on the short path" rule) worthwhile. Those two ideas are alternatives more than they are a stackable pair (Section 9). This write-up must not claim that flipping the 0s and 1s cancels Δ*t*.

12. **Latch-based deskew is known in electronics.** Using the top optical storage to line up late and early bits is a strong *combination* with the fire-on-change latch, not a new deskew method by itself. It also only works if the skew stays within one clock period. In the 10 ps example, that is comfortable on a word-rate clock and tight on a 51–62 Gb/s bit clock (Section 10.3). If a later layout blows that budget, the preferred energy story (unequal paths) has to give way to short-path folds, or the clock has to slow down.

13. **The lithium niobate "no moving parts" option is not free.** It still needs electrodes and a drive voltage, it is harder to integrate next to DRAM than silicon nitride, it typically costs more in loss, temperature care, and foundry access, and it is not the preferred baseline (Section 10.4). It remains a real alternative, especially for the advanced builds.

14. **The advanced versions in Section 11 are known techniques applied to the stack.** Wavelength multiplexing in a memory stack is particularly close to Samsung US9449653B2's per-layer color taps. Radiation-hardened latches, cryogenic photonics, taller stacks, tamper-evident packaging, and reconfigurable routing should not be claimed in general. A defense-flavored filing can also face secrecy-order review under 35 U.S.C. 181, which can limit disclosure and selling (Section 11.8).

15. **No prototype, and no comparison with metal HBM energy, is in this write-up.** Every energy and loss figure is an example under stated assumptions. Alignment of even 128–256 prism columns through thinned memory dies remains unsolved, and a taller "many more layers" stack makes the already tight loss budget worse.

16. **A single shaft beam cannot carry a 3,000-bit, 24 Tb/s interface.** "No side by side" in the elevator is not realistic at the rates cited in Section 17.4. "Less side by side" is (about 120–240 high-rate lanes). Getting down to about 8–16 physical shaft waveguides requires using the 16 layer colors as packed data streams, which makes Samsung US9449653B2 closer.

17. **The shaft-to-edge transition costs light**, about 1 dB in the redirect-only planning case and about 4 dB if a wavelength demultiplexer is used (Section 17.5). The top of this variant is dimmer than the Section 10 fallback. A power-split fan-out would be worse still and is not recommended. There is also one more aligned optical interface to yield.

18. **High-rate shaft lasers tighten the deskew budget** and lean away from the earlier LED / less-heat preference. At 200 Gb/s, the 10 ps illustration already fills or overruns one bit period (Section 17.7). The fan-out to slower edge channels, or a word-rate readout clock, is almost required. Faster sources also run hotter per lane, even if they sit on the base and are fewer in number. Net heat is not calculated here.

19. **Color coding, standing alone, is close to Samsung US9449653B2.** It is in this document only as a combination element (Section 12.1, angle 17; Section 17.1). A deeper search should also look at mid-stack optical handoffs and edge optical vias before treating the hybrid route as open.

20. **The Section 17 variant is not a clear win over the Section 10 fallback** (Section 17.8). It is the preferred option to try for the 3,000-bit width and the cooling route. If the transition, the high-rate lasers, or the shaft packing are no good, the fallback is Section 10, with the notes kept.

21. **Every number in the fifteen-tier family is an example** (Section 18). There is still no prototype. The 11 Gb/s private rate and the 10 Gb/s military rate are planning figures, not in-stack measurements. Relative energy (Rel. E) only scales path loss under stated assumptions; it is not a pJ/bit and not a comparison with metal HBM.

22. **The upper private tiers are optically tight.** P-2750 and P-3000 leave about 8% of launched power at the top in the 11.2 dB planning figure, before beam spread and misalignment, because a 24-layer stack is combined with a WDM demux (Section 18.4). That fights the heat goal unless fire-on-change, a colder option, or a less aggressive pack is used.

23. **Private 16-λ packing is close to Samsung US9449653B2** on the color-as-data-stream element. It should stay a narrow option. Military spare lanes (up to about 180 shaft lanes at M-3000) are the other side of that trade: more reliable, but harder to pack.

24. **A defense-flavored write-up of the military tiers can face secrecy-order review under 35 U.S.C. 181**, which can limit disclosure and selling (Sections 11.8 and 18.4). This document does not claim that any tier is classified or ITAR/EAR controlled. A lawyer should check those rules before marketing to defense. Fifteen versions in one application, or a split, is a lawyer-and-inventor decision.

25. **The Section 19 improved source and materials are known standing alone.** External / ELSFP lasers, comb or 16-color CW sources (CW-WDM MSA; Ayar Labs US11700068B2), a laser beside or remote from a memory package (US20250355171A1, US20250258606A1), and a shared laser in a die stack (Freescale US9094135B2) are each crowded. Angles 23–26 have to stay on the combination. The fiber-to-base feed also relaxes the earlier "no fiber" preference, and only for source delivery; approved that limited use (Section 15).

26. **In-stack power and cost figures in Section 19 are planning estimates, not measurements.** The 5 pJ/bit starting point is a published module figure. Moving laser heat off the stack does not delete it: the top private external-laser load in that earlier family is still on the order of 70 W under that scale. The 16-layer private default cuts the dim-top problem and keeps the TB/s figures; it does not keep a 24-layer capacity without returning toward the old loss budget.

27. **The earlier 2,000–3,000-bit families are behind published HBM4E** (4 TB/s, 2,048 bits, up to 16 Gbps/pin, Samsung product page; Section 20.1). The Section 20 and Section 21 families are sized to clear that bar. Section 21 also uses 32-λ packing, which is closer to Samsung US9449653B2, and to the CW-WDM MSA 32-wavelength grid, than the old commercial layer-select-only rows.

28. **The top of the Section 20 family is laser- and beachfront-limited, not packing-limited.** About 339–343 W planning at the external source for P-8192 / M-8192 is a real system cost under the conservative path budget. 8,192 bits is a logical width, not a proven 8,192-pin electrical beachfront. HBM5 is not a finished standard; the 8 TB/s bar is an illustrative reading (Section 20.1). That family is not a claim that the concept beats zHBM or serial custom HBM in a built product (Section 20.5). It is now an alternative to Section 21.

29. **The Section 21 top (16,384 bits) depends on a tightened, unmeasured path budget and on placement.** P-16384 is about 320 W under the 6.0 dB best-feasible budget, just under the old cap, but about 610 W under the conservative 8.8 dB budget, which is not best-feasible at the 18 Gb/s private rate. An eight-tower farm is about 2.56 kW BF / 4.88 kW CB at that row — a rack-level cost, not a GPU TDP, and still real. If the conservative budget holds, the honest step-down is a lower private rate (about 10 Gb/s at 16,384 bits) or a lower top width. 16,384 bits is a logical width; it needs the Section 22 placement (or an equivalent hop) to avoid a 16,384-pin beachfront.

30. **On-GPU placement does not cancel GPU heat into the DRAM**, and 3D DRAM-on-logic / zHBM / co-packaged optics are already public (Sections 20.1, 22). The off-stack laser helps the thermal story and must not be oversold as solving it. The three package placements are co-equal preferred embodiments; placement dependents have to stay narrow.

---

## 15. Open questions for project

These have to come on record so the invention stays the.

1. *(Partly answered, 8:07 PM.)* selected a hybrid location: a central shaft ("elevator") for the lower about one-third, then a transition to the edges for the upper two-thirds (Section 17). Whether the prisms themselves are cut into each die, sit in the shaft or edge window, or are attached at the edge, is still not fully fixed. FIG. 6 shows prisms on the shaft below the handoff and on the edges above it, as an implementation option. The Section 10 figures still show a shared column, which remains the fallback.
2. *(Partly answered, 7:10 PM, 7:29 PM, 7:48 PM, and 8:10 PM.)* requested to try both many parallel channels and one fast serialized beam, then asked for the best combination, then for a 3,000-bit width, then for a faster shaft with few or no side-by-side lanes in the elevator and side-by-side channels at the top. Section 17 sizes that variant. The Section 10 hybrid of about 128–256 channels remains the fallback. The owner can still reject either packing if required a different mix.
3. Confirm the default path assignment: 0 short and 1 long, with the flip (question 8) as the way to swap when the mix changes?
4. *(Answered in the preferred embodiment, 7:27 PM and 7:29 PM.)* requested to use the top storage on the energy-saving (unequal-path) option so timing and the cheaper path could both be kept. That is now the best mode: paths stay unequal, the top latch deskews, and skew must stay within one clock period. Short-path folds remain the alternative if that budget cannot be met. No further choice is required unless required to change this. Section 17.7 notes that a 100–200 Gb/s shaft rate makes a word-rate or deserialized-edge clock almost required for that same rule.
5. Is the single base source a laser (as in the 6:47 PM design and the 8:07–8:10 PM high-rate shaft) or an LED (the earlier heat preference)? Still open. The Section 17 variant, and the Section 19 comb-source option, assume a laser, because the cited 100–200 Gb/s lane rates and the comb / CW-WDM sources are laser / silicon-photonic, not LED. The owner can still keep an LED for a slower fallback build.
6. *(Answered in concept, 7:41 PM, with a prior-art limit.)* selected color coding: one wavelength per layer, up to 16 layers. That is claimed only in combination (Section 17.1). The owner can still add angle or position on top of color, or reject color if a lawyer finds it too close to Samsung US9449653B2 by itself.
7. *(Answered, 9:10 PM, 9:28 PM, 9:43 PM, and 9:44 PM.)* approved fiber for source delivery only to the base ("Yes it's ok it's better"). The intra-stack data path stays free-space (or a solid window), with no fiber in the tower. At 9:28 PM requested to get the stack on the GPU or closer. At 9:43 PM selected all three placements as main picks (""), and at 9:44 PM noted "Please" to updating this write-up. Section 22 records three co-equal preferred package embodiments: the standalone stack, the on-GPU stack, and the beside-GPU stack. No further placement choice is required unless required to change this.
8. *(Answered in concept, 7:10 PM, with a leftover choice.)* required a flip so the short path can follow the common bit. In the preferred embodiment the flip is an option, not required. Should that flip be *adaptive* (count the majority in a word — better for energy) or simply *alternating* (simpler)? How should the flip flag be sent (a reserved channel, a header bit, or something else)? What word or group size should the flag cover?
9. Does every layer have its own detectors, or only some layers, with the top latches doing more of the work?
10. For the advanced versions (Section 11): does the owner want any of those options emphasized in a later filing, kept as backups, or held back from a commercial application because of secrecy-order risk (Section 11.8)? That is a lawyer-and-inventor decision, not something this write-up should make for the owner.
11. *(Answered in concept, 8:19 PM, with a recommendation.)* requested for five commercial widths, five advanced widths, and a private / military split, with one side slightly better than the other. The widths are 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits (2,250 confirmed). This write-up gives private the slightly higher raw performance and military the hardening at a slight cost, for the secrecy-order and buyer-value reasons in Section 18.4. The owner can still reverse that, change a rate, drop a tier, or hold military detail back from a first filing.
12. *(Answered in concept as a request, 8:52 PM and 8:57 PM, with implementation options that are not the conception.)* requested to keep the speeds and, if possible, to cut cooling on the top private tiers and make the build easier, cheaper, and faster, and then to add the best engineering estimate to what is already on record. Section 19 is that improved build. approved the fiber-to-base feed at 9:10 PM. The owner can still reject the 16-layer private/military default (and keep the taller Section 18 stacks), or keep Section 18 or 19 as the primary family instead of the alternative.
13. *(Answered in concept as a request, 9:16 PM, 9:28 PM, 9:31 PM, 9:43 PM, and 9:44 PM.)* requested to take the bits as high as possible and then make lower tiers, then to go as high as possible toward 16,384 bits and get the stack on the GPU or closer, then to lower the version count if five of each is not needed, and then to keep all three placements as main picks and to sell different versions that way if it is smart. Section 21 sets the top logical width at 16,384 bits, with a nine-version headline family at 8,192 / 12,288 / 16,384 bits (commercial 16 Gb/s, private 18 Gb/s, military 17 Gb/s). Section 22 records the three co-equal preferred package placements. Section 20 (4,096–8,192 bits, fifteen versions) remains an alternative. The owner can still cap lower, or drop the private rate, if the tightened path budget or the source farm is more than required to take on.

---

## 16. Status and next steps

Private notes and this written concept only. Nothing is filed, paid, published, or sent. This evening's later update adds the 8:52 PM and decisions (keep the speeds, cut cooling on the top private tiers and make the build easier if possible, and add the best engineering estimate to what is already on record for a best-feasible, as-unique-as-possible version, then show the fifteen again), written up as Section 19 with FIG. 8. The four source and material changes are implementation options, not the conception. This evening's later update also adds the approval of fiber for source delivery only, and the direction to take the bits as high as possible and then make lower tiers, written up as Section 20 with FIG. 9 (logical widths 4,096–8,192 bits), now kept as an alternative. A still-later update the same evening adds the direction to take the width as close to 16,384 bits as best-feasible engineering allows and then get the stack on the GPU or closer, and the direction to lower the version count if five of each is not needed, written up as Sections 21 and 22 with FIG. 10 and FIG. 11 (headline nine versions at 8,192 / 12,288 / 16,384 bits; fifteen-version breakdown kept as an appendix). A still-later update the same evening adds the choice of all three placements as main picks ("?") and the "Please" to update this write-up: the standalone stack, the on-GPU stack, and the beside-GPU stack are co-equal preferred package embodiments in Section 22, with draft angles 30–32. Section 18, with FIG. 7, remains an alternative earlier family from the decision (a unified best design and a fifteen-version product family: commercial, private, and military tiers at 2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits, with 2,250 confirmed; private slightly ahead on raw performance, military hardened at a slight cost). Just earlier: the 7:41 PM, 7:48 PM, 8:07 PM, and decisions (per-layer color coding, a 3,000-bit base interface, hybrid shaft-to-edge routing, and a high-rate shaft laser with few or no parallel channels in the elevator and side-by-side channels at the top), written up as a preferred variant in Section 17 with FIG. 6. The Section 10 best mode is kept intact as the fallback, per the direction to come back to that point and keep notes if the new route is no good. Earlier the same evening: the decision (top latching storage as the deskew buffer on the energy-saving unequal paths) and the direction (a preferred "best of the best" embodiment, advanced high-performance versions, and a plain explanation of the lithium niobate no-moving-parts option), on top of the 7:10 PM and decisions. A full patent application with formal drawings would be a later job, only if project wants it, with a usage estimate given up front, and with a lawyer reviewing the closest patents before filing, including secrecy-order and export-rule questions if a defense-flavored filing is contemplated, and including a close read of Samsung US9449653B2 on the color-coding combination and on the private 16-λ packing option.

Drawings and this text live in `09-tests-and-sims/09-new-ideas/prism-concept`. A dated pointer has been added to the private idea file.


---

## 17. Preferred variant: hybrid shaft-to-edge routing, per-layer color coding, and a 3,000-bit interface

This section records the decisions from **7:41 PM, 7:48 PM, 8:07 PM, and ** on the same evening, 12 November 2026, America/Los_Angeles. It is a **preferred variant** to try on top of the combination in Section 10. The Section 10 combination remains the **fallback best mode**, per the direction at 8:07 PM: try this route,."

Every number below is an **example** or an **implementation option**, with the assumptions stated. None of it is a measurement on a device, and none of it is a promise of performance. The variant uses the architecture (base source, free-space path, per-layer angled prisms with a short/long 0/1 split, top latching storage doing both fire-on-change and deskew). What is new is *where the path runs*, *how each layer is addressed*, *how wide the base interface is*, and *how the channels are packed* between the lower shaft and the upper edges.

### 17.1 What added (the words, dated)

**.** "Color coding for each layer." Each memory layer is assigned its own wavelength. That layer's prism is meant to catch only its color and let the other colors pass. This is the answer to how each layer catches only its own bits (an open question in Section 15). **Prior-art care:** Samsung US9449653B2 already uses *wavelength-selective* taps so that each memory layer takes only its assigned color from a shared vertical path. Per-layer color coding is therefore **claimed only in combination** with the angled-prism short and long 0/1 paths and the top latching storage. It is not claimed as "a color per layer in a memory stack" standing alone. Section 11.2 already flagged this, in the other direction (wavelength multiplexing for throughput). The two uses of color are distinguished in Section 17.4.

**.** "." The base / interface die presents a **3,000-bit** data width per tower, versus HBM4's 2,048 (Section 8.1). At the same 8 Gb/s per bit used in the JEDEC HBM4 example:

\[
3000 \times 8\,\text{Gb/s} = 24\,\text{Tb/s} = 3\,\text{TB/s}
\]

Check: 24,000 Gb/s ÷ 8 = 3,000 GB/s = 3 TB/s. This is still **one stack** (one tower), with a wider path through it, not a larger number of towers. An eight-tower package of this width would move 24,000 bits at once, versus 16,384 bits for eight HBM4 towers; that package-level figure is only a scale check, not a claim that the owner is designing the whole package.

**.** "?" Two ideas, both the: (1) **hybrid routing** — a central shaft ("elevator") for the lower about one-third of the stack, then a transition prism turns the light to **edge columns** for the upper two-thirds, for cooling and cost; (2) a **faster laser** on the short (common-bit) paths, to cut the number of lights sitting side by side, sent up the shaft in the lower part or along the edges above the handoff. requested to keep the prior design as the fallback if this is no good.

**.** "?" Meaning, as used in this section: a **high-rate laser on the short paths up the shaft**, with **few or no parallel channels in the lower section**, **fanning out** to **side-by-side channels on the edges at the top**. This is the conception, dated here. Whether "no side by side" in the shaft is actually reachable at 3 TB/s is an honest calculation in Section 17.4, not something this write-up assumes.

### 17.2 How the variant is built (FIG. 6)

FIG. 6 is a side view of this route, plus a simple fan-out schematic. A 12-layer stack is drawn as an example (16 layers would use the same rule, with the handoff about a third of the way up). The exact floor of the handoff is an implementation option; design rule is "a third of the way up."

| Ref. | Element | Role in this preferred variant |
|---|---|---|
| 100 | Base / interface die | 3,000-bit data interface (the 7:48 PM width). Holds the shaft sources. Power and ground remain metal (130). |
| 740 / 110 | High-rate shaft lasers, few physical lanes, firing upward | The faster source, used on the short (common-bit) paths, in the elevator (the 8:10 PM words). Still fires only when a held top value changes. LED versus laser as the *family* of source remains the open question (Section 15); this variant assumes a laser for the high-rate shaft, because the cited 100–200 Gb/s lane rates are laser / silicon-photonic rates, not LED rates. |
| 120 | Central shaft ("elevator") | Free-space (or solid transparent window; not fiber) column through the **lower about one-third** of the stack, where the light is strongest and the stack is easier to keep cool in the middle. Per-layer angled prisms (210) sit on this shaft in the lower layers. |
| 710 | Transition prism | At about one-third height, redirects the upward shaft beam sideways into the edge columns. May also **demultiplex** wavelengths and/or **deserialize** a high-rate shaft stream into more, slower edge channels (FIG. 6b). It is not a simple power splitter (Section 17.5). |
| 720 | Edge optical columns | Run up the **outside** of the **upper about two-thirds**, where the top storage sits, where the edge is cooler and cheaper to build, and where there is more perimeter for side-by-side channels. Per-layer angled prisms (210) sit on the edges in the upper layers. |
| 730 | One wavelength per layer | Color coding so each layer's prism catches only its assigned color and passes the others (up to 16 layers, one color each). Claimed only in combination, as in Section 17.1. |
| 750 | Edge channel array after fan-out | The larger set of side-by-side channels at the top (FIG. 6b). |
| 300 | Latching storage at the top | Unchanged in role: holds until changed; latches on arrival; reads out on a clock edge. Fed from the edge columns. The fire-on-change line still returns to the base. |

What is **not** changed, and is inherited from the Section 10 best mode: the 0-path / 1-path split with the common bit on the shorter path; silicon nitride as the baseline path material; the lithium niobate no-moving-parts prism, the flip flag, and short-path folds kept as options; power and ground remaining metal; a free-space path with no fiber.

In a 12-layer example, the lower four layers use the shaft and the upper eight use the edges, with the transition at about layer 4 / 5. In a 16-layer example, about five layers then eleven. The short (common-bit) path is the one that gets the high-rate shaft laser, because it is the lower-loss arm and can better stand a faster symbol rate.

### 17.3 The 3,000-bit width, compared with HBM4 (cited figures)

| Interface | Data width | Example per-bit rate | Bandwidth per tower | Source or basis |
|---|---|---|---|---|
| HBM4 (JEDEC) | 2,048 bits | 8 Gb/s | 2 TB/s | JESD270-4; Section 8.1 |
| the base chip  | 3,000 bits | 8 Gb/s (same example rate) | 3 TB/s (24 Tb/s) | The width; the rate is the HBM4 example, not a measured device rate |

3,000 / 2,048 is about 46% more width, and 3 TB/s / 2 TB/s is 50% more bandwidth at the same per-bit rate. The 8 Gb/s figure is an **example**, taken from the JEDEC HBM4 cap already used in Section 8. A later product could run the bits faster or slower; the channel-count tables below scale with the total 24 Tb/s target.

### 17.4 Channel counts (examples, assumptions stated)

**Common assumptions for this subsection, unless a row says otherwise:**

- Target: a 3,000-bit base interface at 8 Gb/s per bit, so \(B = 24\) Tb/s.
- Physical shaft lanes \(N_\text{shaft}\) each run at a lane rate \(R\). Edge channels \(N_\text{edge}\) each run at a rate \(R_\text{edge}\) (equal to \(R\), or lower if the transition deserializes).
- High-rate examples use \(R = 100\) Gb/s or \(R = 200\) Gb/s per lane. Those are **real demonstrated or commercial optical-lane rates in pluggable modules, co-packaged optics, and silicon-photonic engines, not demonstrated inside a thinned HBM-style memory stack.** Citations are in Section 13: 100 Gb/s per wavelength is a commercial Ethernet family (IEEE 802.3cu and related "100G Lambda" optics); 200 Gb/s per lane is an IEEE 802.3df / 802.3dj objective and has been shown in silicon photonics, including a Marvell 1.6T light engine with eight 200 Gb/s PAM4 lanes (OFC 2025) and a fan-out wafer-level-packaged engine at 224 Gb/s per wavelength PAM4 (*J. Lightwave Technol.* 43, 1979, 2025). Using them here is a planning assumption.
- Color coding (730) has **two different uses**, which this write-up must not blur:
  - **Layer select (the stated purpose at 7:41 PM).** Up to 16 wavelengths, one per layer, so each layer catches only its color. This does **not**, by itself, multiply the 3,000-bit base width. The physical lane count is still set by \(B / R\).
  - **Optional WDM throughput packing.** If each of those colors is also a parallel data stream at the base (a transceiver per color per shaft waveguide), the physical shaft count can drop by up to about 16×. That is an implementation option, it makes Samsung US9449653B2 closer, and it is the only way "few or no" physical columns in the elevator almost works at 24 Tb/s. It is not assumed in Table A.

**Table A — physical shaft lanes needed to carry 24 Tb/s, with color used only for layer select (not as a throughput multiplier).**

| Rate per shaft lane \(R\) (example) | \(N_\text{shaft} = 24\,\text{Tb/s} / R\) | Comment |
|---|---|---|
| 50 Gb/s | 480 | Same neighborhood as the earlier 375–480 estimate at 50–64 Gb/s |
| 64 Gb/s | 375 | Same |
| 100 Gb/s | 240 | "Less" side-by-side than 375–480. 100 Gb/s/λ is a commercial optical-lane rate, not an in-stack rate. |
| 200 Gb/s | 120 | "Less" still. 200 Gb/s/lane is demonstrated in silicon-photonic / CPO engines, not in a memory stack. |
| 224 Gb/s | ~108 | A published engine rate (citation in Section 13); still about a hundred lanes. |
| One beam at 24 Tb/s | 1 | "No side by side." Not practical, for the same reason as option (b) in Section 8.3. |

**Table B — edge fan-out when the transition deserializes a faster shaft into slower side-by-side edge channels** (the "faster in the elevator, side by side at the top"), still with color used only for layer select.

| Shaft | Edge | Fan-out | What the transition does |
|---|---|---|---|
| 120 lanes at 200 Gb/s | 120 lanes at 200 Gb/s | 1:1 | Redirect only; same count, moved to the edges |
| 120 lanes at 200 Gb/s | 240 lanes at 100 Gb/s | 2:1 | Deserialize and spread |
| 120 lanes at 200 Gb/s | 480 lanes at 50 Gb/s | 4:1 | Deserialize and spread; easier deskew at the top latch (Section 17.7) |
| 240 lanes at 100 Gb/s | 480 lanes at 50 Gb/s | 2:1 | Same idea at a more conservative shaft rate |

**Table C — optional WDM packing in the shaft, then demultiplex to the edges.** Here the (up to) 16 layer-assignment colors are *also* used as parallel data streams. Aggregate is \(N_\text{shaft} \times M \times R\).

| Physical shaft waveguides | Wavelengths \(M\) | Rate per color | Aggregate | Edge channels after demux at the same rate |
|---|---|---|---|---|
| 8 | 16 | 200 Gb/s | 25.6 Tb/s | 128 |
| 16 | 16 | 100 Gb/s | 25.6 Tb/s | 256 |
| 15 | 16 | 100 Gb/s | 24.0 Tb/s | 240 |
| 1 | 16 | 200 Gb/s | 3.2 Tb/s | 16 — not enough for 24 Tb/s |
| 1 | 120 | 200 Gb/s | 24 Tb/s | 120 — extreme DWDM, a long-haul telecom scale of packing, not a realistic in-stack build |

**Honest result on "no side by side" in the shaft.** A single shaft laser cannot carry 24 Tb/s at any rate cited above. "No side by side" is not reachable on a practical build. "Less side by side" is: about **120 shaft lanes at 200 Gb/s**, or about **240 at 100 Gb/s**, if color is only a layer-select. Getting down to about **8–16 physical shaft waveguides** requires Table C — using the 16 colors as a throughput multiplier — and that option must stay narrow against Samsung US9449653B2. This write-up does not pretend one elevator beam replaces 3,000 bits.

**Recommended example for this preferred variant (an implementation option, not a product design):**

- **Shaft (lower ~1/3):** about **8–16 physical waveguides** at 100–200 Gb/s, on the short paths, with the 16 layer colors also used as packed streams (Table C). This is the only example that comes close to the "few or no side by side" in the elevator. The conservative alternative, if that packing is not used, is Table A: about 120–240 shaft lanes.
- **Transition (710):** a redirect prism plus a **wavelength demultiplexer** and, if wanted, a **deserializer**. Not a power splitter.
- **Edges (upper ~2/3):** about **128–256 side-by-side channels** after a same-rate demux (Table C), or up to about **480 slower channels** if the transition also deserializes toward 50 Gb/s (Table B). Those channels sit next to the top storage (300).

If this variant is "no good," the fallback is Section 10. The 3,000-bit width can still apply there without a shaft-to-edge handoff: about 375–480 uniform columns at 50–64 Gb/s, or about 128–256 uniform columns at about 94–188 Gb/s.

### 17.5 Transition-prism loss, and a loss budget (examples)

Every turn costs some light. The top is already the dimmest place, which is why the owner put the storage there (Section 6.4). This variant adds a mid-stack handoff that the fallback does not have.

**Planning numbers, not device measurements:**

- A well-made **total-internal-reflection redirect** in the transition prism: about **0.5–1.5 dB**, counting scatter at the turn plus some mode or alignment mismatch. A single clean TIR bounce can be much less (Section 6.3); a mid-stack handoff will not be a perfect laboratory bounce, so the planning band is higher.
- A **wavelength demultiplexer** (filters or an arrayed-waveguide grating and the like): about **2–4 dB** insertion, as a planning band typical of published silicon devices. This is not a number measured on this stack.
- A **naive 1:\(F\) power split** of one beam into \(F\) edge channels costs 10 log<sub>10</sub>(<em>F</em>) dB plus excess (about 6 dB at 1:4, about 12 dB at 1:16), on top of the redirect. **This is not recommended.** The fan-out in FIG. 6b has to be a demultiplexer or a deserializer of streams that already carry different data, not a power divider.
- Per-layer leftover insertion, after anti-reflection coating: the same **0.3 dB** mid-range planning figure as Section 10.3, unless a row says otherwise.

**Example loss, base to top, 12-layer stack (4 shaft + 8 edge), 0.3 dB per layer:**

| Build (example) | Lower shaft | Transition | Upper edges | Total | Power remaining at the top, if no other loss |
|---|---|---|---|---|---|
| Fallback, Section 10 (12 × 0.3 dB, no handoff) | — | — | — | 3.6 dB | ~44% |
| This variant, redirect only | 1.2 dB | 1.0 dB | 2.4 dB | 4.6 dB | ~35% |
| This variant, redirect + WDM demux | 1.2 dB | 1.0 + 3.0 dB | 2.4 dB | 7.6 dB | ~17% |
| This variant, redirect + a 1:4 power split (not recommended) | 1.2 dB | 1.0 + 6.0 dB | 2.4 dB | 10.6 dB | ~9% |
| 16-layer variant, redirect only (5 + 11 layers) | 1.5 dB | 1.0 dB | 3.3 dB | 5.8 dB | ~26% |

The handoff makes the budget **tighter than the fallback**, even before beam spread and misalignment. A redirect-only build is a modest step worse than Section 10 (about 35% left versus about 44%). Adding a WDM demux, which is what makes the "few shaft lanes" example work, cuts the top to about 17% in this planning figure — still possibly usable because the top latch fires the source only on a change, but clearly less kind than the fallback. A power-split fan-out would fight the heat goal and is not a recommended option.

If per-layer leftover insertion rose to 0.5 dB, a 16-layer build with a demux would be in the neighborhood of 2.5 + 4 + 5.5 = 12 dB (~6% left), which is dim. The variant only stays plausible if the transition is kept low-loss and per-layer leftovers stay in the lower end of the Section 6.4 band.

### 17.6 Heat notes

These are qualitative, not a thermal model.

- **Faster lasers run hotter per lane** — higher driver energy and usually a narrower-linewidth laser rather than an LED. the earlier preference was LED / light for less heat. This variant puts those hotter sources on the **base / interface die**, not inside the memory layers, and it uses **fewer** of them than a full-width slow array. Whether the net optical-engine heat is lower than many modest-rate sources is not calculated here. A published package-optics figure, not an in-stack measurement, is Marvell's "< 5 pJ/bit" for its 200 Gb/s-per-lane 1.6T light engine, including laser power, under typical conditions (citation in Section 13).
- **The lower third is the right place for the shaft.** The light is strongest there, so a high-rate short-path beam wastes less of itself, and a central shaft in the bottom is shorter and better protected. The mid-stack and the upper core are the harder parts to cool; moving the upper path to the **edges** is the cooling-and-cost point, and it is a real one: the edge has surface area, and it sits next to the top storage rather than running a hot column through the middle of the upper dies.
- **The transition is a new mid-stack heat source**, from whatever light is scattered or absorbed at the turn and at a demux. In the planning budget that should be a small fraction of a watt-class budget if the insertion stays in the 1–4 dB band, but it is heat in a place the fallback does not have.
- **The top latch still cuts how often the source fires.** That saving still stacks with the short-path assignment. It is more important in this variant, not less, because the path to the top is lossier.
- **Edge channels after a deserialize to a more modest rate** can use quieter receivers next to the storage, and they keep high-speed electronics on the base.

### 17.7 Timing: the deskew budget gets tighter at a high shaft rate

The preferred deskew method is still the top latch (Section 10): bits land, are held, and are read on a clock edge, provided the skew stays within one period of that clock. The Section 10.3 illustration used a 10 ps skew (1.5 mm of silicon nitride path difference). That illustration is tight or broken on a high-rate *bit* clock:

| Clock used at the top latch (example) | Period | 10 ps skew as a fraction of that period | Margin |
|---|---|---|---|
| 200 Gb/s NRZ bit clock | 5.0 ps | 200% | Over one period — the late bit misses its turn |
| 200 Gb/s PAM4 (100 Gbaud) unit interval | 10.0 ps | 100% | On the edge of the rule; no margin |
| 100 Gb/s NRZ bit clock | 10.0 ps | 100% | On the edge of the rule |
| 50 Gb/s edge-channel bit clock | 20.0 ps | 50% | Under one period, similar to the Section 10.3 51.2 Gb/s row |
| Word / group clock after 8:1 serialization at 50 Gb/s | 160 ps | ~6% | Ample |

**Engineering note, not the invention:** if the shaft runs at 100–200 Gb/s, the top latch should not use that shaft bit clock as the readout edge, unless the path difference is cut well below the 1.5 mm illustration. the fan-out — deserialize at the transition and use **slower, side-by-side edge channels** into the latch, or a word-rate clock — is what keeps the one-period rule comfortable. That is a real reason, beyond packing, to prefer "faster in the elevator, side by side at the top" over "fast all the way up."

### 17.8 Does this beat the fallback? (honest verdict)

It can, in some respects, and it does not, in others. It is not a clear win on a first build.

It **can beat** the Section 10 fallback on packing in the lower stack, on cooling the upper stack, and on cost of the upper path. A modest number of high-rate shaft lanes, then a handoff to edge columns next to the top storage, is a better fit for a 3,000-bit tower than running 375–480 modest-rate columns (or even 128–256) straight up a single central shaft through every layer. The edge is the easier place to put side-by-side channels, and it is the place the owner already wanted the storage. Color coding, claimed only in combination, is a concrete answer to how each layer catches its own bits. Fan-out to a slower edge rate also protects the latch-deskew budget at high shaft speeds (Section 17.7).

It **does not beat** the fallback on optical loss, on complexity, or on "no side by side." The transition costs about 1 dB in the redirect-only planning case and about 4 dB if a WDM demux is used, so less light reaches the top than in Section 10. "No side by side" in the elevator is not realistic at 24 Tb/s; "less" is, and "few" physical waveguides requires using colors as packed data streams, which brings the design closer to Samsung US9449653B2. High-rate shaft lasers also lean away from the earlier LED / less-heat preference, even if those lasers sit on the base. There is one more aligned optical interface (the handoff) to yield, and no prototype.

**Bottom line.** This variant is the right one to try for the 3,000-bit width, the cooling-and-cost route, and the "faster in the elevator, side by side at the top" packing. It is **not** a replacement that silently retires Section 10. If the transition loss, the high-rate lasers, or the shaft packing are no good, come back to the Section 10 best mode — the same short/long prisms, the same top latch doing both jobs, and a uniform hybrid of about 128–256 (or, at this width, about 375–480) columns — and keep these notes.

### 17.9 Status of this variant

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion, and not a finding that the combination is patentable or free to operate. FIG. 6 and the counts in this section are examples. The 8:19 PM product family, which uses this variant as its recommended packing across five commercial, five private, and five military widths, is Section 18, with FIG. 7. A lawyer would still need to read Samsung US9449653B2 and Micron US20240268131A1 in full before any filing, and to decide how narrowly to claim the color, the handoff, and the width range.

---

## 18. Product family: unified best design, and fifteen example tiers

This section records the direction at **** on 12 November 2026, America/Los_Angeles: combine everything into one best-of-the-best design; make five commercial widths (written "2000," "2225," "2500," "2750," and "3000"); do the same at five advanced widths for "top secret" use; and split those advanced tiers into private and military, giving one side slightly better versions than the other. The five commercial widths used here are **2,000 / 2,250 / 2,500 / 2,750 / 3,000 bits** per tower. written "2225"; the family uses **2,250** (even 250-bit steps). That 2,250-bit width is **confirmed**.

Every number in this section is an **example** or an **implementation option**, with the assumptions stated in Section 18.2. None of it is a measurement on a device, and none of it is a promise of performance. After the direction, **this Section 18 family is kept as the alternative option**; the preferred improved family (external comb source, mostly passive silicon-nitride tower, 16-layer private and military defaults, same speeds) is Section 19, with FIG. 8. The Section 10 combination remains the **fallback best mode**. The Section 17 hybrid route remains the preferred path-packing variant that this family is built on. Advanced features are **implementation options that extend the architecture**; they are not new inventive concepts on record beyond this request, and they are not a claim that any version is classified or export-controlled (Sections 11.8 and 18.4).

### 18.1 Unified best design (what is merged)

One architecture is used across all fifteen versions. Differences between tiers are width, rate, layer count, packing, materials, and hardening — not a different invention.

| Element | Role in the unified design | Source on the record |
|---|---|---|
| Base source, firing upward | One (or a small array of) emitters on the interface die. Fires only when a held top value changes. LED versus laser as the *family* of source remains open (Section 15); high-rate shaft lanes in this family assume a laser, because the cited 100–200 Gb/s lane rates are laser / silicon-photonic rates. | 6:39, 6:47, 8:07–8:10 PM |
| Free-space path, no fiber | Replaces the vertical *data* TSVs. Power and ground stay metal. | 6:30 PM; Section 5.6 |
| Per-layer angled prisms | Each memory layer has an angled prism that splits entering light into a 0-path and a 1-path. | 6:30, 6:47 PM |
| Short / long 0/1 paths | The more common bit stays on the shorter path (energy). Default drawing assignment remains 0 short, 1 long. | 6:47 PM |
| Top latching storage, two jobs | Holds until changed (fire-on-change) and deskews: bits latch on arrival and are read out together on a clock edge, provided skew stays within one clock period. | 6:31, 6:39, 7:27 PM |
| Per-layer color coding | Each layer is assigned a wavelength so its prism can catch its color and pass others. Used as packed data streams *where helpful* (the higher commercial option, and the private packing). Claimed only in combination with the short/long prisms and the top latch (Samsung US9449653B2 already uses per-layer color taps). | 7:41 PM; Sections 12 and 17.1 |
| Hybrid shaft-to-edge route | Central shaft for the lower about one-third (high-rate lasers, few side-by-side lanes); a transition prism; edge columns for the upper about two-thirds, fanning out to more side-by-side channels next to the top storage. | 8:07, 8:10 PM; Section 17 |
| Flip flag (option) | Energy option when the mix of 0s and 1s in a word or cycle is the other way around. Does not cancel per-bit skew. | 7:10 PM; Section 9 |
| Short-path folds (alternative) | Alternative timing method: fold the shorter path until *nL* matches, if latch deskew is not used or skew would not fit in one clock period. Mostly gives up the short-path energy advantage. | 7:12 PM; Section 9 |
| Silicon nitride baseline | Passive low-loss paths. Path select at the base source or a small entrance modulator. | Sections 7 and 10.4 |
| Thin-film lithium niobate (option) | No-moving-parts electro-optic switching prism. Preferred path-select on the private advanced tiers; kept as an option on commercial and as a reconfiguration actuator on military. Nothing is "wrong" with it; it is harder to integrate and more temperature-sensitive (Section 10.4). | 7:29 PM; Sections 10.4 and 11.1 |

The C-2000 commercial tier can, as an implementation option, stay on the Section 10 fallback (a uniform hybrid of about 256 channels at 62.5 Gb/s, no shaft-to-edge handoff), because that width and rate fit the fallback packing cleanly and avoid the handoff loss. The other fourteen recommended builds use the hybrid shaft-to-edge route.

### 18.2 Example assumptions (read these first)

Unless a row says otherwise:

- **Commercial per-bit rate:** 8 Gb/s, the same JEDEC HBM4 example rate already used in Sections 8 and 17. Bandwidth (Tb/s) = width × 8 Gb/s; TB/s = that figure ÷ 8.
- **Private per-bit rate:** 11 Gb/s. This is a *planning* rate in the neighborhood of vendor HBM4 product claims already noted in Section 8.1 (for example Micron has quoted greater than 11 Gb/s per stack). It is not a measured in-stack rate and not a JEDEC cap.
- **Military per-bit rate:** 10 Gb/s, a modest (~9%) derate from the private rate of the same width. See Section 18.4 for why.
- **Path material and loss figures:** silicon nitride baseline, 0.3 dB leftover insertion per layer after anti-reflection coating, the mid-range planning figure from Sections 6.4 and 10.3. Transition redirect ≈ 1.0 dB. Wavelength demultiplexer ≈ 3.0 dB (used only where a row packs colors as data streams). Military builds add ≈ 0.5 dB for a path-integrity monitor tap. These are planning bands, not device measurements (Section 17.5).
- **Color count:** one wavelength per layer for layer-select, up to 16. Private packing uses those same (up to) 16 colors as parallel data streams in the shaft. Stacks taller than 16 layers still use 16 packing colors in these examples; extra layers would need added addressing (angle, time, or more wavelengths) as an implementation option. Claiming "a color per layer" standing alone is too close to Samsung US9449653B2.
- **Relative energy (Rel. E):** launched *optical* energy for bits that are actually sent, relative to the C-2000 fallback (3.6 dB, source factor *S* = 1.375 at *p* = 0.70, duty cycle 1/*D* with *D* = 8), using Rel. E = 10<sup>((loss − 3.6)/10)</sup>. It does not include latch hold power, drivers, or electrical overhead on spare military lanes (spares are not assumed lit). It is **not** a measured pJ/bit and **not** a comparison with metal HBM. A published co-packaged-optics engine cited in Section 13 is "< 5 pJ/bit" including laser power (Marvell, a module result, not this stack). The table only scales the *path-loss* part of an optical budget under the Section 10.3 assumptions.
- **Deskew:** the top latch remains the deskew method. At 100–200 Gb/s shaft rates, the readout edge should be a word-rate clock or a slower deserialized edge clock (Section 17.7).
- **Layers:** 12 or 16 on commercial; 16, 20, or 24 on advanced tiers, as in the tables. 20- and 24-high stacks are Section 11.5 options, not shipping HBM heights.

### 18.3 Commercial tiers (five widths)

Aimed at data-center and AI-accelerator memory stacks. Silicon nitride baseline. Color used as **layer-select**, not as a throughput multiplier, so the recommended commercial builds stay farther from Samsung US9449653B2 and avoid demux loss. Optional 16-λ shaft packing (Section 17, Table C) is kept for C-3000 if a buyer wants fewer elevator lanes and will accept the extra loss and the closer prior art.

| ID | Bits | Rate (Gb/s) | BW (Tb/s) | BW (TB/s) | Layers | Colors (λ) | Shaft N @ R | Edge N @ R | Loss, base to top (dB) | Power left at top | Rel. E | Best-fit variant |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-2000 | 2,000 | 8 | 16 | 2.000 | 12 | 12 | 256 uniform @ 62.5 Gb/s | none (no handoff) | 3.6 | ~44% | 1.00 | Section 10 fallback. 256 × 62.5 Gb/s = 16 Tb/s, a clean fit, lowest loss in the family. |
| C-2250 | 2,250 | 8 | 18 | 2.250 | 12 | 12 | 180 @ 100 Gb/s | 360 @ 50 Gb/s | 4.6 | ~35% | 1.26 | Hybrid shaft-to-edge, 100 Gb/s shaft, redirect only, 2:1 deserialize at the edges. |
| C-2500 | 2,500 | 8 | 20 | 2.500 | 16 | 16 | 100 @ 200 Gb/s | 200 @ 100 Gb/s | 5.8 | ~26% | 1.66 | Hybrid, 200 Gb/s shaft, redirect only, 2:1 edge fan-out. |
| C-2750 | 2,750 | 8 | 22 | 2.750 | 16 | 16 | 110 @ 200 Gb/s | 220 @ 100 Gb/s | 5.8 | ~26% | 1.66 | Same variant as C-2500, scaled by width. |
| C-3000 | 3,000 | 8 | 24 | 3.000 | 16 | 16 | 120 @ 200 Gb/s | 240 @ 100 Gb/s | 5.8 | ~26% | 1.66 | Same variant; matches the Section 17.4 recommended 3,000-bit example (Table B). Optional WDM packing (about 8 shaft waveguides × 16 λ @ 200 Gb/s, 128 edge channels, ~8.8 dB) is kept as an option, not the commercial baseline. |

Check on C-2000: 2,000 × 8 Gb/s = 16 Tb/s = 2.000 TB/s. Check on C-2250: 2,250 × 8 = 18 Tb/s = 2.250 TB/s. Check on C-3000: 3,000 × 8 = 24 Tb/s = 3.000 TB/s, the same as Section 17.3.

### 18.4 Advanced tiers: Private and Military (five widths each)

The ten advanced versions use the **same five interface widths** as the commercial family, rather than a different set of bus widths. The reason is so a buyer, a lawyer, or project can compare like with like. What changes is rate, packing, layer count, materials, and hardening — the "most advanced possible" part of the request — not a sixth through tenth width.

**Decision.** Private (high-performance: supercomputers, AI labs) gets the **slightly higher raw performance**. Military (hardened: radiation-hard latches, tamper-evident paths, extreme temperature ranges, redundancy and rerouting) gets the **hardening and reliability at a slight performance cost** (10 Gb/s versus 11 Gb/s at the same width, about 9% less bandwidth, and slightly fewer layers than the matching private tier at the top two widths).

**Rationale.** A commercial or private-facing filing is less likely to draw secrecy-order review under **35 U.S.C. 181** than a filing written heavily as a military or "top secret" design (Section 11.8). While a secrecy order is in force, the application is not published, a patent is not granted, and disclosure can be restricted, which can **delay or block licensing and selling**. Putting the slightly higher peak performance on the private tiers, and describing military features as general hardening options, keeps the best-selling versions showable to commercial and private buyers. Military buyers typically value hardening, qualified temperature range, and failover over a peak-rate edge. This is a filing-and-product recommendation, not a legal conclusion.

This document **does not** claim that any of these versions is classified, and it **does not** claim that any of them is controlled under ITAR or EAR. If the owner markets a design, a data package, or a license to defense or to foreign buyers, **a lawyer should check ITAR and EAR** for that particular sale and that particular technical data, before marketing to defense. No such determination is made here.

**Private (P-series) — implementation options on the architecture.** Per-bit rate 11 Gb/s. Thin-film lithium niobate electro-optic prisms as the preferred advanced path-select (no moving parts, fast steering, natural actuator for yield rerouting). Aggressive 16-λ shaft packing so the elevator stays at a handful of physical waveguides. Taller stacks at the upper widths (20 or 24 layers; Section 11.5). Cryogenic operation (Section 11.4) is an option on P-2750 and P-3000, not assumed in the loss table. Optional light reconfiguration around a failed channel.

**Military (M-series) — implementation options on the architecture.** Per-bit rate 10 Gb/s. Silicon nitride remains the path baseline (better temperature stability than LN in an extended temperature band; Section 10.4); TFLN is kept as a reconfiguration actuator, not as the path body on every prism. Color is used as layer-select, not as dense packed streams, so a failed color does not take down sixteen data streams and the design stays farther from depending on Samsung-style WDM. About **20% spare** shaft and edge lanes, with on-the-fly rerouting around a failed or degraded path (Section 11.7). Radiation-hardened or shielded top latches (Section 11.3). Tamper-evident path monitor or package seal on every military tier (Section 11.6). Extended temperature planning band, for example −40 to +125 °C — a planning illustration, **not** a qualified rating and not a tested result. Slightly fewer layers than the matching private tier at 2,750 and 3,000 bits, for yield and a less dim top under radiation and temperature care.

| ID | Bits | Rate (Gb/s) | BW (Tb/s) | BW (TB/s) | Layers | Colors (λ) | Shaft N @ R | Edge N @ R | Loss, base to top (dB) | Power left at top | Rel. E | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-2000 | 2,000 | 11 | 22 | 2.750 | 16 | 16 pack | 7 @ 200 Gb/s × 16 λ | 112 @ 200 Gb/s | 8.8 | ~13% | 3.31 | Hybrid + WDM + TFLN. 7 × 16 × 200 Gb/s = 22.4 Tb/s capacity. |
| P-2250 | 2,250 | 11 | 24.75 | 3.094 | 16 | 16 pack | 8 @ 200 Gb/s × 16 λ | 128 @ 200 Gb/s | 8.8 | ~13% | 3.31 | 8 × 16 × 200 = 25.6 Tb/s capacity. |
| P-2500 | 2,500 | 11 | 27.5 | 3.438 | 20 | 16 pack* | 9 @ 200 Gb/s × 16 λ | 144 @ 200 Gb/s | 10.0 | ~10% | 4.37 | Taller stack. 9 × 16 × 200 = 28.8 Tb/s capacity. |
| P-2750 | 2,750 | 11 | 30.25 | 3.781 | 24 | 16 pack* | 10 @ 200 Gb/s × 16 λ | 160 @ 200 Gb/s | 11.2 | ~8% | 5.75 | Taller stack; cryogenic option. 10 × 16 × 200 = 32.0 Tb/s capacity. |
| P-3000 | 3,000 | 11 | 33 | 4.125 | 24 | 16 pack* | 11 @ 200 Gb/s × 16 λ | 176 @ 200 Gb/s | 11.2 | ~8% | 5.75 | Peak private rate in this family. 11 × 16 × 200 = 35.2 Tb/s capacity. |
| M-2000 | 2,000 | 10 | 20 | 2.500 | 16 | 16 select | 120 (100+20 spr) @ 200 Gb/s | 240 @ 100 Gb/s | 6.3 | ~23% | 1.86 | Redirect + 20% spares + rad-hard latch + tamper-evident monitor. |
| M-2250 | 2,250 | 10 | 22.5 | 2.813 | 16 | 16 select | 136 (113+23 spr) @ 200 Gb/s | 272 @ 100 Gb/s | 6.3 | ~23% | 1.86 | Same hardening, scaled. |
| M-2500 | 2,500 | 10 | 25 | 3.125 | 16 | 16 select | 150 (125+25 spr) @ 200 Gb/s | 300 @ 100 Gb/s | 6.3 | ~23% | 1.86 | Same. |
| M-2750 | 2,750 | 10 | 27.5 | 3.438 | 20 | 16 select* | 166 (138+28 spr) @ 200 Gb/s | 332 @ 100 Gb/s | 7.5 | ~18% | 2.45 | 20-layer hardened build; still below the private layer count at this width. |
| M-3000 | 3,000 | 10 | 30 | 3.750 | 20 | 16 select* | 180 (150+30 spr) @ 200 Gb/s | 360 @ 100 Gb/s | 7.5 | ~18% | 2.45 | Top military width. Bandwidth is above C-3000 (3.000 TB/s) and below P-3000 (4.125 TB/s). |

\* For stacks taller than 16 layers, the examples still use 16 packing or layer-select colors. Extra layers would need added addressing (angle, time, or more wavelengths). That is an implementation option, and more wavelengths make the Samsung distinction narrower.

Check on P-3000: 3,000 × 11 Gb/s = 33 Tb/s = 4.125 TB/s. Check on M-3000: 3,000 × 10 Gb/s = 30 Tb/s = 3.750 TB/s. Check on M-2000 spare lanes: 20 Tb/s / 200 Gb/s = 100 active shaft lanes, plus 20% = 120.

The private top (P-2750, P-3000) is **honestly tight on light**: about 8% of launched power left at the top in the planning figure, before beam spread and misalignment, at 11.2 dB. That is why those two rows list a cryogenic option and why the top latch's fire-on-change duty cycle matters even more there. If that budget is no good, drop to 16 layers, drop the demux (more shaft lanes, color as layer-select only), or come back to a commercial-style redirect-only build at the private rate.

### 18.5 Summary of all fifteen versions, and FIG. 7

FIG. 7 charts example bandwidth per tower against the five widths, for the three families, under the rates in Section 18.2. The dashed line is the JEDEC HBM4 example of 2.0 TB/s (2,048 bits at 8 Gb/s). Values are examples, not measurements.

| ID | Family | Bits | Gb/s | TB/s | Lyr | λ | Shaft | Edge | Loss dB | Rel. E | Variant |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C-2000 | Commercial | 2,000 | 8 | 2.000 | 12 | 12 | 256 unif. @ 62.5G | — (fallback) | 3.6 | 1.00 | Sec. 10 fallback |
| C-2250 | Commercial | 2,250 | 8 | 2.250 | 12 | 12 | 180 @ 100G | 360 @ 50G | 4.6 | 1.26 | Hybrid, 100G shaft |
| C-2500 | Commercial | 2,500 | 8 | 2.500 | 16 | 16 | 100 @ 200G | 200 @ 100G | 5.8 | 1.66 | Hybrid, 200G shaft |
| C-2750 | Commercial | 2,750 | 8 | 2.750 | 16 | 16 | 110 @ 200G | 220 @ 100G | 5.8 | 1.66 | Hybrid, 200G shaft |
| C-3000 | Commercial | 3,000 | 8 | 3.000 | 16 | 16 | 120 @ 200G | 240 @ 100G | 5.8 | 1.66 | Hybrid, 200G shaft |
| P-2000 | Private | 2,000 | 11 | 2.750 | 16 | 16 pack | 7 @ 200G × 16λ | 112 @ 200G | 8.8 | 3.31 | Hybrid + WDM + TFLN |
| P-2250 | Private | 2,250 | 11 | 3.094 | 16 | 16 pack | 8 @ 200G × 16λ | 128 @ 200G | 8.8 | 3.31 | Hybrid + WDM + TFLN |
| P-2500 | Private | 2,500 | 11 | 3.438 | 20 | 16 pack* | 9 @ 200G × 16λ | 144 @ 200G | 10.0 | 4.37 | Hybrid + WDM + TFLN, taller |
| P-2750 | Private | 2,750 | 11 | 3.781 | 24 | 16 pack* | 10 @ 200G × 16λ | 160 @ 200G | 11.2 | 5.75 | Hybrid + WDM + TFLN, taller |
| P-3000 | Private | 3,000 | 11 | 4.125 | 24 | 16 pack* | 11 @ 200G × 16λ | 176 @ 200G | 11.2 | 5.75 | Hybrid + WDM + TFLN, taller |
| M-2000 | Military | 2,000 | 10 | 2.500 | 16 | 16 sel. | 120 (100+20) @ 200G | 240 @ 100G | 6.3 | 1.86 | Hybrid + 20% spare, hardened |
| M-2250 | Military | 2,250 | 10 | 2.813 | 16 | 16 sel. | 136 (113+23) @ 200G | 272 @ 100G | 6.3 | 1.86 | Hybrid + 20% spare, hardened |
| M-2500 | Military | 2,500 | 10 | 3.125 | 16 | 16 sel. | 150 (125+25) @ 200G | 300 @ 100G | 6.3 | 1.86 | Hybrid + 20% spare, hardened |
| M-2750 | Military | 2,750 | 10 | 3.438 | 20 | 16 sel.* | 166 (138+28) @ 200G | 332 @ 100G | 7.5 | 2.45 | Hybrid + 20% spare, hardened |
| M-3000 | Military | 3,000 | 10 | 3.750 | 20 | 16 sel.* | 180 (150+30) @ 200G | 360 @ 100G | 7.5 | 2.45 | Hybrid + 20% spare, hardened |

\* See the footnote in Section 18.4 on stacks taller than 16 layers. Rel. E is defined in Section 18.2.

In plain words: at any given width, Private is the fastest and the most optically hungry; Military sits between Commercial and Private on bandwidth and spends some of that headroom on spares, monitors, and hardening; Commercial is the most efficient and the most conservative on packing and prior-art distance.

### 18.6 Honest limits of this family

- There is still **no prototype**. Every bandwidth, lane count, loss, and Rel. E figure is an example under Section 18.2. 11 Gb/s and 10 Gb/s are planning rates, not demonstrated inside a thinned memory stack. 100 and 200 Gb/s shaft rates are commercial / silicon-photonic lane rates cited in Section 13, not in-stack results.
- The **2,250-bit** width is confirmed (written "2225"). It is not a JEDEC width. A later product could still use 2,048 or another even figure.
- **Private packing (16-λ data streams) is the closest these examples get to Samsung US9449653B2.** It is the only way the elevator stays at about 7–11 physical waveguides at private rates. It should stay a narrow implementation option, claimed only with the short/long prisms and top latch.
- **P-2750 and P-3000 are dim at the top** (~8% left in the planning figure, at 11.2 dB, before other loss). Taller stacks plus a demux fight the heat goal unless fire-on-change, a colder option, or a less aggressive pack is used. This is a real risk, not a paper rounding error (Sections 6.4, 11.5, and 17.5).
- **Military spare lanes add packing pressure** (up to about 180 shaft lanes at M-3000). That is the cost of not using dense WDM and of keeping failover room. Net heat and yield of those extra lanes are not calculated here. A path monitor is "harder to probe, and able to raise an alarm," not unbreakable (Section 11.6).
- **High-rate shaft lasers still lean away from the earlier LED / less-heat preference**, and they still tighten the deskew budget (Section 17.7). The unified design keeps deserialized edge clocks or a word-rate readout for that reason.
- **Fifteen versions in one application, or a split**, is a lawyer-and-inventor decision (Section 11.8). This write-up recommends that a first filing be aimed at data-center, AI, and private high-performance use, with military features described generally, so the showable commercial and private tiers are less likely to be caught in a secrecy order. That is not a conclusion that a secrecy order would or would not issue.
- If the hybrid route, the high-rate lasers, or the private packing is no good, **come back to the Section 10 fallback** and keep these notes, as requested at 8:07 PM.

### 18.7 Status of this family

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion, and not a finding that the combination or any tier is patentable or free to operate. FIG. 7 and the counts in this section are examples. This section is the alternative family; the preferred improved family is Section 19. A lawyer would still need to read Samsung US9449653B2 and Micron US20240268131A1 in full before any filing, to decide how narrowly to claim the color, the handoff, the width range, and the private and military options, and to advise on secrecy-order and export-rule questions before any defense marketing.


---

## 19. Improved best-feasible version (external comb source, mostly passive stack)

This section records the direction at **** and **** on 12 November 2026, America/Los_Angeles. At 8:52 PM requested whether the design could be improved at all, or was already peak, and said required to keep the speeds but, if possible, the build easier, cheaper, and faster. At 8:57 PM requested that the best engineering estimate be taken and added to what is already on record, to make it the best feasible version, as unique as possible so the owner does not have issues, and that the fifteen versions be shown again when done.

The four changes written up here are **optional implementation options / engineering notes, not the conception.** They are added on top of **all** of the recorded elements (the 0/1 split with the common bit on the short path, bounce / fold timing, top latching storage as the deskew buffer and as fire-on-change storage, per-layer color, hybrid shaft-to-edge routing with a transition prism at about one-third height, a high-rate shaft fanning out to edge channels, and the 2,000–3,000-bit family). They are not new inventive concepts on record.

The Section 18 product family — on-base sources, thin-film lithium niobate used throughout the private tiers, and 20- or 24-layer private defaults — is **kept as an alternative option**. This Section 19 family is the **preferred improved** build under the 8:57 PM direction. Every number below is an **engineering estimate** or an **example**, with the assumptions stated. None of it is a measurement on a device, and none of it is a promise of performance.

### 19.1 The four implementation options (engineering notes)

These are the four suggestions offered after the 8:52 PM question, now used together:

1. **Move the lasers off the stack.** Put the light source on a separate, cooler, serviceable spot beside the package and feed unmodulated light in by fiber (or a short package waveguide) to a coupler at the base. The tower itself then carries **passive prism paths**. Most of the laser heat leaves the memory package. This is a known co-packaged-optics pattern (Section 19.3); the claim angle is only its use with the intra-stack combination.
2. **Use one comb laser (or a single laser plus a comb generator) to supply the per-layer colors**, instead of a bank of discrete lasers on the base. Fewer source parts, and the 16 layer colors can come from one source.
3. **Silicon nitride throughout the tower**, which is cheaper, cooler, and more temperature-stable than running thin-film lithium niobate as the body of every prism. **Thin-film lithium niobate is kept only at a few fast switching points in the shaft** (the 0/1 path-select, and optionally a small number of entrance or reroute switches). It remains a real option, not a discarded idea (Section 10.4); it is no longer the default path body on the private tiers.
4. **Fewer, faster lanes**, using the 8:07–8:10 PM high-rate shaft and edge fan-out, so there are fewer side-by-side channels to align. In this version the *laser cavities* sit off-stack; the shaft still carries the high-rate modulated light, with path-select at the few shaft switches (830).

**Fiber, honestly.** The earlier record preferred a free-space path with **no fiber**. This option uses fiber **only to deliver the source to the base coupler**. The intra-stack data path remains a free-space (or solid transparent window) prism route, with no fiber in the tower. That is a limited relaxation of "no fiber," and it is flagged as an open confirmation for the owner in Section 15.

### 19.2 How the improved architecture is built (FIG. 8)

FIG. 8a is a side view of this build, on a 12-layer example. The hybrid shaft-to-edge geometry is the same as FIG. 6. What changes is where the light is *generated*, what the tower is *made of*, and where the few active optical switches sit.

| Ref. | Element | Role in this improved version | Whose idea |
|---|---|---|---|
| 800 | External comb laser (off-stack) | A multi-wavelength continuous-wave source, physically separate from the memory stack, on a cooler and serviceable spot. One comb (or a laser plus a comb generator) can supply the per-layer colors (up to 16 in the examples). | Implementation option |
| 810 | Source-delivery fiber (or short package waveguide) | Carries unmodulated multi-color light to the base only. No fiber in the tower. | Implementation option |
| 820 | Base coupler, on the interface die (100) | Injects the delivered light into the shaft. | Implementation option |
| 830 | A few thin-film lithium niobate (or other electro-optic) switches at shaft entry | Fast 0/1 path-select, and optionally a small number of entrance or reroute switches. Not a TFLN body on every per-layer prism. | Implementation option |
| 120, 710, 720, 210, 730, 750, 300, 130 | Shaft, transition prism, edge columns, per-layer angled prisms, per-layer color, edge fan-out, top latching storage, metal power/ground | Unchanged in role from Sections 17 and 18. Silicon nitride is the path body throughout the tower. | The conception (7:27–8:19 PM), with SiN as the already-recorded baseline |

What is **not** changed, and is inherited in full: the 0-path / 1-path split with the common bit on the shorter path; top latching storage that holds until changed *and* deskews by latch-on-arrival / readout on a clock edge, provided skew stays within one clock period; bounce / folded timing and the flip flag kept as options; hybrid routing (central shaft for the lower about one-third, transition at mid-height, edges for the upper two-thirds); a high-rate short-path shaft with fewer physical lanes, fanning out to side-by-side edge channels at the top; per-layer color, claimed only in combination; power and ground remaining metal; the 2,000 / 2,250 / 2,500 / 2,750 / 3,000-bit widths, with 2,250 confirmed.

In this version, "fast shaft lasers" means **high-rate modulation of comb light in the shaft**, not laser diodes sitting on the base. The fire-on-change line from the top latch still gates when the path-select (830) and the external source need to deliver a change; the external source may also be duty-cycled or left as a continuous-wave comb that is only switched in the shaft. Either implementation is an engineering option. A word-rate or deserialized edge clock remains the comfortable deskew edge at 100–200 Gb/s (Section 17.7).

### 19.3 Prior-art check 3: external / comb sources and per-layer color (12 Nov 2026, evening)

Third focused search, 12 November 2026, about 8:57–, America/Los_Angeles. Modest Google Patents and web pass only, aimed at an external or fiber-fed laser, a comb laser supplying many colors, and per-layer wavelength use in or near a memory stack. Private notes. Publish nothing. Contact nobody. Not a freedom-to-operate opinion or a full prior-art search. Novelty below is unproven.

**Known, standing alone — do not hang a claim on these by themselves:**

- **External / remote / disaggregated lasers for co-packaged optics**, including the External Laser Small Form-Factor Pluggable (ELSFP) form factor, and multi-wavelength continuous-wave sources of 8, 16, or 32 colors under the CW-WDM MSA Technical Specifications, Rev. 1.0 (4 June 2021), https://cw-wdm.org/specifications/ . Ayar Labs' SuperNova is a published ELSFP-style external source, up to 16 wavelengths on each of 16 fibers, described as able to supply optical I/O toward compute or memory (including HBM or DRAM) at the *package-to-package* level, not as an intra-stack prism path. https://ayarlabs.com/supernova/
- **Ayar Labs US11700068B2**, "Integrated CMOS photonic and electronic WDM communication system using optical frequency comb generators," granted 11 July 2023. https://patents.google.com/patent/US11700068B2/en A laser plus a comb generator produces many continuous-wave wavelengths. Those wavelengths are supplied to a physically separate electro-optical chip (a TeraPHY-style optical I/O chiplet) that modulates them, including in a multi-chip package that may also hold an HBM stack *electrically* connected on the same substrate. This is chip-to-chip / co-packaged optical I/O with a remote comb or multi-wavelength supply. It is not per-layer angled prisms, a 0/1 short/long split, or top latching storage inside the memory stack.
- **US20250355171A1**, "Integrated Memory Device with Optical Link," published 20 November 2025. https://patents.google.com/patent/US20250355171A1/en Laser-source chips sit *adjacent to* memory chip stacks on an optical interposer; a photonic IC couples the memory; fiber-array units provide package I/O. Nearby lasers feeding a memory package are therefore already described. The intra-stack path in that application is not the prism split.
- **US20250258606A1**, "Photonic Memory Fabric for System Memory Interconnection," published 14 August 2025. https://patents.google.com/patent/US20250258606A1/en A photonic fabric for memory interconnection. The light source may sit on the photonic chip or be a remote continuous-wave laser connected by optical fiber. Remote-laser-plus-fiber into a photonic memory interface is therefore already described. It is not the intra-stack prism combination.
- **Freescale US9094135B2**, already in Section 12.2: a *shared unmodulated laser on a first die of a stack*, routed through optical TSVs and 45-degree mirrors, with a modulator on each receiving die. Closest "one source, light distributed through a stack." The 0s and 1s are made by per-die modulators, not by a short/long prism split, and there is no top latch doing fire-on-change and deskew.
- **Samsung US9449653B2**, already in Section 12.2: per-layer wavelength-selective taps on a vertical optical path through a memory stack. Color-per-layer, standing alone, remains known. It is still claimed only in combination with the short/long prisms and top latch.
- Nearby art already in the notes and not to be claimed by itself: Micron US20240268131A1 (optical vias in an HBM-style stack, outward fiber); Lightmatter US11367711B2 (optical die on a memory stack; intra-stack links stay electrical); TSMC US12210188B2 (package-level prisms, edge fiber); Intel US12313890B2 (through-substrate optical vias); Avicena microLED / free-space links between chips; EP4823313 / related 3D HBM-and-optical-connectivity stacking (optical chiplet on *top* of an HBM stack, fibers outward, electrical vias in the stack); Wisconsin US20260177883A1 and Sandia US7787719 (optical / photonic latches, not this system).

**Not found in this pass** (which means "not found here," not "does not exist"):

- An external comb or multi-wavelength laser, fiber-fed only to the base of an HBM-style stack, used to drive *the* intra-stack combination: per-layer angled prisms that split a beam into a short 0-path and a long 1-path with the common bit on the short path, top latching storage that both fires the source only on a change and deskews the two paths, and a hybrid shaft-to-edge route with a mid-stack transition and a high-rate shaft fanning out to edge channels.
- Confining thin-film lithium niobate (or other electro-optic) switching to a few shaft points in *that* combination, with silicon nitride as the passive body of the tower paths.

**Honest risks for uniqueness.** External lasers, comb sources, a 16-color CW grid, fiber into a memory or photonic package, a shared laser in a die stack, and per-layer color taps are each a crowded field. A claim that recites "an external comb laser feeding a memory stack," "a fiber-fed optical HBM," or "silicon nitride paths with a few lithium niobate switches," without the short/long prism split, top latch, and hybrid route, would likely be weak. Freescale remains close on the shared-source-through-the-stack idea. Samsung remains close on the color-per-layer element, and closer still if the 16 layer colors are also used as packed data streams (the private packing option). US20250355171A1 and US20250258606A1 make "a laser beside or remote from a memory package, delivered by waveguide or fiber" a known placement. The room, if any, is still in **the combination**, now optionally built with these source and material choices. A lawyer should read US11700068B2, US20250355171A1, US20250258606A1, Freescale US9094135B2, and Samsung US9449653B2 in full before any filing.

### 19.4 Example assumptions for the reworked family (read these first)

Speeds are **unchanged** from Section 18: commercial 8 Gb/s per bit (2.000–3.000 TB/s), private 11 Gb/s (2.750–4.125 TB/s), military 10 Gb/s (2.500–3.750 TB/s). Military still has about **20% spare** lanes and the same hardening story (radiation-hard or shielded latches, tamper-evident path monitor, extended temperature planning band, rerouting). Private still has the slightly higher raw performance. The 2,250-bit width remains confirmed.

What changes, as engineering recommendations added to the architecture:

- All fifteen versions use the external comb source (800) and source-delivery fiber (810).
- Silicon nitride is the path body in every tier. Thin-film lithium niobate is limited to the few shaft switches (830). Private no longer uses TFLN as the body of every prism.
- **Default layer count on the private and military tiers is 16**, including P-2750, P-3000, M-2750, and M-3000. The earlier 20- and 24-layer private (and 20-layer top military) builds remain an **optional capacity add-on**; they are not required to keep the TB/s figures, which come from width × per-bit rate, not from how many DRAM layers are stacked. Dropping those taller defaults is the main way this version cuts the "top two private" cooling and dim-top problem (Section 18.6) without cutting speed. A buyer who wants more layers can still take the taller option and will pay in loss, heat at the external laser, and yield.
- C-2000 keeps the Section 10 uniform packing (about 256 channels at 62.5 Gb/s, no shaft-to-edge handoff, 3.6 dB, lowest loss) *plus* the external comb, so the easiest commercial tier stays the lowest-loss one. C-2250 through C-3000 keep the hybrid route, color as layer-select, and redirect-only transition (no WDM demux), as in Section 18.3.
- Private still uses optional 16-λ shaft packing so the elevator can stay at a handful of physical waveguides. That option stays narrow against Samsung US9449653B2. Military still uses color as layer-select, not as dense packed streams.

**Planning model for in-stack optical-engine heat** (engineering estimate, not measured):

- Let \(P_0 = 10\,\text{W}\) be a planning electrical laser-plus-driver power for C-2000 at Rel. E = 1.00. Scale check, not this stack: the published "< 5 pJ/bit" co-packaged-optics module figure already cited in Section 13 (Marvell, a module result) × 16 Tb/s × a fire-on-change duty of 1/8 equals 10 W. Real power could be lower or higher; the *before / after ratio* is the more robust figure.
- \(P_\text{laser} = P_0 \times (\text{TB/s} / 2.000) \times \text{Rel. E}\), with Rel. E defined as in Section 18.2 from path loss relative to the 3.6 dB C-2000 baseline.
- **Before** (Section 18: sources on the base): about 90% of \(P_\text{laser}\) is treated as in-stack, plus path-select actuator heat (about 0.5 W on commercial silicon-nitride builds; about 2.0–3.0 W on private TFLN-throughout builds, scaled with layer count; about 0.8–1.0 W on military builds with monitors and spares) plus about 1.0 W for detectors and latch hold.
- **After** (this section): \(P_\text{laser}\) is dissipated at the external source, which can be cooled and serviced off the memory stack. In-stack residual is a planning 5% of \(P_\text{laser}\) (coupler and scatter absorption in the package), plus about 0.4 W for the few shaft switches, plus the same about 1.0 W for detectors and latch hold.
- These watts **do not** include DRAM array power, GPU power, or the cooling bill of the external laser itself. Moving heat off the stack is not the same as making it vanish. For P-3000, the planning external-laser load is still on the order of 70 W under this scale (because bandwidth and the remaining 8.8 dB path loss are unchanged); that load sits where an ELSFP-style source can be cooled, including by liquid cooling in published rack designs, not inside the memory tower.

**Relative build cost / complexity** is indexed to the previous C-2000 build = 1.00. It is a qualitative engineering index (source integration, material mix, layer count, lane packing, hardening), not a foundry quote and not a bill of materials.

### 19.5 The fifteen versions, before and after, and FIG. 8

FIG. 8b is the compact family table. FIG. 7 still charts the same bandwidths (the speeds did not change) and remains the bandwidth figure for both the Section 18 alternative and this improved family.

**Commercial (improved).** Silicon nitride tower, external comb, color as layer-select. C-2000 uses the no-handoff packing; the others use the hybrid route.

| ID | Bits | Rate (Gb/s) | BW (TB/s) | Layers | Colors (λ) | Shaft N @ R | Edge N @ R | Loss (dB) | Rel. E | Est. in-stack W, before → after | Rel. cost, before → after |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C-2000 | 2,000 | 8 | 2.000 | 12 | 12 | 256 unif. @ 62.5 Gb/s | — (no handoff) | 3.6 | 1.00 | 10.5 → 1.9 | 1.00 → 0.80 |
| C-2250 | 2,250 | 8 | 2.250 | 12 | 12 | 180 @ 100 Gb/s | 360 @ 50 Gb/s | 4.6 | 1.26 | 14.3 → 2.1 | 1.10 → 0.85 |
| C-2500 | 2,500 | 8 | 2.500 | 16 | 16 | 100 @ 200 Gb/s | 200 @ 100 Gb/s | 5.8 | 1.66 | 19.2 → 2.4 | 1.20 → 0.90 |
| C-2750 | 2,750 | 8 | 2.750 | 16 | 16 | 110 @ 200 Gb/s | 220 @ 100 Gb/s | 5.8 | 1.66 | 21.0 → 2.5 | 1.25 → 0.92 |
| C-3000 | 3,000 | 8 | 3.000 | 16 | 16 | 120 @ 200 Gb/s | 240 @ 100 Gb/s | 5.8 | 1.66 | 22.9 → 2.6 | 1.30 → 0.95 |

**Private and military (improved).** Same widths and rates as Section 18. Default 16 layers. Private keeps 16-λ packing (narrow option) and the higher 11 Gb/s rate. Military keeps 10 Gb/s, about 20% spare lanes, and hardening, with color as layer-select.

| ID | Bits | Rate (Gb/s) | BW (TB/s) | Layers | Colors (λ) | Shaft N @ R | Edge N @ R | Loss (dB) | Rel. E | Est. in-stack W, before → after | Rel. cost, before → after |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P-2000 | 2,000 | 11 | 2.750 | 16 | 16 pack | 7 @ 200 Gb/s × 16 λ | 112 @ 200 Gb/s | 8.8 | 3.31 | 43.9 → 3.7 | 1.85 → 1.15 |
| P-2250 | 2,250 | 11 | 3.094 | 16 | 16 pack | 8 @ 200 Gb/s × 16 λ | 128 @ 200 Gb/s | 8.8 | 3.31 | 49.1 → 4.0 | 1.90 → 1.18 |
| P-2500 | 2,500 | 11 | 3.438 | 16 | 16 pack | 9 @ 200 Gb/s × 16 λ | 144 @ 200 Gb/s | 8.8 | 3.31 | 71.1 → 4.2 | 2.15 → 1.22 |
| P-2750 | 2,750 | 11 | 3.781 | 16 | 16 pack | 10 @ 200 Gb/s × 16 λ | 160 @ 200 Gb/s | 8.8 | 3.31 | 101.8 → 4.5 | 2.40 → 1.25 |
| P-3000 | 3,000 | 11 | 4.125 | 16 | 16 pack | 11 @ 200 Gb/s × 16 λ | 176 @ 200 Gb/s | 8.8 | 3.31 | 110.7 → 4.8 | 2.50 → 1.28 |
| M-2000 | 2,000 | 10 | 2.500 | 16 | 16 select | 120 (100+20 spr) @ 200 Gb/s | 240 @ 100 Gb/s | 6.3 | 1.86 | 22.8 → 2.6 | 1.55 → 1.15 |
| M-2250 | 2,250 | 10 | 2.813 | 16 | 16 select | 136 (113+23 spr) @ 200 Gb/s | 272 @ 100 Gb/s | 6.3 | 1.86 | 25.4 → 2.7 | 1.60 → 1.18 |
| M-2500 | 2,500 | 10 | 3.125 | 16 | 16 select | 150 (125+25 spr) @ 200 Gb/s | 300 @ 100 Gb/s | 6.3 | 1.86 | 28.0 → 2.9 | 1.65 → 1.22 |
| M-2750 | 2,750 | 10 | 3.438 | 16 | 16 select | 166 (138+28 spr) @ 200 Gb/s | 332 @ 100 Gb/s | 6.3 | 1.86 | 39.9 → 3.0 | 1.85 → 1.25 |
| M-3000 | 3,000 | 10 | 3.750 | 16 | 16 select | 180 (150+30 spr) @ 200 Gb/s | 360 @ 100 Gb/s | 6.3 | 1.86 | 43.3 → 3.1 | 1.95 → 1.28 |

Check on speeds (unchanged): C-2000 2,000 × 8 Gb/s = 2.000 TB/s; C-3000 3,000 × 8 = 3.000 TB/s; P-2000 2,000 × 11 = 2.750 TB/s; P-3000 3,000 × 11 = 4.125 TB/s; M-2000 2,000 × 10 = 2.500 TB/s; M-3000 3,000 × 10 = 3.750 TB/s. Check on P-3000 after Rel. E: 8.8 dB versus 3.6 dB is 5.2 dB, and \(10^{0.52} \approx 3.31\). Check on P-3000 planning laser power after: \(10 \times (4.125 / 2.000) \times 3.31 \approx 68\,\text{W}\) at the *external* source; in-stack is \(0.05 \times 68 + 0.4 + 1.0 \approx 4.8\,\text{W}\). Check on M-3000 spare lanes: 30 Tb/s / 200 Gb/s = 150 active shaft lanes, plus 20% = 180.

In plain words: **the speeds are the same fifteen numbers as before.** What changes is the heat *in the tower* and how hard the tower is to build. The top two private tiers, which were the cooling problem (about 100–110 W planning in-stack under the Section 18 build, and only about 8% of launched light left at a 24-layer top), drop to an estimated **about 4.5–4.8 W in-stack**, with about **13% of launched light left at a 16-layer top**, and a relative build-cost index down from about 2.4–2.5 to about 1.25–1.28. Commercial in-stack heat falls to a roughly 2 W class. Military in-stack heat falls to a roughly 3 W class, with hardening and the spare lanes kept. The external laser still has to be powered and cooled; for the top private tier that planning load is still large, just no longer inside the memory stack.

### 19.6 Draft claim angles 23–26 (continue from angle 22)

These are draft angles, not finished claims. They are written on the improved *build* of the already-claimed combination. Do not hang any of them on an external laser, a comb source, a fiber feed, silicon nitride, or a few lithium niobate switches standing alone.

**Independent — improved source and material arrangement, limited to the combination.**

23. The stacked memory device of angle 19 (or of angle 1 with the hybrid route of angle 15), in which the source that fires upward into the free-space intra-stack path is an **external, off-stack** multi-wavelength or comb laser, the unmodulated light being delivered by an optical fiber or a short package waveguide **only as far as a coupler at the base** of the stack, the intra-stack data path remaining a free-space or solid-window prism path with **no fiber in the tower**; in which the tower paths are predominantly **passive silicon nitride**; and in which any thin-film lithium niobate or other electro-optic switching elements are **confined to a few fast switching points in the shaft** (including 0/1 path-select, and optionally entrance or reroute switches), rather than being the body of each per-layer prism. All of the elements of angle 19 remain: the short/long 0/1 split with the more common bit on the shorter path, the top latching storage that both holds until changed so the source or path-select emits or switches on a change and deskews by latch-on-arrival / readout on a clock edge, the hybrid shaft-to-edge route with a high-rate shaft and edge fan-out, and per-layer color coding claimed only in combination with that short/long split and that top storage. A lawyer must distinguish the source-placement element from Ayar Labs US11700068B2, from ELSFP / CW-WDM external sources, from US20250355171A1 and US20250258606A1, and from Freescale US9094135B2, and must still distinguish the color element from Samsung US9449653B2. Do not claim "an external comb laser for a memory package," "fiber into a memory stack," or "silicon nitride with a few lithium niobate switches" in general.

**Dependents.**

24. The device of angle 23, in which the external source is a **single comb laser**, or a single laser plus a comb generator, that supplies the plurality of per-layer wavelengths (up to 16 in the examples), so that a bank of discrete in-package lasers is not required. Do not claim optical frequency combs, or a remote comb feeding a photonic chip, in general (US11700068B2 already occupies that source architecture for chip-to-chip optical I/O).

25. The device of angle 23 or 24, in which a high-rate modulated path on the shorter-path shaft is arranged with few physical shaft waveguides relative to the edge, and the transition prism fans that path out into a larger number of side-by-side edge channels that feed the top latching storage — that is, the 8:10 PM packing, used with the external comb source of angle 23 rather than with laser diodes on the base.

26. The device of angle 23, 24, or 25, presenting a data width in the range of about 2,000 to about 3,000 bits per stack, including 2,000, 2,250, 2,500, 2,750, and 3,000 bits (2,250 confirmed), and configurable as a commercial, private, or military tier as in angles 20–22, with the improved source and material arrangement of angle 23. The per-bit rates (8, 11, and 10 Gb/s) and the in-stack power and cost figures in Section 19.5 are examples, not measured device rates or a bill of materials.

Angles 23–26 should be drafted so that the Section 18 alternative (sources on the base, TFLN as a broader path-select option, taller private stacks) remains available, and so that the Section 10 fallback remains available if the hybrid route is not used. A first filing can emphasize 19 and 23 together, with 24 as a preferred source form, and with 21–22 and 26 for the family. Military detail should still be described generally because of secrecy-order risk (Sections 11.8 and 18.4).

### 19.7 Honest limits of this improved version

- There is still **no prototype**. Every watt, Rel. E, loss, and cost index in this section is an engineering estimate under Section 19.4. The 5 pJ/bit starting point is a published *module* figure, not an in-stack result. Absolute watts could move a lot if duty cycle, wall-plug efficiency, or path loss differ; the before/after *ratio* is the figure to trust first.
- **Moving heat off the stack does not delete it.** P-3000 still has a planning external-laser load on the order of 70 W under this scale. That is why published ELSFP designs talk about serviceability and even liquid cooling of the light source. The win claimed here is in-stack cooling and a mostly passive tower, not a 70 W-free system.
- **16-layer defaults cut capacity, not speed.** A 24-layer P-3000 remains possible as an option, and would return toward the old 11.2 dB / ~8%-at-the-top budget (Section 18.4) even with an external laser. The external laser would then have to launch still more power. This write-up does not pretend the taller option became easy.
- **Private 16-λ packing is still the closest approach to Samsung US9449653B2** on the color-as-data-stream element. It should stay a narrow option. Commercial and military builds that use color only as layer-select stay farther from that art.
- **Fiber attach is a new yield and alignment step**, even though it removes in-package laser integration. The original "no fiber" preference is only relaxed for source delivery; the owner should confirm that (Section 15).
- **External lasers, combs, and remote light into a memory package are known.** Uniqueness, if any, remains the combination (Section 19.3). A lawyer has more close art to read than after the first two passes.
- If the external source, the fiber feed, or the few-switch TFLN arrangement is no good, **come back to the Section 18 family or the Section 10 fallback** and keep these notes, as requested at 8:07 PM for the earlier variant.

### 19.8 Status of this improved version

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion, and not a finding that the combination or any tier is patentable or free to operate. FIG. 8 and the counts in this section are examples. The Section 18 family is retained as the alternative. A lawyer would still need to read the patents listed in Section 19.3, in full, before any filing, and to advise on how narrowly to claim the source placement, the comb, the fiber-to-base feed, and the private packing option, and on secrecy-order and export-rule questions before any defense marketing.


---

## 20. High-width family: highest realistic bit width, then lower tiers

This section records the decisions at **** and **** on 12 November 2026, America/Los_Angeles. At 9:10 PM approved using fiber only for source delivery to the base, with the intra-stack path remaining free of fiber: "Yes it's ok it's better." At 9:16 PM noted: "."

This family uses the **improved best-feasible architecture** of Section 19 (external comb laser, fiber only to the base, silicon nitride tower, thin-film lithium niobate only at a few shaft switches, high-rate shaft lanes fanning out to edge channels), together with **all** of the recorded elements (the 0/1 short/long split with the common bit on the short path, top latching storage as deskew and fire-on-change, hybrid shaft-to-edge routing, per-layer color claimed only in combination). The 2,000–3,000-bit families in Sections 18 and 19 are **kept as alternatives**. Those earlier families top out at 3.000–4.125 TB/s, which is behind a published HBM4E stack at 4 TB/s (Section 20.1). This section was the preferred family under the 9:16 PM direction. Under the 9:28 PM and 9:31 PM directions it is **kept as an alternative**; Section 21 is the preferred family (16,384-bit top, nine headline versions).

Every number below is an **engineering estimate** or an **example**, with the assumptions stated. None of it is a measurement on a device, none of it is a promise of performance, and none of it is a JEDEC specification.

### 20.1 Competitive context (cited sources)

**HBM4E, as published by Samsung.** Samsung's HBM product page states that HBM4E delivers "up to 64 GB of capacity and 4 TB/s of bandwidth in a single 16-high stack, with I/O speeds of up to 16 Gbps per pin," and lists the organization as 2,048. https://semiconductor.samsung.com/dram/hbm/ Check: 2,048 bits × 16 Gb/s = 32,768 Gb/s = 4,096 GB/s = 4.096 TB/s, which matches the "4 TB/s" product figure. (The same page lists Samsung HBM4 as 2,048 bits at up to 13.0 Gbps and "up to 3,300 GB/s"; 2,048 × 13 / 8 = 3,328 GB/s, consistent with that rounding.) The earlier 2,000–3,000-bit, 8 Gb/s commercial family in Sections 18–19 (2.000–3.000 TB/s) is behind this published HBM4E stack. That is why the widths and the commercial per-bit rate are raised here.

**HBM5 is not yet a finished standard.** Three publicly discussed pieces, which do not agree on every number, are:

- Samsung, as reported by Anton Shilov, *Tom's Hardware*, 2 September 2026: at a Memory Executive Summit before Semicon Taiwan 2026, Choi Jang-seok (memory product planning, Samsung DS) said the goal of HBM5 is to "double the performance and improve the performance per watt by 20% compared to the HBM4E generation," with stacks "currently under development." The article discusses a 2028–2029 timing and says that doubling bandwidth could be done by raising the per-pin rate, by doubling the interface from 2,048 to 4,096 bits, or by some mix, and that a 4,096-bit HBM5 width "has so far been envisioned by KAIST and Marvell" and "is certainly not an even semi-official confirmation of the specification's target." https://www.tomshardware.com/pc-components/dram/samsung-teases-new-hbm5-with-twice-the-performance-of-hbm4e-ambitious-data-transfer-rates-could-hint-at-4-096-bit-interface
- That same *Tom's Hardware* article then writes that doubling would result in "around 4 TB/s per stack already in 2028 – 2029," and later refers to "HBM4E (2 TB/s per stack)." That arithmetic does **not** match Samsung's published HBM4E product figure of 4 TB/s (see above). If one instead doubles Samsung's published 4 TB/s HBM4E, a "2× HBM4E" goal would be **about 8 TB/s** per stack. That 8 TB/s figure is an **illustrative reading**, not a JEDEC number and not a number Samsung is quoted as stating. This write-up uses it as a conservative planning bar for the *top* of the family, and still sizes the *lowest* commercial tier to clearly beat the 4 TB/s HBM4E product figure (and, as it happens, to sit at or slightly above 8 TB/s as well).
- Marvell, Michael Kanellos, "The Rapid Road Ahead for Custom HBM," 17 December 2024: Will Chu (Marvell) is quoted that "With HBM5, the interface is expected to double to 4096-bits per device." In the same post, Sunny Kang (SK Hynix) is quoted: "We don’t have the HBM5 definition at the moment." This is an industry expectation, not a published standard. https://www.marvell.com/blogs/the-rapid-road-ahead-for-custom-hbm.html

**Custom HBM with serial die-to-die links, and zHBM (3D-on-GPU).** Reporting from Hot Chips 2026 (Subbu, *Chip Log*, 12 September 2026) describes Samsung's direction after standard HBM4 as **custom HBM (cHBM)**: replace the wide parallel JEDEC interface to the GPU with a narrower, faster **serial die-to-die (D2D) link**, move the memory controller onto an advanced-logic base die, and leave the interface between that base die and the DRAM stack as a standard-style stack interface. The same report describes **zHBM** as Samsung's "ultimate solution": "true 3D vertical integration of the xPU and C-die stack, eliminating the 2.5D interposer," with the DRAM stack placed **directly on top of the GPU**, coupled through hybrid bonding. Samsung is reported to have compared one GPU with four HBM4E stacks against one GPU with four zHBM stacks, on a 1,200 W budget: DRAM bandwidth rising about 230%, from roughly 13.6 TB/s to 32 TB/s, with DRAM power falling by about 100 W. The same article flags the open thermal question of stacking DRAM on a hot compute die. https://www.chiplog.io/p/hbms-bandwidth-roadmap-and-who-is Samsung's own foundry blog describes custom HBM as using a D2D interface to the SoC and a foundry-logic base die with an integrated controller. https://semiconductor.samsung.com/news-events/tech-blog/advancing-high-performance-compute-with-customized-foundry-logic-memory-integration/

Those approaches are compared honestly with this family in Section 20.5. They are not claimed as part of the invention.

### 20.2 Highest realistic bit width (engineering estimate)

The limit that was asked for is the highest **realistic bit width per stack**, under the improved architecture, not the highest number that can be written on a slide. The limits considered were: optical loss to the top layer; wavelength count from the comb; lane rate; footprint of the shaft and edge channels; laser power and heat at the *external* source; and base-die SerDes / area, including the electrical beachfront to a GPU if the width had to be presented as parallel pins.

**Common planning assumptions, unless a row says otherwise** (all examples, not measurements):

- 16-layer default, as in Section 19. Per-layer leftover insertion 0.3 dB, transition redirect 1.0 dB, wavelength demultiplexer 3.0 dB, total 8.8 dB to the top (Rel. E = 3.31 versus the old 3.6 dB C-2000 baseline). Military adds about 0.5 dB for a path-integrity monitor (9.3 dB, Rel. E = 3.72). About 13% of launched light is left at the top in the 8.8 dB commercial/private planning figure, before beam spread and misalignment — the same tight-but-usable budget as Section 19, because layer count is not increased. Loss to the top therefore **does not, by itself, cap the bit width**: more bits are more parallel channels, each with the same per-channel loss. Loss *does* raise the external laser power, because Rel. E multiplies launch energy.
- Comb / color count: up to **16 wavelengths**, the CW-WDM MSA 16-color grid already cited in Section 19.3, used here as packed data streams in the shaft so that a modest number of physical waveguides can carry the throughput. This packing is closer to Samsung US9449653B2 than the old commercial "color as layer-select only" rows, and it is still **claimed only in combination** with the short/long prisms and top latch. A 32-color grid exists in the same MSA, but it is tighter to filter and even closer packing art, and it is not used as the baseline.
- Lane rate: **200 Gb/s** per wavelength in the shaft, the same CPO / silicon-photonic planning rate already cited in Section 13, **not** an in-stack measurement. Edge fan-out after demultiplexing is at the same rate in these counts (edge channels ≈ shaft waveguides × 16).
- External-laser power uses the Section 19 planning model: \(P_\text{laser} = 10\,\text{W} \times (\text{TB/s} / 2.000) \times \text{Rel. E}\), and in-stack heat is about 5% of that laser power plus about 1.4 W for the few shaft switches, detectors, and latch hold. The 10 W / 2.000 TB/s / Rel. E = 1 anchor is still the published "< 5 pJ/bit" module figure × duty 1/8. Absolute watts could move a lot; the comparisons between tiers are the more robust figures.
- Shaft footprint: an HBM-class die is on the order of a centimeter on a side (Samsung describes a typical HBM package as around 1–2 cm² on the product page cited above). At a 25 μm waveguide pitch, about 40–60 physical shaft waveguides occupy about 1.0–1.5 mm, which still fits a central "elevator" of the kind in FIG. 6 and FIG. 8. Several hundred unpacked shafts would not.

**What is *not* the binding limit, at the width chosen below.** At 16 λ × 200 Gb/s, 52 physical shaft waveguides carry the 20.480 TB/s top private row (8,192 bits at 20 Gb/s). Military spare lanes raise that to about 57 waveguides at the top military row. That is still a modest shaft, not a packing wall. Optical loss to a 16-layer top is unchanged from Section 19.

**What *is* the binding limit.** Two things rise linearly with throughput, and they are why the top is set at **8,192 bits** rather than 16,384:

1. **External laser power and the source farm.** Under the planning model, the top private row needs about **339 W** of laser-plus-driver power off the stack, and the top military row about **343 W**. That is a farm of liquid-coolable ELSFP-class sources, not one small pluggable (Ayar's SuperNova, already cited, is described as able to supply light for 256 channels / 16 Tb/s bidirectional — a much smaller number). This is the primary limiter. Moving that heat off the tower is still the Section 19 win; it does not make 300-plus watts disappear. A 16,384-bit private row at 20 Gb/s would be about 41 TB/s and about 680 W planning, with about 102 shaft waveguides, which this write-up does not call a best-feasible build.
2. **Base-die SerDes / area, and the GPU beachfront if the width were electrical and parallel.** 8,192 bits is **four times** HBM4E's 2,048-bit organization. Presenting 8,192 parallel electrical pins across a classic HBM interposer is the kind of beachfront problem that is already driving Samsung's custom-HBM move to a *narrower* serial D2D link (Section 20.1). So 8,192 is treated here as a **logical / intra-stack interface width** — the width of the optical data path through the tower — not as a claim that the GPU must see 8,192 electrical microbumps. Getting that logical width on and off the package, in a realistic build, points to an optical hop or a serial D2D hop from the base to the processor (an **implementation option**, not the conception, and not to be claimed as optical GPU I/O or serial D2D in general). Even as a logical width, the base still has to serialize and drive on the order of 50 high-rate WDM shaft lanes, which is already a large photonic base.

**The width chosen.** The highest realistic bit width under those limits is **8,192 bits** per stack. That is 4× HBM4E's 2,048 and 2× the 4,096-bit HBM5 width that Marvell and others have *expected* (not standardized). Four lower widths are then stepped down by 1,024 bits, giving five versions: **4,096 / 5,120 / 6,144 / 7,168 / 8,192**. The lowest commercial row, at a 16 Gb/s per-bit planning rate in the same neighborhood as Samsung's published HBM4E pin rate, is 8.192 TB/s — clearly above HBM4E's 4 TB/s, and at or slightly above the illustrative 8 TB/s "2× published HBM4E" reading. The top private row is 20.480 TB/s, well above that 8 TB/s bar.

### 20.3 Rates, and the fifteen versions (FIG. 9)

**Planning per-bit rates, not JEDEC caps and not in-stack measurements:**

- **Commercial: 16 Gb/s**, in the same neighborhood as Samsung's published HBM4E pin rate of up to 16 Gbps. The commercial family beats published HBM4E by being *wider* (4,096–8,192 versus 2,048), not by inventing a faster pin.
- **Private: 20 Gb/s**, a planning rate about 25% above commercial, so private stays slightly ahead of military at the same width.
- **Military: 18 Gb/s**, about 10% below private and 12.5% above commercial, with about **20% spare** shaft and edge lanes, radiation-hard or shielded latches, a tamper-evident path monitor, an extended temperature planning band, and rerouting, as in Section 18.4.

Bandwidth (TB/s) = width × rate (Gb/s) ÷ 8,000. Check on C-4096: 4,096 × 16 ÷ 8,000 = 8.192 TB/s. Check on P-8192: 8,192 × 20 ÷ 8,000 = 20.480 TB/s. Check on M-8192: 8,192 × 18 ÷ 8,000 = 18.432 TB/s. Check on HBM4E: 2,048 × 16 ÷ 8,000 = 4.096 TB/s.

Relative build cost / complexity is a new index, **C-4096 = 1.00**. It is a qualitative engineering index (laser-farm size, SerDes, packing, hardening), not a foundry quote. This family is a larger, more expensive class than the old C-2000 improved build in Section 19; the two indices should not be mixed.

FIG. 9(a) charts the fifteen bandwidths against the five widths, with a dashed line at Samsung's published 4 TB/s HBM4E and a dotted line at the illustrative 8 TB/s reading. FIG. 9(b) is the compact table.

| ID | Bits | Rate (Gb/s) | BW (TB/s) | Shaft N (16 λ @ 200 Gb/s) | Edge N @ 200 Gb/s | Loss (dB) | Rel. E | Est. in-stack W | Est. ext. laser W | Rel. cost |
|---|---|---|---|---|---|---|---|---|---|---|
| C-4096 | 4,096 | 16 | 8.192 | 21 | 336 | 8.8 | 3.31 | 8.2 | 135.6 | 1.00 |
| C-5120 | 5,120 | 16 | 10.240 | 26 | 416 | 8.8 | 3.31 | 9.9 | 169.5 | 1.12 |
| C-6144 | 6,144 | 16 | 12.288 | 31 | 496 | 8.8 | 3.31 | 11.6 | 203.4 | 1.25 |
| C-7168 | 7,168 | 16 | 14.336 | 36 | 576 | 8.8 | 3.31 | 13.3 | 237.3 | 1.38 |
| C-8192 | 8,192 | 16 | 16.384 | 41 | 656 | 8.8 | 3.31 | 15.0 | 271.2 | 1.50 |
| P-4096 | 4,096 | 20 | 10.240 | 26 | 416 | 8.8 | 3.31 | 9.9 | 169.5 | 1.23 |
| P-5120 | 5,120 | 20 | 12.800 | 32 | 512 | 8.8 | 3.31 | 12.0 | 211.8 | 1.38 |
| P-6144 | 6,144 | 20 | 15.360 | 39 | 624 | 8.8 | 3.31 | 14.1 | 254.2 | 1.54 |
| P-7168 | 7,168 | 20 | 17.920 | 45 | 720 | 8.8 | 3.31 | 16.2 | 296.6 | 1.69 |
| P-8192 | 8,192 | 20 | 20.480 | 52 | 832 | 8.8 | 3.31 | 18.3 | 338.9 | 1.85 |
| M-4096 | 4,096 | 18 | 9.216 | 24+5 spr (29) | 464 | 9.3 | 3.72 | 10.0 | 171.4 | 1.31 |
| M-5120 | 5,120 | 18 | 11.520 | 29+6 spr (35) | 560 | 9.3 | 3.72 | 12.1 | 214.3 | 1.47 |
| M-6144 | 6,144 | 18 | 13.824 | 35+7 spr (42) | 672 | 9.3 | 3.72 | 14.3 | 257.1 | 1.63 |
| M-7168 | 7,168 | 18 | 16.128 | 41+9 spr (50) | 800 | 9.3 | 3.72 | 16.4 | 300.0 | 1.79 |
| M-8192 | 8,192 | 18 | 18.432 | 47+10 spr (57) | 912 | 9.3 | 3.72 | 18.5 | 342.8 | 1.94 |

Military shaft counts are active lanes plus about 20% spares, rounded up. Edge counts in the military rows include the spare capacity. 16-layer default throughout; 20- or 24-layer capacity remains an optional add-on and would worsen the loss and the laser load, as in Section 19.

In plain words: the **lowest commercial tower is already at 8.192 TB/s**, twice the published HBM4E stack and at or slightly above an 8 TB/s reading of "2× HBM4E." The **top private tower is at 20.480 TB/s**, with about 18 W estimated in the stack and about 339 W at the external laser farm. In-stack heat stays in a roughly 8–18 W band because the lasers are off the tower; the bill that grows with width is the **external source**.

### 20.4 What limits the top tier (P-8192 / M-8192)

The top width is not limited by shaft packing at the stated 16 λ × 200 Gb/s (about 52–57 physical elevator waveguides still fit a central shaft), and it is not limited by a worse per-channel loss than Section 19 (the stack is still 16 layers). It **is** limited by:

1. **External laser power first** — about 339–343 W planning at the top private and military rows, a multi-module source farm that has to be powered, cooled, and yielded. A further doubling of width, at the private rate, would push that planning load toward 680 W, which this write-up does not treat as best-feasible.
2. **Base-die SerDes and, if it were required, electrical beachfront** — 8,192 logical bits, and on the order of 50 WDM shaft lanes, is already a large photonic base. Forcing the same width out as parallel electrical pins to a GPU would fight the beachfront limits that are already pushing the industry toward serial D2D (Section 20.1 and 20.5).
3. **Secondary, but real:** tighter deskew at the private 20 Gb/s rate still wants a word-rate or deserialized edge clock (Section 17.7); 16-λ packing stays close to Samsung US9449653B2 on the color-as-stream element and must stay a combination claim; there is still no prototype.

A buyer who does not want a 300-plus-watt source farm can stop at C-4096 / P-4096 / M-4096 (about 136–171 W planning at the laser, 8.2–10.0 W in-stack, 8.192–10.240 TB/s) and still clear published HBM4E.

### 20.5 Honest comparison with serial-link custom HBM and with zHBM

These are different answers to the memory-wall problem. This write-up does **not** claim that the tower beats Samsung's roadmap, and it does not claim freedom to operate around it.

**Custom HBM / serial D2D** (cHBM, and related NVHBM-style efforts as reported in the same *Chip Log* piece) keeps a conventional DRAM stack and changes how the *package* talks to the GPU: a narrower, faster serial link and a smarter logic base die, instead of a wider and wider parallel JEDEC PHY. That directly attacks beachfront and PHY area, which is the right problem if the stack-to-GPU wires are the bottleneck. It does **not**, by itself, replace the intra-stack data TSVs with a prism path, a 0/1 short/long split, or top latching optical storage. the logical 8,192-bit tower is trying to scale *inside* the stack with light. If that logical width is then carried to the GPU, a realistic build would likely *use* a serial or optical hop for that last jump, rather than fight cHBM by inventing an 8,192-pin electrical PHY. The two ideas can sit next to each other as options; they are not the same invention, and a serial D2D hop is not to be claimed in general.

**zHBM** puts the DRAM stack *on top of the GPU* and drops the 2.5D interposer. The reported Samsung comparison (four HBM4E stacks at about 13.6 TB/s versus four zHBM stacks at about 32 TB/s, about 100 W less DRAM power, on a 1,200 W budget) is a *package-level* figure, not an apples-to-apples one-tower number. If it were split evenly, 32 TB/s across four stacks is 8 TB/s per stack — in the same neighborhood as this family's *lowest* commercial row, and well below this family's top row *on paper*. That is not a claim that a paper optical tower beats a vendor 3D stack. zHBM's advantages, as described, are shorter vertical distance, no beachfront limit on the GPU edge, and lower pJ/bit; its open problem, as the same report states, is **heat**, because the DRAM now sits on the hot compute die. the architecture is the other way around: it keeps the memory stack *beside* the processor, where it can be cooled on its own, and it moves the *laser* heat off the memory stack. It does not get zHBM's short 3D path or its full-face bonding density. zHBM is also a manufacturing path inside a company that already makes HBM; this remains an unbuilt concept.

**Bottom line.** Against today's published HBM4E, the new family's lowest commercial row is ahead on the planning bandwidth (8.192 versus 4 TB/s) by being twice as wide at a similar pin-rate neighborhood. Against a possible HBM5 at ~8 TB/s, the lowest commercial row is about even to slightly ahead, and the top private row is well ahead *on the paper rates*. Against zHBM and serial custom HBM, the honest distinction is architectural (intra-stack optics and off-stack lasers, versus serial package I/O or 3D-on-GPU), not a proven performance win. A lawyer and a buyer would treat the vendor roadmaps as the thing a product has to live with, and this family as a design to be proven.

### 20.6 Draft claim angles 27–28 (continue from angle 26)

These are draft angles, not finished claims. They extend the width range of the improved build. Do not hang them on "a 4,096-bit or 8,192-bit memory interface" in general, and do not claim serial D2D links or optical GPU I/O standing alone.

27. The device of angle 23, 24, 25, or 26, in which the base / interface presents a **logical** data width in the range of about 4,096 to about 8,192 bits per stack, including example widths of 4,096, 5,120, 6,144, 7,168, and 8,192 bits. The per-bit rates (16, 20, and 18 Gb/s in the commercial, private, and military examples) and the power figures in Section 20.3 are planning examples, not measured device rates. A lawyer must distinguish a mere "wider than 2,048-bit HBM interface" from this optical-stack combination; some public HBM5 discussion already expects 4,096 bits (Section 20.1).

28. *(Implementation option, not the conception.)* The device of angle 27, in which the logical width of angle 27 is carried between the stack's base and a processor by an optical hop or by a serial die-to-die electrical link, rather than by presenting the full bit width as parallel electrical pins on a classic interposer beachfront. Do not claim co-packaged optical I/O, ELSFP-style source delivery, or serial D2D / custom-HBM interfaces in general (those are already a crowded field; Section 20.1).

Angles 20 and 26, which recited the earlier 2,000–3,000-bit range, remain available for the alternative families in Sections 18 and 19. A first filing can emphasize 19 and 23 with 27 for this preferred width range, and can keep 28 as a narrow build option.

### 20.7 Honest limits of this high-width family

- There is still **no prototype**. Every bandwidth, watt, and cost index is an engineering estimate under Section 20.2. 16, 18, and 20 Gb/s are planning rates, not in-stack results. 200 Gb/s shaft rates remain CPO / module rates cited in Section 13.
- **HBM5 is not a finished standard.** The 4,096-bit width is an expectation (Marvell; discussed by *Tom's Hardware*), not a JEDEC cap. The 8 TB/s "2× HBM4E" bar used here is an illustrative reading of Samsung's "double HBM4E" goal against Samsung's published 4 TB/s HBM4E product figure; *Tom's Hardware*'s own arithmetic in that article used a 2 TB/s HBM4E baseline and arrived at about 4 TB/s. Both readings are disclosed in Section 20.1.
- **External laser power at the top is large** (about 339–343 W planning). In-stack heat stays much lower (about 18 W) only because those watts sit off the tower. A source farm of that size has to be designed, cooled, and paid for.
- **8,192 bits is a logical width.** It is not a claim that a classic HBM interposer can carry 8,192 parallel electrical pins. Angle 28 is an implementation option for that reason.
- **16-λ packing is used across this family**, including commercial, because layer-select-only color would require several hundred shaft lanes at these throughputs. That is closer to Samsung US9449653B2 than the old commercial rows, and it must stay a combination claim.
- The earlier 2,000–3,000-bit families remain available if a buyer or a lawyer wants a smaller, cooler, farther-from-this-art first product, with the honest admission that those rows are behind published HBM4E on bandwidth.
- If the 8,192-bit top, the 20 Gb/s private rate, or the source-farm power is no good, step down the width or the rate, or come back to the Section 19 family, and keep these notes.

### 20.8 Status of this high-width family

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion, and not a finding that the combination, the width range, or any tier is patentable or free to operate. FIG. 9 and the counts in this section are examples. This family is now an alternative; Section 21 is the preferred family. Sections 18 and 19 remain alternative families as well. A lawyer would still need to read the patents listed in Section 19.3, and to take account of the HBM4E product facts and the custom-HBM / zHBM roadmap in Section 20.1, before any filing.


---

## 21. Highest-width family: 16,384 bits at the top, nine headline versions

> **Superseded for headline numbers by Section 23 (thermally corrected family, 12 November 2026, 10:43– direction).** This section is kept unchanged as a record; its in-stack watts used a power model that the private verification report (`verification/REPORT.pdf`) found non-physical.

This section records the decisions at **** and **** on 12 November 2026, America/Los_Angeles. At 9:28 PM noted: "." At 9:31 PM noted: "."

The "16" in the 9:28 PM request is the 16,384-bit width that Section 20 had set aside as not best-feasible (about 680 W planning and about 102 shafts under the older conservative model at a 20 Gb/s private rate). This section attacks those limits, takes **16,384 bits as the top logical width**, and then, under the 9:31 PM direction, ships a **nine-version headline family**: three widths (entry / mid / top) in each of the commercial, private, and military lines. Memory makers typically offer a small number of SKUs per generation — often a couple of stack-height or density options under one interface organization — not five different bit-widths. Three widths per line is a good / better / best pattern, and nine versions is closer to how a generation is actually sold than fifteen. That reading is a product-line observation, not a cited Samsung or JEDEC SKU count.

On-GPU and closer placement, which is what lets the 16,384-bit logical width avoid a 16,384-pin electrical beachfront, is written up in Section 22, with FIG. 11.

This family still uses the **improved best-feasible architecture** of Section 19 (external comb laser, fiber only to the base, silicon nitride tower, thin-film lithium niobate only at a few shaft switches, high-rate shaft lanes fanning out to edge channels), together with **all** of the recorded elements. The Section 20 family (logical widths 4,096–8,192 bits, fifteen versions) and the earlier 2,000–3,000-bit families in Sections 18 and 19 are **kept as alternatives**. A five-width, fifteen-version breakdown of *this* 8,192–16,384-bit range is kept as an **appendix** in Section 21.6, not as the headline offer.

### 21.1 What was limiting 16,384 bits, and how those limits are attacked

Section 20 treated 8,192 bits as the top realistic logical width. The two binding limits were **external laser power** (about 339–343 W planning at P-8192 / M-8192 under the Section 19/20 conservative path budget) and **base-die SerDes / beachfront** if that width had to be presented as parallel electrical pins. A private 16,384-bit row at 20 Gb/s would have been about 40.960 TB/s, about 680 W planning, and about 102 shafts at 16 λ × 200 Gb/s — not best-feasible under that model.

The following are **engineering attacks on those limits**, not new conception and not measured results:

1. **Tightened path-loss planning budget (best-feasible, or BF).** The Section 19/20 conservative budget (CB) was 8.8 dB mid-range (0.3 dB per layer × 16, plus about 1.0 dB for the shaft-to-edge redirect, plus about 3.0 dB for WDM demultiplex), giving a relative energy of about 3.31 against a 3.6 dB reference. A tighter, still-unmeasured planning case of **6.0 dB** (0.2 dB per layer × 16, plus about 0.8 dB redirect, plus about 2.0 dB demultiplex) gives a relative energy of about **1.74**. Military rows keep a 0.5 dB monitor adder (BF about 1.95; CB about 3.72). The family numbers below use the BF budget. If the 8.8 dB budget holds, external laser power scales by about **1.90×**, and the top private row is not recommended at the stated rate (Section 21.5).
2. **More wavelengths per comb (32 λ).** The CW-WDM MSA already specifies 8-, 16-, and 32-wavelength source grids (Section 13). Using 32 λ at 200 Gb/s cuts shaft count roughly in half versus the Section 20 16-λ plan (about 46 active shafts at P-16384, about 52 with military 20% spares). This attacks packing and base photonic area. It does **not** by itself cut laser energy, which still scales with throughput. 32-λ packing is closer to Samsung US9449653B2 and to the MSA grid than 16 λ, and must stay a combination claim only.
3. **Optional higher shaft rate (224 Gb/s).** The already-cited *Journal of Lightwave Technology* 2025 engine demonstrated 224 Gbps/λ in a co-packaged module, not in a memory stack (Section 13). Using that as a packing option trims P-16384 from about 46 shafts to about 41. It does not cut pJ/bit or farm watts. It is not treated as a demonstrated in-stack rate.
4. **Shared, rack-cooled laser farm per package.** One external farm can feed several towers in a package (an eight-tower package is the comparison unit used with the published zHBM discussion in Section 20.1). Sharing helps packaging and service, and it keeps laser heat out of the GPU and out of the stack. It does **not** cut peak watts if every tower is busy at once. An eight-tower farm at the top private row is about 2.56 kW planning under the BF budget, and about 4.88 kW under the CB budget — a rack-level optics cost, not a GPU TDP number, and still a real system cost.
5. **Fire-on-change duty, unchanged.** The planning model still uses a 1/8 duty (D = 8) from the top latch. Quieter traffic would lower farm power; that is an upside, not the assumption that makes 16,384 bits feasible.
6. **Beachfront, attacked by placement (Section 22).** Mounting the stack on the GPU, or beside it with an optical hop in place of a classic PHY, means 16,384 bits can stay a **logical / intra-stack width** without 16,384 parallel electrical pins. That was the second binding limit in Section 20. The laser-energy limit remains.

Higher-efficiency comb sources are a real industry direction, but this write-up does not invent a better than "< 5 pJ/bit" module figure (the already-cited Marvell 1.6T light engine, Section 13). The 5 pJ/bit × relative-energy model is kept. The BF path budget is the efficiency attack that is actually used in the numbers. A short-reach on-GPU hop does not remove the intra-stack path loss, so relative energy is not dropped to 1.0 for the on-GPU case.

### 21.2 Why 16,384 bits is now the top, and why the per-bit rate is not also 20 Gb/s

**16,384 bits is the highest defensible logical width in this write-up.** It is 8× the published HBM4E organization of 2,048 bits. Intermediate widths of 10,240, 12,288, and 14,336 were considered. 16,384 is reached, rather than stopping at 12,288 or 14,336, because the beachfront limit is addressed by Section 22, shaft packing at 32 λ stays modest (about 41–52 waveguides at the top), and the BF laser at a slightly moderated private rate stays inside the planning cap that already limited Section 20 (about 339–343 W per tower).

The optical-energy budget scales with **throughput** (width × rate), not with width alone. Keeping the Section 20 private rate of 20 Gb/s at 16,384 bits would be 40.960 TB/s and about 356 W BF / 678 W CB — just over the previously accepted wall even under the tightened budget, and not best-feasible under the conservative budget. The recommended private rate is therefore **18 Gb/s** (commercial **16 Gb/s**, matching the published HBM4E pin rate; military **17 Gb/s**, slightly behind private, with 20% spare lanes and hardening). At 16,384 bits that is 36.864 TB/s private, about **320 W BF** per tower (about 610 W CB). That is the "as high as you can" point: the width is 16,384; the rate is set so BF laser power stays at or under the old cap.

If the conservative 8.8 dB budget holds, 16,384 bits remains a logical-width option only at a reduced private rate of about 10 Gb/s (20.480 TB/s, about 339 W CB, the same optics as the old P-8192), or the top width steps down (for example 10,240 bits at 16 Gb/s private, also about 339 W CB). Those step-downs are disclosed here so the 16,384-bit headline is not a silent over-claim.

### 21.3 Rates, and the nine headline versions (FIG. 10)

- **Commercial:** 16 Gb/s per bit.
- **Private (advanced):** 18 Gb/s per bit.
- **Military (hardened):** 17 Gb/s per bit, plus 20% spare lanes and the hardening set already recorded (radiation-hard latches, tamper-evident paths, extended temperature planning, redundant rerouting).

The three headline widths, equally stepped by 4,096 bits, are:

- **Entry:** 8,192 bits.
- **Mid:** 12,288 bits.
- **Top:** 16,384 bits.

Bandwidth is \(W \times R / 8{,}000\) in TB/s, with \(W\) in bits and \(R\) in Gb/s. External laser power under the BF budget is \(10 \times (\text{TB/s} / 2) \times 1.74\) watts for commercial and private rows, and \(\times 1.95\) for military rows (the same 10 W at 2.000 TB/s and relative-energy-1.0 anchor as Sections 19 and 20, now with the tightened relative energy). In-stack power is estimated as \(0.05 \times P_{\text{laser,BF}} + 1.4\) watts. Relative cost is indexed to this family's C-8192 = 1.00, not to Section 20's C-4096. All figures are engineering estimates, not measurements.

| ID | Tier | Bits | TB/s | Est. in-stack W | Est. ext. laser W (BF) | Rel. cost |
|---|---|---:|---:|---:|---:|---:|
| C-8192 | Commercial (entry) | 8,192 | 16.384 | 8.5 | 142.4 | 1.00 |
| C-12288 | Commercial (mid) | 12,288 | 24.576 | 12.1 | 213.5 | 1.25 |
| C-16384 | Commercial (top) | 16,384 | 32.768 | 15.6 | 284.7 | 1.50 |
| P-8192 | Private (entry) | 8,192 | 18.432 | 9.4 | 160.2 | 1.23 |
| P-12288 | Private (mid) | 12,288 | 27.648 | 13.4 | 240.2 | 1.54 |
| P-16384 | Private (top) | 16,384 | 36.864 | 17.4 | 320.3 | 1.85 |
| M-8192 | Military (entry) | 8,192 | 17.408 | 9.9 | 169.7 | 1.31 |
| M-12288 | Military (mid) | 12,288 | 26.112 | 14.1 | 254.6 | 1.63 |
| M-16384 | Military (top) | 16,384 | 34.816 | 18.4 | 339.4 | 1.94 |

Under the conservative 8.8 dB budget, the same rows' external laser figures are about 1.90× higher: C-8192 271.3 W, C-12288 406.9 W, C-16384 542.5 W; P-8192 305.2 W, P-12288 457.8 W, P-16384 610.3 W; M-8192 323.4 W, M-12288 485.1 W, M-16384 646.8 W. The table's in-stack watts use the BF optical load; they stay in the teens at the top either way, because almost all of the laser energy sits off the stack.

The lowest commercial row (C-8192, 16.384 TB/s) is four times Samsung's published HBM4E of 4 TB/s. The top private row (P-16384, 36.864 TB/s) is well above the illustrative 8 TB/s "2× HBM4E" reading already disclosed in Section 20.1. HBM5 is still not a finished standard. This is not a claim that an unbuilt concept beats a future JEDEC part, a custom-HBM serial stack, or zHBM in a shipped product.

FIG. 10(a) charts the nine bandwidths against the three widths, with the same 4 TB/s and illustrative 8 TB/s reference lines as FIG. 9. FIG. 10(b) is the compact nine-row table.

Default layer count remains 16 for all three lines, as in Section 19, so the tower stays easier to cool and to build. Taller stacks remain an optional capacity add-on.

### 21.4 What now limits the top

Shaft packing at 32 λ × 200 Gb/s is **not** the limit (about 46 active shafts at P-16384; about 52 with military spares; about 41 if a 224 Gb/s packing option is used). The 16,384-pin electrical beachfront is also no longer the binding limit, provided the stack uses one of the Section 22 placements: a standalone stack with a narrower optical or serial package interface, an on-GPU stack, or a beside-GPU stack with an optical hop.

What still limits the top is:

1. **External laser energy if the conservative path loss holds.** P-16384 is about 320 W BF, which sits just under the old cap, but about 610 W CB, which is not a best-feasible per-tower farm. M-16384 is about 339 W BF / 647 W CB. The tightened 6.0 dB budget itself is an unmeasured planning case.
2. **Eight-tower package / rack-farm totals**, even under the BF budget: about 2.56 kW peak at eight × P-16384, or about 4.88 kW under the CB budget. That heat is off the GPU, but it is still a facility cost.
3. **Base photonic area and shaft-lane SerDes**, even as a logical width: on the order of 40–50 WDM shaft lanes is already a large photonic base or interlayer die.

### 21.5 Draft claim angles 29–31 (continue from angle 28)

These are draft angles, not finished claims. They extend the logical width range and, in Section 22, the placement. Do not hang them on "a 16,384-bit memory interface," "32-wavelength WDM," "DRAM stacked on a GPU," or "co-packaged optical I/O" in general.

29. The device of angle 23, 24, 25, 26, 27, or 28, in which the base / interface presents a **logical** data width in the range of about 8,192 to about 16,384 bits per stack, including the headline example widths of 8,192, 12,288, and 16,384 bits, and including 10,240 and 14,336 bits as additional examples in the appendix range. The per-bit rates (16, 18, and 17 Gb/s in the commercial, private, and military examples of this section) and the power figures in Section 21.3 are planning examples, not measured device rates. A lawyer must distinguish a mere "wider than 2,048-bit or 4,096-bit HBM interface" from this optical-stack combination.

Angles 30–32 (standalone, on-GPU, and beside-GPU placements, co-equal) are in Section 22.7. Angles 20, 26, and 27 remain available for the alternative narrower families. A first filing can emphasize 19 and 23 with 29 for this preferred width range, and should keep the placement dependents narrow.

### 21.6 Appendix: five-width, fifteen-version breakdown (not the headline offer)

Under the 9:31 PM direction, this fifteen-version breakdown is kept only as an alternative / appendix. It uses the same architecture, the same rates (commercial 16 Gb/s, private 18 Gb/s, military 17 Gb/s), and the same BF planning model, with two intermediate widths (10,240 and 14,336 bits) filled in between the headline three. A buyer who later wants a finer catalog can step these back in; they are not the recommended SKU list.

| ID | Tier | Bits | TB/s | Est. in-stack W | Est. ext. laser W (BF) | Rel. cost |
|---|---|---:|---:|---:|---:|---:|
| C-8192 | Commercial | 8,192 | 16.384 | 8.5 | 142.4 | 1.00 |
| C-10240 | Commercial | 10,240 | 20.480 | 10.3 | 178.0 | 1.12 |
| C-12288 | Commercial | 12,288 | 24.576 | 12.1 | 213.5 | 1.25 |
| C-14336 | Commercial | 14,336 | 28.672 | 13.9 | 249.1 | 1.38 |
| C-16384 | Commercial | 16,384 | 32.768 | 15.6 | 284.7 | 1.50 |
| P-8192 | Private | 8,192 | 18.432 | 9.4 | 160.2 | 1.23 |
| P-10240 | Private | 10,240 | 23.040 | 11.4 | 200.2 | 1.38 |
| P-12288 | Private | 12,288 | 27.648 | 13.4 | 240.2 | 1.54 |
| P-14336 | Private | 14,336 | 32.256 | 15.4 | 280.3 | 1.69 |
| P-16384 | Private | 16,384 | 36.864 | 17.4 | 320.3 | 1.85 |
| M-8192 | Military | 8,192 | 17.408 | 9.9 | 169.7 | 1.31 |
| M-10240 | Military | 10,240 | 21.760 | 12.0 | 212.1 | 1.47 |
| M-12288 | Military | 12,288 | 26.112 | 14.1 | 254.6 | 1.63 |
| M-14336 | Military | 14,336 | 30.464 | 16.3 | 297.0 | 1.79 |
| M-16384 | Military | 16,384 | 34.816 | 18.4 | 339.4 | 1.94 |

Conservative-budget external laser figures for the two intermediate widths, for completeness: C-10240 339.1 W, C-14336 474.7 W; P-10240 381.5 W, P-14336 534.0 W; M-10240 404.2 W, M-14336 565.9 W.

### 21.7 Honest limits and status of this highest-width family

- There is still **no prototype**. Every bandwidth, watt, and cost index is an engineering estimate. 16, 17, and 18 Gb/s are planning rates, not in-stack results. 200 Gb/s and 224 Gb/s shaft rates remain CPO / module rates cited in Section 13. The 6.0 dB BF path budget is a tightened planning case, not a measurement.
- **16,384 bits is a logical width.** It is not a claim that a classic HBM interposer can carry 16,384 parallel electrical pins. Section 22's three co-equal placements are the implementation path that makes the width realistic.
- **32-λ packing is used across this family**, including commercial, and is closer prior art than 16 λ. It must stay a combination claim (Samsung US9449653B2; CW-WDM MSA).
- The Section 20 family (4,096–8,192 bits, fifteen versions at 16 / 20 / 18 Gb/s) and the 2,000–3,000-bit families remain available if a buyer or a lawyer wants a smaller first product, or if the tightened path budget does not hold.
- If the 16,384-bit top, the 18 Gb/s private rate, the BF path budget, or the source-farm power is no good, drop the private rate toward 10 Gb/s, step the top width down to 12,288 or 10,240, or come back to Section 20, and keep these notes.

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion, and not a finding that the combination, the width range, the nine-version lineup, or any tier is patentable or free to operate. FIG. 10 and the counts in this section are examples.

## 22. Three co-equal preferred placements

This section records the second half of the direction and the later choice, at ****, to keep all three placements as main picks: "?" At **** noted "Please" to updating this write-up accordingly.

The three package placements below are **co-equal preferred embodiments**. None is ranked as the single best-mode placement over the others. The intra-stack combination — the short/long prism paths, top latch as deskew and fire-on-change, hybrid shaft-to-edge route, and per-layer color claimed only in combination, on the Section 19 source arrangement — remains the disclosed best mode of the *stack itself* (Sections 10, 19, and 21). Each placement is disclosed in enough detail that a person skilled in the art can practice that package form of the same stack, so the best-mode requirement can be satisfied for each. The placement geometries are **implementation options / engineering notes, not the conception.** They must not be claimed as 3D DRAM-on-logic, zHBM, co-packaged optics, or optical GPU I/O standing alone.

### 22.1 Why placement matters now

At 16,384 bits, a classic parallel electrical beachfront is not a realistic build. Section 20 already noted that industry custom-HBM work is moving toward *narrower* serial die-to-die links for that reason (Section 20.1). A standalone stack still needs a narrower optical or serial package interface. Putting the stack on the GPU, or beside it with an optical hop in place of the PHY, is the other way to make the logical width in Section 21 a package-level story rather than a 16,384-pin story.

A second, independent point: the improved architecture already moves almost all of the laser heat **off the stack**. That is an advantage for any on-GPU placement, because the published zHBM problem is first of all thermal (DRAM sitting on a hot GPU, under a tight package budget; Section 20.1, Chip Log / Hot Chips 2026 field report). Off-stack lasers do not remove GPU heat from the DRAM, but they do avoid adding a multi-hundred-watt source load to that same 3D stack. In-stack power in Section 21 stays in the teens of watts at the top row. That is the opening; it is not a claim that the thermal problem is solved.

### 22.2 Placement (1): standalone optical stack

This is "the one we have" — the improved stack of Sections 19 and 21, with its own base / interface die, an off-stack comb laser feeding that base by fiber only, silicon nitride paths in the tower, thin-film lithium niobate only at a few shaft switches, and the intra-stack combination unchanged. It is not required to be mounted on, or die-adjacent to, a processor. The detailed disclosure, which is the best-mode disclosure of this placement, remains Sections 19 and 21 and FIG. 8; it is not repeated here. At 16,384 bits the stack should still present a narrower optical or serial package interface rather than 16,384 parallel electrical pins (an implementation option already noted in angle 28).

**Pros.** Closest to how memory stacks are sold today: a complete part a customer can take into an existing or custom package. Easier to build, qualify, and replace than a 3D-on-GPU stack. Laser heat stays off the tower.

**Cons.** The last hop to a GPU or other processor is longer than in placements (2) or (3). The package interface still has to be solved (optical or serial, not a 16,384-pin beachfront). Some of the "closer to the GPU" benefit of the 9:28 PM request is left to the customer.

**Target buyer.** Memory makers, who already sell standalone stacks that a GPU or accelerator vendor then packages.

### 22.3 Placement (2): optical stack mounted on the GPU (3D)

A GPU or other processor logic die sits at the bottom of the 3D assembly. An **interlayer optical die** sits on that logic die and forms the base of the memory stack: it receives unmodulated multi-color light from the off-package comb through a source-delivery fiber, performs the few thin-film lithium niobate path-select switches, and launches the intra-stack shaft. The memory dies of the tower are stacked on that interlayer die. Light travels up the shaft and out to the edges exactly as in Section 19. The top latching storage still holds until changed and still serves as the deskew buffer. Power and ground remain metal, now also crossing the GPU-to-interlayer bond.

This is the closest placement to the GPU. It is in the same structural family as Samsung's published zHBM direction (3D DRAM on the GPU), with two important differences that are implementation choices, not a claim to own 3D stacking: the intra-stack data path is the optical combination, and the laser source remains physically off the 3D assembly. The description in this subsection, together with FIG. 11(a), is the detailed best-mode disclosure of this placement.

**Pros.** Shortest path from memory to compute; no classic HBM PHY beachfront; the full 16,384-bit logical width can be consumed on the interlayer die without 16,384 electrical microbumps off-package; laser heat stays off the GPU and off the stack; in-stack watts stay low.

**Cons.** GPU heat still conducts into the DRAM stack — the core zHBM thermal problem is reduced, not removed. This is the hardest and most expensive of the three builds: hybrid bonding, an optical interlayer in a 3D logic-memory stack, unified electrical/optical/thermal sign-off, and a fiber attach onto a 3D assembly. Serviceability of a failed stack is worse than a 2.5D part. Prior art on 3D DRAM-on-logic and on zHBM is already public (Section 20.1); the claim, if any, is only the combination plus this placement as a dependent.

**Target buyer.** GPU designers, such as NVIDIA or AMD, who would integrate a 3D memory stack onto their own logic die. Naming those companies is a planning example, not a claim that either has been contacted or has agreed to anything.

### 22.4 Placement (3): stack beside the GPU on an interposer, optical hop in place of the PHY

The GPU and the optical memory stack sit side by side on a common interposer or similar 2.5D carrier, in the same general package position as today's HBM stacks around a GPU. The wide electrical PHY beachfront is replaced by a short optical (or, as a poorer alternative, serial electrical) hop between the stack's base die and a photonic or serial port on the GPU. The external comb still sits off-package and still feeds the stack base by fiber. Intra-stack optics are unchanged. The description in this subsection, together with FIG. 11(b), is the detailed best-mode disclosure of this placement.

**Pros.** Uses packaging that already exists in high-volume HBM-style 2.5D builds, so it is easier, cheaper, and faster to build than placement (2). The stack and the GPU can have more independent thermal paths than a true 3D stack. The optical hop still avoids 16,384 parallel electrical pins, so the Section 21 logical width remains usable. Closer than a classic HBM PHY, and much closer than a board-level memory link.

**Cons.** The hop is longer than in placement (2), with some added energy and latency. Interposer area and routing are still finite. Co-packaged optical I/O and serial D2D are a crowded field (Sections 19.3 and 20.1); this option must stay a narrow dependent on the combination, not a claim to optical GPU I/O or custom-HBM D2D in general.

**Target buyer.** Hyperscaler custom chips and packaging — for example a TSMC-style 2.5D or CoWoS-class flow, or a custom accelerator package that already places memory beside compute. Naming a foundry is a planning example, not a claim of a relationship or a process qualification.

### 22.5 A looser variant, not a fourth co-equal pick: GPU-adjacent co-packaged module

The stack sits in the same package or module as the GPU, but not necessarily die-adjacent on the same interposer in the HBM position. A slightly longer optical link, still shorter than a board-level cable plant, connects the two. The external comb can be shared at module or tray level.

**Pros.** Still more thermal isolation and, potentially, better serviceability than (2) or even (3).

**Cons.** This is the least "on the gpu or closer." It starts to look like a co-packaged memory module, which is already a well-explored CPO / photonic-memory-fabric space (including US20250258606A1 and US20250355171A1, Section 19.3). It is recorded as a looser variant of placement (3), not as a fourth co-equal preferred embodiment.

### 22.6 Selling different versions, and how best mode is satisfied

project asked whether it would . A short engineering answer, not a market study: **yes, it can be smart** to offer the same optical stack in these three package forms, because they point at different buyers (memory makers; GPU designers; hyperscaler custom packaging) rather than competing as three answers to the same request for quote. The nine-version width and tier family in Section 21 remains the performance catalog. The three placements are package variants of that catalog, not a requirement to build, qualify, and stock twenty-seven products on day one. A first product can ship as a standalone stack; the on-GPU and beside-GPU forms can follow with a partner. Claims should cover all three so that selling or licensing one does not leave the other two unprotected.

For 35 U.S.C. 112 best mode: the contemplated preferred stack is disclosed in Sections 10, 19, and 21. All three placements are main options, so each is disclosed as a co-equal preferred package embodiment, with the standalone details in Sections 19 and 21 and FIG. 8, the on-GPU details in Section 22.3 and FIG. 11(a), and the beside-GPU details in Section 22.4 and FIG. 11(b). This write-up does not pick a single placement as better than the other two.

### 22.7 Draft claim angles 30–32 (placement dependents)

These are draft angles, not finished claims. All three are implementation options, not the conception, and are co-equal dependents of angle 29. Do not draft them so that they cover a standalone memory stack, 3D DRAM-on-logic, zHBM, an optical interlayer in general, co-packaged optics, ELSFP-style source delivery, or serial D2D / custom-HBM interfaces standing alone.

30. *(Implementation option, not the conception; co-equal preferred placement (1).)* The device of angle 29, in which the memory stack is a standalone optical stack with its own base / interface die, arranged with the off-stack source and intra-stack path of angle 23, 24, 25, or 26, and is not required to be mounted on or die-adjacent to a processor. A narrower optical or serial package interface, rather than presenting the full logical width as parallel electrical pins, may be used (see also angle 28).

31. *(Implementation option, not the conception; co-equal preferred placement (2).)* The device of angle 29, in which the memory stack is mounted on a processor logic die, an interlayer optical die between the logic die and the stack receives unmodulated light from a physically separate source and launches the intra-stack optical path, and the source itself remains off the 3D assembly.

32. *(Implementation option, not the conception; co-equal preferred placement (3).)* The device of angle 29, in which the memory stack sits beside a processor die on a common interposer or other package substrate, and the logical width is carried between the stack's base and the processor by an optical hop rather than by presenting the full bit width as parallel electrical pins. A still-looser GPU-adjacent co-packaged module (Section 22.5) may be described, but should not be claimed broadly.

A first filing can add 30, 31, and 32 as co-equal dependents of 29. Angle 28 (a generic optical or serial hop, without specifying standalone versus on-GPU versus beside-GPU) remains available for the narrower Section 20 family.

### 22.8 Honest limits and status of the placement options

- There is no prototype of (1), (2), or (3), or of the looser module variant. Bonding an optical interlayer onto a GPU, attaching a source fiber to a 3D stack, and closing a 16,384-bit-class logical interface on that interlayer or across an interposer hop are all unbuilt.
- **zHBM, 3D DRAM-on-logic, and co-packaged optics are already public.** The room, if any, remains the combination plus a narrow placement dependent. Not a freedom-to-operate opinion. Novelty unproven.
- Off-stack lasers help the on-GPU thermal story; they do not cancel GPU heat into the DRAM, and they do not shrink the rack-level farm (Section 21.4).
- Military hardening (tamper-evident paths, radiation-hard latches) is harder to argue, and more sensitive, in a 3D-on-GPU build than in a replaceable standalone or 2.5D stack. A first filing can describe placement (2) generally and keep military detail out of the on-GPU claims if secrecy-order risk is a concern (Section 18.4).

Private written-concept material only, on the box. Not filed, not for publication, not a legal opinion. FIG. 8, FIG. 11, and the options in this section are examples.

---

## 23. Thermally corrected family (headline numbers; supersedes Section 21's table)

This section records the directions on **12 November 2026, America/Los_Angeles**:

- **:** "Can we get 8 and bring the heat down somehow?" and "At 2% we could finish this."
- **:** "."

In the numbering, **1** = move receivers and deserializers out of the memory layers (into the base die or the GPU-side interlayer die), **2** = slower lanes (**rejected by project**; per-bit rates stay at Commercial 16, Private 18 and Military 17 Gb/s), and **3** = beside-GPU placement with liquid or two-sided cooling.

**All of the inventive elements are unchanged:** the 0/1 short/long split with the common bit on the short path, the top latch (fire on change and deskew), per-layer color claimed only in combination, the hybrid shaft-to-edge route with a mid-stack transition, the high-aggregate-rate shaft fanning out to edge channels, the fiber-fed external comb (base only), and the SiN tower. **Everything in Sections 23.2–23.8 is an implementation option or engineering note, not the conception.** Every number is an **engineering estimate** from the feasibility model in `verification/` (scripts `simulate.py`, `redesign.py`). Nothing has been measured.

### 23.1 Why Section 21's heat numbers were replaced

The private verification report (`verification/REPORT.pdf`, 12 Nov 2026) found that Section 21's arithmetic is correct but its power model is not physical. A 5 pJ/bit whole-module figure was booked 95% at the external laser, scaled entirely by path loss, and cut to 1/8 for fire-on-change, even though a CW comb can't be switched bit by bit. Counted bottom-up, Section 21 in-stack heat was about **97–218 W** (6.0 dB), not 8.5–18.4 W, because 200 Gb/s receivers, CDRs and deserializers sat in the stack. DRAM array power, which Section 21 excluded, is also large at these bandwidths.

### 23.2 What changed (implementation options, speed-neutral)

1. **Lever 1, taken in full: no SerDes, TIA or CDR anywhere in the memory layers.** Each logical bit gets its own optical channel at its native per-bit rate (16 / 18 / 17 Gb/s). The *shaft* still carries a high aggregate rate: 32 colors × one logical bit each = about 512–576 Gb/s per shaft waveguide, in a 2-D array of vertical shaft paths (≈256 for 8,192 bits, e.g. 16 × 16 at 50 µm pitch, about 0.8 × 0.8 mm). At the transition (710) a **passive** wavelength demultiplexer fans each shaft path out to 32 edge channels. This is the "faster in the shaft, side by side at the edges" fan-out, done optically instead of electronically. There are no deserializers to move, because none are needed.
2. **The top latch is the receiver.** the 0/1 split sends *all* of a bit's light down either the short 0-path or the long 1-path. A photodiode at the end of each path can set or reset the top latch directly (photodiode-driven latch, no TIA). This removes the 3 dB intensity-modulation penalty of the earlier PAM4 model and puts only photodiodes, latches and a readout clock in the top layers.
3. **The electro-optic path-select bank sits on the base die** (or, in placement 2, on the GPU-side interlayer die): one switch per optical channel, driven directly by CMOS at the per-bit rate.
4. **One comb for all colors.** A single comb's lines share one spacing, so 32 colors at 100 GHz carry 16–18 Gb/s NRZ with ≈0.16 dB median and 0.48 dB worst-case (95th percentile) crosstalk penalty (Monte Carlo). The earlier 200 Gb/s PAM4 lanes needed ≥ 200 GHz spacing.
5. **Lever 3, as a secondary argument only:** beside-GPU placement with liquid or two-sided cooling raises the stack envelope from ~75 W (HBM4-class) toward the ~160 W that KAIST/TERA project for HBM7 with advanced cooling (a roadmap projection, not a product).
6. **Lever 2 (slower lanes) was not used**, per project.

### 23.3 Model assumptions (engineering estimates)

- **DRAM layers.** The energy left in the DRAM dies once optics replace TSV/base data movement and electrical I/O is taken as row activation plus on-die data movement.
  - Today's class: 1.21 + 1.51 = **2.72 pJ/bit** (HBM2 breakdown, O'Connor & Chatterjee, MICRO 2017).
  - Research class: ≈0.30 + 0.98 = **1.28 pJ/bit** (Fine-Grained DRAM figures from the same paper; the 0.30 is derived by scaling activation energy at the same access size).
  - **Roadmap class, used for the verdicts:** KAIST/TERA's 2035 HBM7 projection of 0.83 pJ/bit whole-stack × the HBM2 core share 2.72/3.97 = **0.57 pJ/bit**.
- **Base-die drivers:** 0.10 pJ per toggle, with random-data toggle probability 0.5 (more conservative than the file's earlier 1/8).
- **Top latch:** ≈0.005 pJ/bit, plus a readout clock tree of ≈0.4 W per 1,024 latches.
- **Received power:** −10 ± 1 dBm average per photodiode-driven latch (includes ~10 dB margin over the charge needed to flip a ~2 fF node). This is an **assumption, not a measured or sourced receiver figure**, and it is the biggest new technical risk.
- **Link losses:** the same as the verification report (laser→fiber 1.5, fiber→base 1.5, split 0.5, mux 1.0, EO switch 1.5, detector 0.5, aging 1.0 dB, with process variation), plus the 6.0 dB or 8.8 dB stack path. Laser wall-plug efficiency is 15% (range 12–21%). Lasers are trimmed per lane, and military spares are unlit.
- **Light:** all light entering the base is counted as stack heat (upper bound).
- **Thermal verdict:** feasible ≤ 75 W in-stack; marginal 75–160 W (needs lever 3 cooling); not feasible > 160 W. The overall verdict is the worse of link and thermal. Timing and WDM pass for all versions (23.6).

### 23.4 The nine headline versions (Section 23 family)

Widths were chosen at unchanged per-bit rates as the largest 1,024-bit steps that keep every tier at or under 160 W at 6.0 dB: **8,192 / 10,240 / 12,288 bits**.

| ID | Bits | Per-bit rate (Gb/s) | TB/s | In-stack W (memory layers + base die) | of which DRAM layers | Ext. laser W | Total package W (in-stack + laser) | Verdict, 6.0 dB | Verdict, 8.8 dB |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| C-8192 | 8,192 | 16 | 16.384 | **95.0** | 74.5 | 149.9 | 244.9 | **marginal** | marginal (104.3 W) |
| C-10240 | 10,240 | 16 | 20.480 | **118.6** | 93.2 | 186.0 | 304.6 | **marginal** | marginal (130.2 W) |
| C-12288 | 12,288 | 16 | 24.576 | **142.4** | 111.8 | 224.0 | 366.4 | **marginal** | marginal (155.9 W) |
| P-8192 | 8,192 | 18 | 18.432 | **105.2** | 83.9 | 149.2 | 254.4 | **marginal** | marginal (114.6 W) |
| P-10240 | 10,240 | 18 | 23.040 | **131.4** | 104.8 | 185.6 | 317.0 | **marginal** | marginal (143.2 W) |
| P-12288 | 12,288 | 18 | 27.648 | **158.0** | 125.8 | 227.6 | 385.6 | **marginal** | not feasible (171.6 W) |
| M-8192 | 8,192 | 17 | 17.408 | **100.2** | 79.2 | 152.2 | 252.4 | **marginal** | marginal (109.4 W) |
| M-10240 | 10,240 | 17 | 21.760 | **125.1** | 99.0 | 186.9 | 312.0 | **marginal** | marginal (136.7 W) |
| M-12288 | 12,288 | 17 | 26.112 | **150.2** | 118.8 | 226.2 | 376.4 | **marginal** | not feasible (163.9 W) |

Detail (6.0 dB budget):

| ID (6.0 dB) | Lit optical channels | Shaft waveguides @32 λ | Worst-lane launch dBm | Link | Link +FEC | Light absorbed in stack W | Top latch + clock W | Base-die drivers W | In-stack at research DRAM (1.28 pJ/b) W | In-stack at today's HBM2-class DRAM (2.72 pJ/b) W |
|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|
| C-8192 | 8,192 | 256 | 9.37 | feasible | feasible | 10.1 | 3.9 | 6.6 | 188.2 | 377.0 |
| C-10240 | 10,240 | 320 | 9.46 | feasible | feasible | 12.5 | 4.8 | 8.2 | 235.2 | 471.1 |
| C-12288 | 12,288 | 384 | 9.55 | feasible | feasible | 15.0 | 5.8 | 9.8 | 282.3 | 565.4 |
| P-8192 | 8,192 | 256 | 9.34 | feasible | feasible | 10.0 | 3.9 | 7.4 | 210.1 | 422.4 |
| P-10240 | 10,240 | 320 | 9.52 | feasible | feasible | 12.4 | 4.9 | 9.2 | 262.5 | 527.9 |
| P-12288 | 12,288 | 384 | 9.58 | feasible | feasible | 15.2 | 5.9 | 11.1 | 315.3 | 633.8 |
| M-8192 | 9,831 | 308 | 5.96 | feasible | feasible | 10.2 | 3.9 | 7.0 | 199.3 | 399.8 |
| M-10240 | 12,288 | 384 | 5.9 | feasible | feasible | 12.5 | 4.9 | 8.7 | 248.9 | 499.6 |
| M-12288 | 14,746 | 461 | 5.92 | feasible | feasible | 15.1 | 5.8 | 10.4 | 298.8 | 599.6 |

**FEC isn't needed in this model.** The photodiode-driven latch is sized for memory-grade error rates, so the "+FEC" column matches the link column.

### 23.5 Can 8,192 bits reach ≤ 75 W? (honest answer)

**Not with any sourced DRAM energy at 16 Gb/s.** Lever 1 removes the I/O electronics from the memory layers: C-8192 drops from ~97 W of optics and I/O to **≈21 W of optics, latch, clock and base drivers**. The DRAM arrays still have to deliver 131 Tb/s, though.

At the roadmap DRAM energy, C-8192 is **≈95 W in-stack**, so it is **marginal: feasible with lever 3 cooling (beside-GPU, liquid or two-sided)**. At research-class DRAM it is ≈188 W, and at today's HBM2-class ≈377 W, both not feasible.

To hit ≤ 75 W at 16 Gb/s, the DRAM layers would need **≤ ≈0.42 pJ/bit**, better than the 2035 projection.

**Sensitivity only (not the verdict):** if a buyer's thermal design point were 75% of peak sustained bandwidth, C-8192 would be ≈75 W. That utilization figure is an assumption a buyer would have to confirm.

The levers in the invention that *do* cut heat are real (no wires, no SerDes and no 3 dB modulation loss in the stack). The DRAM array energy itself is outside this invention.

### 23.6 Timing and WDM on the new family

- **Timing:** the top latch now clocks at the per-bit rate (period 62.5 / 58.8 / 55.6 ps at 16 / 17 / 18 Gb/s). The 16-layer skew model (verification report §3.2) gives a 99.9th-percentile skew of 34 ps with no folds and no lateral length matching (61% of an 18 Gb/s period), and 10 ps when length-matched (18%). **The top-latch deskew holds within one period for all nine versions.** No 200 Gb/s symbol clock exists in this family, so the earlier "deserialize first" caveat no longer applies.
- **WDM:** 32 colors at 100 GHz from one comb, NRZ at 16–18 Gb/s, give ≈0.16 dB median and 0.48 dB 95th-percentile penalty. **Pass.**
- **Link:** the worst lane needs ≈9.4–9.6 dBm (C/P) and ≈5.9–6.0 dBm (M, with spares) at 6.0 dB, and ≈12.4–12.7 / 8.8 dBm at 8.8 dB, all under the 100 mW (20 dBm) per-line class. **Pass at both budgets.**

### 23.7 Future / roadmap embodiments (not headline)

project asked about **14,000** and **15,000** bits. At unchanged per-bit rates they exceed 160 W in-stack even with lever 1 at roadmap DRAM energy. They are kept as **future / roadmap embodiments**, together with 16,384 bits from Section 21:

| ID | TB/s | In-stack W (roadmap DRAM, 6.0 dB) | Total package W | Status |
|---|---:|---:|---:|---|
| C-14000 | 28.000 | 162.2 | 416.1 | future / roadmap embodiment (over 160 W) |
| C-15000 | 30.000 | 173.9 | 447.9 | future / roadmap embodiment (over 160 W) |
| C-16384 | 32.768 | 190.3 | 496.0 | future / roadmap embodiment (over 160 W) |
| P-14000 | 31.500 | 179.6 | 432.6 | future / roadmap embodiment (over 160 W) |
| P-15000 | 33.750 | 192.7 | 468.3 | future / roadmap embodiment (over 160 W) |
| P-16384 | 36.864 | 210.1 | 504.9 | future / roadmap embodiment (over 160 W) |
| M-14000 | 29.750 | 170.8 | 422.9 | future / roadmap embodiment (over 160 W) |
| M-15000 | 31.875 | 183.5 | 461.6 | future / roadmap embodiment (over 160 W) |
| M-16384 | 34.816 | 200.3 | 502.6 | future / roadmap embodiment (over 160 W) |

**Note on the military filing plan (decision):** the trimmed military set used 12,288 and 16,384 bits. Under Section 23, M-12288 is marginal (≈150 W at 6.0 dB), and M-16384 becomes a roadmap embodiment (≈200 W). the decision is unchanged here. The lawyer should know the 16,384-bit military rows are now roadmap figures.

### 23.8 Claim-wording correction ("a few TFLN switches")

Angle 23 recites thin-film lithium niobate "confined to a few fast switching points in the shaft". Both the Section 21 family (≈650–1,500 modulators) and the Section 23 family (one EO path-select per optical channel, 8,192–14,746 per stack) need many switches. **Proposed replacement wording, for the lawyer (implementation option, not the conception):**

> "...in which electro-optic switching elements, such as thin-film lithium niobate, are confined to a path-select stage located at or adjacent to the base of the stack, or on an interlayer die between the stack and a processor, the path-select stage comprising at least one switching element per optical data channel, and in which the per-layer prism bodies of the tower are passive (for example silicon nitride) rather than electro-optic."

**Optional dependent:** "...wherein the number of electro-optic switching elements in the path-select stage is at least the number of logical data bits presented by the stack." The phrase "a few" should be dropped from angles 23–25 and from Sections 19.1 and 22.3.

### 23.9 The eight verification corrections, and their status

| # | Correction (verification report §5) | Status |
|---|---|---|
| 1 | §21.3: in-stack is not "in the teens either way"; 15.0–33.7 W at 8.8 dB by the old model; ~97–235 W bottom-up | **Accepted**: Section 21 numbers superseded by this section |
| 2 | Shaft counts 47 / 53 / 42 (not 46 / 52 / 41) | **Accepted** (recorded here; Section 21 left as history) |
| 3 | §19.5 C-2500 / C-2750 / C-3000 "before" = 20.2 / 22.0 / 23.9 W | **Accepted** (recorded here) |
| 4 | Power model: module energy includes in-stack electronics; only laser scales with loss; CW comb gets no fire-on-change saving | **Accepted**: replaced by the Section 23 bottom-up model |
| 5 | "A few TFLN switches" wording | **Proposed** wording in 23.8; **pending project and the lawyer** |
| 6 | 45° TIR folds leak against silica cladding (critical angle 46.2°); need air or low-index trench or ≥ ~50° | **Accepted** as an engineering note |
| 7 | Short-vs-long loss difference in guided SiN is ~0.02 dB over 1.5 mm; the saving depends on the long arm's extra surfaces | **Accepted** as an engineering note. the split is unchanged and now also does the job of the modulator (23.2 item 2) |
| 8 | DRAM array power must be counted | **Accepted**: counted in 23.4–23.5 |

### 23.10 Remaining risks and limits

1. **DRAM array energy** decides the thermal verdict. Every headline version is "marginal" only at roadmap-class DRAM energy plus lever 3 cooling. (Superseded: §§23.11–23.14 list a feasible Gen-1 family at today's DRAM energy.)
2. **The photodiode-driven top latch** (−10 dBm assumption) has not been sourced or demonstrated here. If a TIA is needed per channel at the top, heat in the top layers rises again.
3. **Channel and switch count:** 8,192–14,746 EO path-select switches on the base die and a matching photodiode/latch array at the top. That raises yield, area and fiber/laser-farm cost (≈150–228 W of external laser per stack at 6.0 dB; ≈289–431 W at 8.8 dB). The 6.0 dB path budget is still unmeasured.
4. **Model limits:** feasibility level only (no FDTD, no thermal-resistance network, no SPICE). It counts one direction at full bandwidth, and readout from the top latch to the processor is outside the model. DRAM figures are a 2017 measured breakdown plus a secondary-source 2035 projection.

FIG. 12 (in-stack heat breakdown of the Section 23 family) and FIG. 13 (width vs in-stack heat, with 14,000 and 15,000 marked) are new. Private written-concept material only. Not filed, not for publication, not a legal opinion.

### 23.11 Addendum: further speed-neutral heat levers (direction)

This addendum records the direction on **12 November 2026, America/Los_Angeles** (verbatim): "Can we improve the 3 designs" and then "Try please 🙏". Per-bit rates are **not** lowered (C 16, P 18, M 17 Gb/s), and widths stay at 8,192 / 10,240 / 12,288 bits. The inventive elements are unchanged. **Every lever below is an implementation option or engineering note, not the conception.** All numbers are **engineering estimates** (`verification/thermal2.py`, `thermal2_results.json`).

**Thermal model (new, replaces the flat 75 W / 160 W envelopes of 23.3):**
- **Ladder:** a 1-D thermal resistance ladder of the base die plus 16 DRAM dies (121 mm²), with a top cold plate and an optional bottom (base/interposer/substrate) path.
- **Limits:** DRAM limit 85 °C with 40 °C coolant, i.e. a 45 K rise. The 85 °C figure is the standard DRAM normal-operating limit, taken from reference knowledge and not reopened in this run. The coolant temperature is an assumption.
- **Calibration:**
  - The baseline (single-sided cooling, MR-MUF micro-bump stack, weak bottom path 3 K/W) is set to a **75 W** ceiling, the published HBM4 per-stack envelope.
  - Hybrid bonding is set to cut whole-stack thermal resistance by **20%** (conservative end of the published 20–35%). This fixes the micro-bump interface at ≈0.040 K/W and the top path at ≈0.50 K/W.
  - The hybrid-bond interface is 1.2 mm²·K/W (published test structure), ≈0.010 K/W.
- **Ceiling rule:** the ceiling is the stack power at which the hottest die reaches 85 °C, for each version's own heat distribution.
- **Verdict rule:** feasible ≤ 85% of ceiling (15% headroom); marginal ≤ ceiling; not feasible above.

**Levers evaluated:**
- **(a) Two-sided cooling** (a cold path through the base and substrate as well as the top). Bottom path assumed 1.0 K/W, with sensitivity 0.6–2.0 K/W (assumption). Ceiling ≈74 → **≈107 W** alone.
- **(b) Better inter-die interfaces: hybrid (Cu–Cu / Cu–oxide) bonding instead of micro-bumps and underfill.** Published: ≈20% (review) to 35% (SK hynix) lower stack thermal resistance vs MR-MUF, and 22.8% vs micro-bump. One ECTC 2023 report gives less than 20% of conventional, which is not used because it is far outside the other figures. Ceiling ≈74 → **≈93 W** alone.
  - **Thinner DRAM dies by themselves barely help:** silicon (k ≈ 148 W/m·K) is not the bottleneck, and 35 → 25 µm changes stack resistance by ≈1%.
  - The real gain is removing the bond and underfill layer. SK hynix notes hybrid bonding even allows a thicker core die.
- **(a)+(b) together:** ceiling **≈125 W** (≈102 W if the bottom path is weak at 2.0 K/W; ≈153 W if strong at 0.6 K/W).
- **(d) Move the electro-optic path-select (switch) die off the stack**, onto the interposer beside it or onto the GPU-side die. Its drivers and the modulator/mux light losses then dissipate outside the stack. It costs ≈1 dB extra coupling, so external laser power rises ≈26%. In-stack heat falls ≈11–12% (C-8192: 95 → 84 W).
  - Also credible but not modeled: dedicated hotspot heat paths (SK hynix reports >30% extra local reduction near the PHY) and thermal dummy bumps / higher-k molded underfill (MR-MUF lowered peak temperature 14 °C vs TC-NCF in a published comparison).
- **(c) Finer-grained DRAM banks and subarrays** (more, smaller grains with a dedicated narrow data path). Published Fine-Grained DRAM (O'Connor et al., MICRO 2017) cuts row activation 909 → 227 pJ and on-die data movement 1.51 → 0.98 pJ/b vs HBM2.
  - Applied to today's HBM2 core, that is 2.72 → ≈1.28 pJ/bit.
  - Applied on top of the 2035 roadmap core, that is 0.57 → **≈0.27 pJ/bit**. This **may double-count**, because the roadmap projection may already assume such changes, so it is shown only as an optimistic case and not used for the main verdict.
  - Speed-neutral: it does not change per-bit rate or TB/s.

**Before vs after** (6.0 dB budget, roadmap-class DRAM energy, 0.57 pJ/b, for the before/after columns). "Before" is the Section 23.4 design judged against the new calibrated single-sided ceiling. The earlier 160 W "advanced cooling" figure was a projection, and the physics ladder now gives ≈125 W for two-sided cooling plus hybrid bonding.

| Version | Before (Sec. 23): in-stack W / DRAM W / package W / ceiling W → verdict | **After (a+b+d)**: in-stack W / DRAM W / package W / ceiling W → **verdict** | After + (c) fine-grained DRAM (optimistic): in-stack W → verdict | Today's DRAM (2.72 pJ/b) after a+b+d: in-stack W → verdict |
|---|---|---|---|---|
| C-8192 | 94.9 / 74.5 / 243.2 / 73.8 → not feasible | **84.0 / 74.5 / 277.0 / 125.4 → feasible** | 44.5 → feasible | 365.9 → not feasible |
| C-10240 | 119.1 / 93.2 / 312.7 / 73.8 → not feasible | **104.9 / 93.2 / 344.3 / 125.4 → feasible** | 55.8 → feasible | 457.7 → not feasible |
| C-12288 | 142.2 / 111.8 / 363.7 / 73.8 → not feasible | **125.9 / 111.8 / 413.4 / 125.4 → not feasible** | 66.8 → feasible | 549.0 → not feasible |
| P-8192 | 105.0 / 83.9 / 251.6 / 73.8 → not feasible | **93.5 / 83.9 / 291.4 / 125.3 → feasible** | 49.1 → feasible | 410.5 → not feasible |
| P-10240 | 131.4 / 104.8 / 316.7 / 73.8 → not feasible | **116.8 / 104.8 / 362.4 / 125.3 → marginal** | 61.6 → feasible | 513.4 → not feasible |
| P-12288 | 158.0 / 125.8 / 385.4 / 73.8 → not feasible | **140.0 / 125.8 / 429.0 / 125.3 → not feasible** | 73.6 → feasible | 615.7 → not feasible |
| M-8192 | 100.0 / 79.2 / 248.2 / 73.8 → not feasible | **88.8 / 79.2 / 285.6 / 125.3 → feasible** | 46.8 → feasible | 388.5 → not feasible |
| M-10240 | 124.8 / 99.0 / 307.4 / 73.8 → not feasible | **111.1 / 99.0 / 361.8 / 125.3 → marginal** | 58.4 → feasible | 485.2 → not feasible |
| M-12288 | 150.3 / 118.8 / 376.8 / 73.8 → not feasible | **132.8 / 118.8 / 417.2 / 125.3 → not feasible** | 70.5 → feasible | 582.4 → not feasible |

Lever-by-lever detail (in-stack W / ceiling W, verdict):

| Version | (a) two-sided only | (b) hybrid bonding only | (a)+(b) | (a)+(b)+(d) | (a)+(b)+(d), weak bottom path 2.0 K/W | (a)+(b)+(d), strong bottom path 0.6 K/W |
|---|---|---|---|---|---|---|
| C-8192 | 95.1/106.6 marginal | 95.0/92.9 not | 94.9/125.0 feasible | 84.0/125.4 feasible | 84.0/102.2 feasible | 84.0/153.2 feasible |
| C-10240 | 118.7/106.6 not | 119.0/92.9 not | 118.6/125.0 marginal | 104.9/125.4 feasible | 105.0/102.2 not | 105.1/153.2 feasible |
| C-12288 | 142.5/106.6 not | 142.9/92.9 not | 142.5/125.0 not | 125.9/125.4 not | 125.8/102.2 not | 126.0/153.2 feasible |
| P-8192 | 105.3/106.5 marginal | 105.3/92.9 not | 105.6/125.0 feasible | 93.5/125.3 feasible | 93.5/102.2 marginal | 93.6/153.1 feasible |
| P-10240 | 131.7/106.5 not | 131.6/92.9 not | 131.2/125.0 not | 116.8/125.3 marginal | 116.6/102.2 not | 116.8/153.1 feasible |
| P-12288 | 158.1/106.5 not | 157.6/93.0 not | 158.3/125.0 not | 140.0/125.3 not | 140.1/102.2 not | 139.9/153.1 marginal |
| M-8192 | 100.3/106.6 marginal | 100.2/92.9 not | 100.2/125.0 feasible | 88.8/125.3 feasible | 88.6/102.2 marginal | 88.8/153.2 feasible |
| M-10240 | 125.2/106.6 not | 125.0/93.0 not | 125.1/125.0 not | 111.1/125.3 marginal | 110.9/102.2 not | 111.1/153.2 feasible |
| M-12288 | 150.3/106.6 not | 150.0/92.9 not | 149.9/125.0 not | 132.8/125.3 not | 133.2/102.2 not | 133.1/153.2 marginal |

**What this means:**
- **The 8,192-bit versions (C, P, M) become feasible** with two-sided cooling plus hybrid bonding plus an off-stack switch die, at roadmap DRAM energy: 84–94 W in-stack against a ≈125 W ceiling. **C-10240 is feasible (narrowly); P-10240 and M-10240 are marginal.**
- **The 12,288-bit versions do not become safer under this calibrated model.** At 126–140 W they sit at or above the ≈125 W ceiling. They only fit with a strong bottom heat path (0.6 K/W → ≈153 W ceiling: C feasible, P and M marginal) or with lever (c).
- **≤ 75 W in-stack** is reached **only with lever (c) on top of roadmap DRAM** (optimistic): all nine come out at 44.5–73.6 W. The 8,192-bit versions (44.5–49.1 W) would then be feasible even with ordinary single-sided cooling.
- **At today's DRAM energy (2.72 pJ/b), no version is feasible** (C-8192 ≈366 W after all levers). Even with fine-grained DRAM on today's process (≈1.28 pJ/b), C-8192 is ≈177 W, which is over the ≈125 W ceiling.
- **Total package heat rises slightly with lever (d)** (e.g. C-8192 243 → 277 W), because the laser works ≈1 dB harder and the switch drivers move outside the stack. The heat is moved out of the memory, not removed.

**Link, timing, WDM rerun:**
- **Link:** with the +1 dB coupler of lever (d), the worst-lane launch stays ≈10.3–10.8 dBm (C/P) and ≈6.8–7.0 dBm (M), under the 100 mW (20 dBm) per-line class. Feasible at 6.0 dB.
- **Timing:** inside the stack the geometry is unchanged, and hybrid bonding shortens stack height (published ≥15%), which slightly shortens paths. The off-stack switch die adds a fixed, length-matched delay, not skew. **The top-latch deskew still holds within one period** (99.9th-percentile skew ≈34 ps unequalized, ≈10 ps length-matched, vs 55.6–62.5 ps).
- **WDM:** unchanged (32 colors at 100 GHz from one comb, ≈0.16 dB median penalty).

**Remaining risks:**
1. Every "feasible" still depends on **roadmap-class DRAM energy**. Superseded by §§23.11–23.14.
2. The **bottom heat path** in two-sided cooling is an assumption (0.6–2.0 K/W). It decides whether the 10,240- and 12,288-bit versions fit.
3. **Hybrid bonding of 16-high stacks** is still being qualified industry-wide.
4. **The photodiode-driven top latch** (−10 dBm assumption) is still unproven.
5. The ladder model is 1-D, with no lateral hotspots and no refresh-rate increase at high temperature.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 14 is new.


### 23.12 Buildable-today family (direction)

**the question (verbatim):** "Please do, are mine better?" This section checks the **older** families with **today's** DRAM energy, not 2035 projections. It uses the same corrected power and thermal models as Sections 23 and 23.11 (`verification/today.py`, `today_results.json`). Everything here is an **engineering estimate**, not a measurement.

**Assumptions**

- **DRAM energy today: 2.72 pJ/bit in the stack.** This is published HBM2 (2017) data: activation 1.21 + on-die data movement 1.51 pJ/bit, from O'Connor et al., MICRO 2017. It is conservative, because a 2025–2026 HBM4E core is probably better.
- **Cooling ceilings:**
  - (i) Single-sided, MR-MUF: about 75 W.
  - (ii) Two-sided cooling + hybrid bonding: about 125 W.
  - Lever (d), the off-stack switch die, is used in both cases because it always lowers in-stack heat. Levers a and b are used in case (ii).
- **"Feasible"** means ≤ 85 % of the ceiling. "Marginal" means between 85 % and 100 % of the ceiling.
- **Optics:** 6.0 dB budget. Implementation option 1: no SerDes, TIA or CDR in the memory layers, and a photodiode-driven top latch.

**Table 23.12-A. Section 18/19 family (C 8 / P 11 / M 10 Gb/s) at today's DRAM energy**

| Version | TB/s | In-stack W | (i) 1-sided ~75 W | (ii) 2-sided + HB ~125 W | Package W (incl. laser) |
|---|---|---|---|---|---|
| C-2000 / 2250 / 2500 / 2750 | 2.00–2.75 | 45.8–63.0 | **feasible** | **feasible** | 94–129 |
| C-3000 | 3.00 | 68.7 | marginal | **feasible** | 141 |
| P-2000 | 2.75 | 62.1 | **feasible** | **feasible** | 110 |
| P-2250 | 3.09 | 69.9 | marginal | **feasible** | 124 |
| P-2500 / 2750 / 3000 | 3.44–4.13 | 77.7–93.2 | not feasible | **feasible** | 138–166 |
| M-2000 / 2250 | 2.50–2.81 | 56.6–63.7 | **feasible** | **feasible** | 103–116 |
| M-2500 | 3.13 | 70.8 | marginal | **feasible** | 129 |
| M-2750 / 3000 | 3.44–3.75 | 77.9–85.0 | not feasible | **feasible** | 142–155 |

**Section 20 family (4,096–8,192 bits at 16 / 20 / 18 Gb/s):** none of these is feasible today. In-stack heat is 183–455 W, which is above even the ~125 W ceiling.

**Table 23.12-B. Largest version feasible today (width found by a 128-bit sweep)**

| Cooling | C | P | M |
|---|---|---|---|
| (i) 1-sided, ~75 W | 2,688 b @ 8 Gb/s = 2.69 TB/s (61.5 W) | 2,048 b @ 11 = 2.82 TB/s (63.6 W) | 2,176 b @ 10 = 2.72 TB/s (61.6 W) |
| (ii) 2-sided + HB, ~125 W | 4,608 b @ 8 = 4.61 TB/s (105.5 W) | 3,328 b @ 11 = 4.58 TB/s (103.4 W) | 3,712 b @ 10 = 4.64 TB/s (105.1 W) |

At today's DRAM energy, heat limits **total bandwidth**, not the per-bit rate:

- Single-sided cooling caps out at about 2.6–2.8 TB/s at any lane rate.
- Two-sided cooling + hybrid bonding caps out at about 4.5–4.6 TB/s. Examples: C 2,304 b @ 16, P 2,048 b @ 18, M 2,176 b @ 17.

**Comparison with Samsung HBM4E**

HBM4E reference: 2,048 bits, 16 Gb/s, about 4.1 TB/s, about 75–80 W per stack. The wattage is a secondary-source envelope, not a measured product figure. It implies about 2.3–2.4 pJ/bit for the whole stack.

- **Bandwidth.**
  - Single-sided: the buildable-today stacks (≈2.7–2.8 TB/s) are **below** HBM4E.
  - Two-sided + hybrid bonding: they reach ≈4.6 TB/s, which is **about 12 % above** HBM4E. That gain comes from cooling HBM4E does not need.
- **Heat per bit in the stack.**
  - With the 2017 DRAM core, the stack is ≈2.8 pJ/bit, which is **worse** than HBM4E. That is unfair to project, because the core is older.
  - Like-for-like, giving the stack the same core HBM4E implies (≈1.6–1.7 pJ/bit, estimated), the in-stack energy is ≈1.64 pJ/bit. A 2,048 b × 16 Gb/s stack would then dissipate **≈54 W in the stack versus ≈75–80 W**, which is **about 30 % cooler memory**.
  - With that modern core, the same thermal model gives ≈4.4–4.9 TB/s single-sided and ≈7.4–7.9 TB/s with two-sided cooling + hybrid bonding.
- **Total energy per bit (package, including the external laser).** **HBM4E is better.**
  - the stack needs about 3.2 pJ/bit with a modern core (≈104 W at 4.1 TB/s), versus about 2.3–2.4 pJ/bit for HBM4E.
  - The continuous-wave laser costs about 1.5 pJ/bit at 16 Gb/s and about 2.9 pJ/bit at 8 Gb/s. Slower lanes therefore cost more energy per bit.
  - The design **moves** heat out of the stack. It does not reduce total energy.
- **Where HBM4E is clearly better:**
  - It is shipping, standardized, and qualified.
  - It has lower total energy and no external laser or fiber.
  - It has a known yield and cost.
  - It has a mature test and repair infrastructure.
- **Plausible advantages for the stack (qualitative, unproven):**
  - Cooler DRAM layers, which may mean less refresh and better retention.
  - Optical reach to the GPU, so less beachfront limit and possibly more stacks per GPU.
  - Data TSVs replaced by light, so fewer data TSVs. The count is not quantified.
  - Fire-on-change latching, which saves switching energy in the latch and drivers, but not DRAM or continuous-wave laser energy.
  - Tamper-evidence through optical path monitoring (Military).
  - A per-layer color and route structure that is distinct from HBM claims.

**Do the inventive elements still add value at these speeds?** Yes, but the value is structural rather than about raw speed:

- **0/1 short/long split and the top latch with deskew:** at 8–11 Gb/s the bit period is 91–125 ps, so the deskew margin is large and timing is easy.
- **Per-layer color:** this is what makes the passive WDM fan-out with one channel per bit possible.
- **Hybrid shaft-to-edge route:** this sets the optical path budget.
- **Fire-on-change:** its energy value is small, because DRAM and laser energy dominate.

**Verdict:**

- **Today, single-sided:** the Section 18/19 designs up to about 2,000–2,700 bits are buildable. Those are C-2000 to C-2750, P-2000 and M-2000/2250. They are not faster than HBM4E.
- **With two-sided cooling + hybrid bonding:** all 15 Section 18/19 versions are feasible today. The top versions (P-3000 at 4.1 TB/s) match HBM4E, and the best widths reach about 4.6 TB/s.
- **The Section 20 family and the Section 23 headline widths** need a better-than-today DRAM core.
- **Honest summary:** the design is **not better than HBM4E today on total energy or maturity**. It is **plausibly better on in-stack heat** with the same DRAM core and on placement reach. These are the claimable differentiators.

Private written-concept material only. Not filed, not published, not a legal opinion.


### 23.13 Best sellable thermal combination (11:23– direction)

**project (verbatim):**
- ""

All levers in this section are **implementation options**, not the conception. Every number is an **engineering estimate** from the calibrated 1-D ladder (`verification/combos.py`, `combos_results.json`). The ladder has a 45 K rise budget (40 °C coolant, 85 °C DRAM). Lane rates are unchanged, the budget is 6.0 dB, and the inventive elements are unchanged. Cost figures are rough. They are flagged as assumptions unless a source is cited.

**Why storing heat or relaying it to other towers does not help.** At steady state, every watt the stack makes has to reach the coolant.
- **Storage only delays the problem.** The whole stack holds only about 0.16 J/K (≈0.22 g of silicon). A phase-change material (≈200 J/g, typical paraffin) holding just 50 W of excess for one hour would need ≈0.9 kg.
- **Relaying to other towers doesn't work under AI load.** Neighbouring stacks carry the same load, so they have no spare capacity.
- **What does help is spreading** heat into a larger cold-plate area or a second (bottom) path. That is levers f, h and i below.
- **Thicker dies** add height (JEDEC stack-height limit) and barely change resistance (Section 23.11).
- **"More copper" helps** when it is used as vertical pillars (e), a base or bottom spreader (f), or a sidewall frame (i).

**Levers evaluated (applied on top of a + b + d)**

| Lever | What it is | Source / basis | Model factor (assumption) | Maturity | Rough added cost |
|---|---|---|---|---|---|
| e | Copper thermal TSVs aligned and shorted to dummy bumps | Xylem, MICRO 2017: local die-to-die R ≈30× lower, 0.63–0.81 % area, −5 to −8.4 K | die-to-die R ×0.7 | High (dummy bumps already used in HBM) | Low (≈1 % die area) |
| f | Copper / vapor-chamber base and bottom cold plate ("change the base it connects to") | Vapor-chamber lids ≈10–25 % lower R than copper lids (vendor literature) | bottom R 1.0 → 0.7 K/W | Medium (VC lids are commercial; a bottom path under HBM is new) | Medium (assumption) |
| h | CVD-diamond or Cu-diamond spreader under the lid | Akash Systems: −10 to −20 K GPU hotspot; 4-inch CVD diamond wafer ≈$8,500 (2023), falling ≈3.5 %/yr; Cu-diamond 516–930 W/mK | top R ×0.8 | Medium-high (diamond-cooled servers already sold) | Medium: ≈$150–300 raw diamond per 15×15 mm piece (estimate); Cu-diamond cheaper |
| g | Lidless direct-to-silicon liquid microcooler on the top die | TSMC IMC-Si, ECTC 2025: θJA 0.064 → 0.055 °C/W, >2.6 kW, commercialization ≈2027 (secondary source); Microsoft/Corintis 2025: up to 3× vs cold plates, −65 % peak rise | top R ×0.65 (band 0.5–0.8) | Medium (foundry demo, not shipping) | Medium-high (not published) |
| i | Copper sidewall frame in the mold around the stack | JSTS FEA: 16-die HBM max temperature 115.4 → 99.8 °C (simulation only) | per-die edge path calibrated to −17 % rise | Low-medium (simulation only) | Low material, new mold tooling |
| f+ | Thermally active (liquid-cooled) interposer under the stack | IBM benchmark (Brunschwiler et al., J. Electron. Packag.): dual-side topology holds 672 W within 50 K | bottom R 0.4 K/W | Low (research) | High |
| j | Interlayer microfluidic cavities inside the stack | IBM: ≈180 W/cm² per layer; >200 W/cm² at 1 cm² falling to <100 W/cm² at 4 cm²; cavities 100–200 µm high | 4 cavities at 0.30 K/W each | Very low for 16-high HBM: cavities conflict with ~30 µm dies, TSV pitch and stack height | Very high; yield risk |
| — | Graphite sheets | High in-plane but poor through-plane conductivity (typical datasheet values) | not modelled | — | Rejected: the stack needs vertical conduction |

**Table 23.13-A. Combinations: cooling ceiling, today's maximum, and the 2035 family**

| Combo | Ceiling (W, 45 K) | Today's DRAM: max feasible @ C16 / P18 / M17 | TB/s | 2035 family feasible (of 9) | Buildability / cost |
|---|---|---|---|---|---|
| S0 a+b+d (Section 23.11) | 125 | 2,304 / 2,048 / 2,176 b | 4.6 | 4 (+2 marginal) | baseline |
| S1 + e | 127 | same | 4.6 | 4 (+3 marginal: P/M-10240, C-12288) | low |
| S2 + e + f | 146 | 2,688 / 2,432 / 2,560 b | 5.4–5.5 | 6 (+3 marginal) | low-medium |
| **S3 + e + f + h (RECOMMENDED)** | **164** | **3,072 / 2,688 / 2,944 b** | **6.0–6.3** | **9 (P-12288 narrow)** | **medium; all parts exist today** |
| S4 + e + f + g | 185 | 3,456 / 3,072 / 3,200 b | 6.8–6.9 | 9 | medium-high; ≈2027 |
| S5 + e + f + g + i (premium) | 201 | 3,712 / 3,328 / 3,584 b | 7.4–7.6 | 9 | medium-high; sidewall is simulation-only |
| P1 S5 + active interposer + g@0.5 | 277 | 5,248 / 4,608 / 4,864 b | 10.3–10.5 | 9 | high; research |
| P2 P1 + interlayer microfluidics | ≈820 | ≥ 8,192 b (sweep cap) | ≥ 16 | 9 | very high; research (TRL 3–4) |

**Older lane rates (C 8 / P 11 / M 10) under S3, today's DRAM:** C-6,016, P-4,480 and M-4,864 bits, about 6.0–6.2 TB/s. These rates cost more laser energy per bit.

**Recommended sellable combo: S3.** It is a + b + d plus:
- (e) copper thermal pillars,
- (f) a copper or vapor-chamber base with a bottom cold plate,
- (h) a Cu-diamond or CVD-diamond spreader.

Every element is already made somewhere in the industry. No liquid enters the stack, and no change is needed to the DRAM dies beyond about 1 % area for thermal pillars.

**Table 23.13-B. Under S3**

| Version | Lane rate (Gb/s) | TB/s | In-stack W | Ceiling W | Package W (incl. laser) | Link (6.0 dB) | Verdict |
|---|---|---|---|---|---|---|---|
| Today: C-3072 | 16 | 6.14 | 137 | 164 | 209 | feasible | **feasible** |
| Today: P-2688 | 18 | 6.05 | 135 | 164 | 199 | feasible | **feasible** |
| Today: M-2944 | 17 | 6.26 | 140 | 164 | 210 | feasible | **feasible** |
| 2035: C-8192 / 10240 / 12288 | 16 | 16.4 / 20.5 / 24.6 | 84 / 105 / 126 | 165 | 281 / 346 / 426 | feasible | **feasible** |
| 2035: P-8192 / 10240 / 12288 | 18 | 18.4 / 23.0 / 27.6 | 93 / 117 / 140 | 165 | 289 / 367 / 428 | feasible | **feasible** (P-12288 narrow: 140 vs 140.4 limit) |
| 2035: M-8192 / 10240 / 12288 | 17 | 17.4 / 21.8 / 26.1 | 89 / 111 / 133 | 165 | 287 / 365 / 418 | feasible | **feasible** |

Worst-lane launch power is about 10.2–10.6 dBm (C/P) and 6.8–7.1 dBm (M), within the link budget. Timing and WDM results are unchanged from Section 23 because lane rates and the color plan are unchanged.

**Premium option: S4/S5** (adds a lidless direct-to-silicon liquid top, plus a copper sidewall).
- With today's DRAM: ≈6.8–7.6 TB/s.
- With 2035 DRAM: all 9 versions have wide margin.
- In the sensitivity check (top factor 0.5–0.8, or no base gain), all 9 stay feasible.
- Cost is higher and depends on foundry availability (TSMC ≈2027).

**Research tier: P1/P2** (active interposer, interlayer microfluidics) would unlock ≥10 TB/s with today's DRAM, but it is not sellable soon.

**Honest caveats:**
1. Heat moved out of the stack still has to be removed somewhere. Package power including the external laser is 200–430 W per stack.
2. The 0.65 / 0.7 / 0.8 lever factors are assumptions anchored to the cited results, not measurements on an HBM-class stack.
3. The bottom heat path (two-sided cooling) beside a GPU on an interposer is unproven.
4. A diamond-to-silicon interface and CTE mismatch add warpage risk.
5. The model is 1-D: no lateral hotspots, no refresh derating.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 15 is new.


### 23.14 Maximum-width families at full lane rates (direction)

**project (verbatim):** ""

**Rules for this section:**
- Lane rates are at full speed and are not slowed: Commercial 16, Private 18, Military 17 Gb/s.
- **"Feasible" means at least 15 % thermal margin** below the cooling ceiling and a feasible link at the 6.0 dB budget. "Marginal" versions are excluded.
- Widths are in steps of 512 bits.
- Results come from `verification/maxw.py`, `headline14.py`, `maxw_results.json` and `headline14_results.json`.
- Cooling combinations (S0–S5, Section 23.13) are **implementation options**, not the conception.
- Every number is an **engineering estimate**.

**All embodiments kept.** Every version in Sections 18–23.13 stays in this document as a licensable embodiment. That includes:
- every line, width and lane-rate tier;
- every cooling combination S0–S5;
- the diamond options (CVD diamond, Cu-diamond composite, S3) and the no-diamond options (S2; lidless liquid S4/S5);
- the premium and research options P1/P2.

Section 23.14 adds headline choices only. Nothing is withdrawn.

**Checks repeated on the new maxima:**
- **Link:** worst-lane launch ≈9.9–10.7 dBm (C/P) and ≈6.9–7.0 dBm (M), all feasible.
- **Timing:** unchanged by width, because skew depends on path length, not lane count. Fold-equalised skew is 9.9 ps at p99.9, which is 16–18 % of a 16–18 Gb/s bit. That is feasible.
- **WDM:** 32 colors at 100 GHz from one comb, unchanged.
- **Edge density:** the widest version needs 512 waveguides (32 colors each) on a ≈44 mm die edge. That is a ≈86 µm pitch, versus a few-µm SiN capability.
- **Heat flux:** ≤140 W/cm², below the ≈250 W/cm² uniform figure TSMC reports for IMC-Si.

**Table 23.14-A. Maximum feasible width per line (≥15 % margin, full lane rates)**

| DRAM | Cooling | Commercial @16 | Private @18 | Military @17 (separate app.) |
|---|---|---|---|---|
| Today (2.72 pJ/b) | S3 recommended | **3,072 b**: 6.14 TB/s, 137 W (16.6 %) | **2,560 b**: 5.76 TB/s, 128 W (22 %) | 2,560 b: 5.44 TB/s, 121 W |
| Today | S5 premium | **3,584 b**: 7.17 TB/s, 160 W (20 %) | **3,072 b**: 6.91 TB/s, 154 W (23 %) | 3,584 b: 7.62 TB/s, 170 W (15.5 %) |
| 2035 roadmap | S3 recommended | **13,312 b**: 26.6 TB/s, 137 W (17 %) | **12,288 b**: 27.6 TB/s, 140 W (15.2 %) | 12,800 b: 27.2 TB/s, 139 W |
| 2035 roadmap | S5 premium | **16,384 b**: 32.8 TB/s, 168 W (17 %) | **14,848 b**: 33.4 TB/s, 169 W (16 %) | 15,360 b: 32.6 TB/s, 166 W (18 %) |

Each cell shows width, bandwidth, in-stack heat, and thermal margin in brackets. The next 512-bit step up in every cell is only marginal (3–15 % margin). Ceilings are ≈164–165 W (S3) and ≈201 W (S5).

**First headline proposal (11:36 PM; superseded by the tiered family below for headline purposes; all widths kept as licensable embodiments)**

| Generation | Line | Standard (S3) | Premium (S5) | TB/s range | In-stack W | Package W incl. laser |
|---|---|---|---|---|---|---|
| Gen-1 (today's DRAM) | Commercial | 2,048 / 2,560 / 3,072 | 3,584 | 4.1–7.2 | 92–160 | 141–244 |
| Gen-1 (today's DRAM) | Private | 1,536 / 2,048 / 2,560 | 3,072 | 3.5–6.9 | 77–154 | 114–227 |
| Gen-2 (2035 DRAM) | Commercial | 10,240 / 12,288 / 13,312 | 16,384 | 20.5–32.8 | 105–168 | 347–569 |
| Gen-2 (2035 DRAM) | Private | 8,192 / 10,240 / 12,288 | 14,336 (max 14,848) | 18.4–32.3 (33.4 only at the 14,848 maximum) | 93–164 | 282–513 |

Gen-1 C-2048 matches HBM4E's 2,048-bit width and bandwidth (4.1 TB/s).

*A hardened version of the same stack is possible. It is described in a separate application.*

**Tiered headline family (11:48– direction).** This supersedes the first proposal above for headline purposes.

project (verbatim):
- "?"
- "Yes please make.it correct"
- ""

**Tier logic:**
- **Commercial** is for everyday buyers at a lower price. It is the lowest tier: 16 Gb/s with the cheaper S3 cooling, and S5 at premium.
- **Military** sits in the middle. It is valued for robustness and hardening (17 Gb/s, spare lanes). It is described only in the separate 23.14-M section and application.
- **Private** is for companies and is the best tier: 18 Gb/s with the strongest cooling at every tier.

At every matching tier and generation the order is **Commercial < Military < Private on both bits and TB/s**, checked in `verification/rebalance.py` and `rebalance_results.json`. Commercial is unchanged from the first proposal.

How each Military and Private model was cooled:
- The cheapest combo on the ladder S3 → S5 → S6 → P1 that keeps at least 15 % margin was chosen. Private starts at S5 or better.
- **S6** is S5 with the lidless direct-to-silicon liquid top at the strong end of the cited band (top R ×0.5). This is an assumption; Section 23.13 cites Microsoft/Corintis "up to 3×". Ceiling ≈231 W.
- **P1** is S6 plus a thermally active (liquid-cooled) interposer. It is research tier. Ceiling ≈277 W.

All of these are implementation options and engineering estimates.

**Table 23.14-B. Main family: Commercial vs Private** (Military's matching models are in 23.14-M)

| Gen | Tier | Commercial: bits / TB/s / combo / margin | Private: bits / TB/s / combo / margin |
|---|---|---|---|
| Gen-1 (today) | Standard 1 | 2,048 / 4.10 / S3 / 44 % | 3,072 / 6.91 / S5 / 23 % |
| Gen-1 (today) | Standard 2 | 2,560 / 5.12 / S3 / 31 % | 3,584 / 8.06 / S6 / 22 % |
| Gen-1 (today) | Standard 3 | 3,072 / 6.14 / S3 / 17 % | 4,096 / 9.22 / **P1** / 26 % |
| Gen-1 (today) | Premium | 3,584 / 7.17 / S5 / 20 % | 4,608 / 10.37 / **P1** / 17 % |
| Gen-2 (2035) | Standard 1 | 10,240 / 20.48 / S3 / 36 % | 11,264 / 25.34 / S5 / 36 % |
| Gen-2 (2035) | Standard 2 | 12,288 / 24.58 / S3 / 24 % | 13,312 / 29.95 / S5 / 25 % |
| Gen-2 (2035) | Standard 3 | 13,312 / 26.62 / S3 / 17 % | 14,336 / 32.26 / S5 / 19 % |
| Gen-2 (2035) | Premium | 16,384 / 32.77 / S5 / 17 % | 17,408 / 39.17 / **P1** / 29 % |

Margin is 1 minus in-stack W divided by the ceiling.

- **Links:** all feasible at 6.0 dB. Worst-lane launch is ≈10.1–10.8 dBm.
- **Timing:** unchanged, ≈9.9 ps p99.9 skew.
- **Package power including the laser:** Commercial 141–557 W; Private 228–618 W.

**Honest notes on Private:**
- Three Private models need research-tier P1 to keep the 15 % margin: Gen-1 Standard 3 (4,096 b), Gen-1 Premium (4,608 b) and Gen-2 Premium (17,408 b).
- With the more buildable S6, the margins would be thinner:
  - Gen-1 4,096 b: 11 %, marginal.
  - Gen-2 17,408 b: 14.5 %, marginal by 0.5 point.
  - Gen-1 4,608 b: 0 %, not usable without P1.
- So the Gen-1 Private top tiers are a **future / premium-cooling product**.
- Commercial was **not lowered**. It is physically possible (per the model) for Private to exceed it.
- If only S6-or-better buildable cooling is acceptable, the minimal fallback is to lower Commercial Gen-1 Standard 3 and Premium by 512 bits each (to 2,560 and 3,072). Private could then use S5/S6 with at least 15 % margin. This option is **not applied**; it is the choice.

**Main-family risks:**
1. Gen-2 depends on roadmap DRAM energy (Section 23).
2. The S3/S5/S6/P1 lever factors are assumptions (Section 23.13). S6 sits at the strong end of the cited band, and P1 (active interposer) is research tier.
3. Package power, mostly the external laser, reaches ≈557 W (C-16384) to ≈618 W (P-17408) per stack. That heat is outside the stack but still has to be paid for and cooled.
4. Lane counts up to 17,408 per stack are far beyond today's co-packaged optics (qualitative). Yield and test cost are unquantified.
5. The model is 1-D: no lateral hotspots, no refresh derating.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 16 is new (updated  with the tiered family).

---

### 23.14-M MILITARY LINE: FOR THE SEPARATE MILITARY APPLICATION ONLY

*This subsection is kept separate from the main Commercial + Private family and is intended for the separate military application (see filing plan). It uses general wording only and contains no sensitive specifics.*

The military line is the same prism optical stack with these differences:
- 17 Gb/s lanes;
- about 20 % spare optical lanes for redundancy;
- a larger loss margin per path;
- general hardening and tamper-evidence features, described in general terms only.

the inventive elements are unchanged: the 0/1 short/long split, the top latch with fire-on-change and deskew, per-layer color, and the hybrid shaft-to-edge route.

*First listing (11:36 PM), kept as licensable embodiments:*

| Generation | Standard (S3) | Premium (S5) | TB/s range | In-stack W | Worst-lane launch |
|---|---|---|---|---|---|
| M Gen-1 (today's DRAM) | 2,048 / 2,560 | 3,072 / 3,584 | 4.4–7.6 | 97–170 | ≈6.9–7.0 dBm, feasible |
| M Gen-2 (2035 DRAM) | 8,192 / 10,240 / 12,288 / 12,800 | 14,336 / 15,360 | 17.4–32.6 | 89–166 | ≈6.9–7.0 dBm, feasible |

All military rows meet the ≥15 % thermal margin. The tightest is M-3584 under S5 at 15.5 %. Military-specific environmental figures are intentionally not stated here.

**Tiered military family (direction).** This supersedes the first listing for headline purposes.

project (verbatim): ""

At each matching tier the Military model sits **above Commercial and below Private** on both bits and TB/s. The Commercial and Private models are in Table 23.14-B of the main section.

| Gen | Tier | Military: bits / TB/s / combo / margin | Order check (C < M < P, bits and TB/s) |
|---|---|---|---|
| Gen-1 (today) | Standard 1 | 2,560 / 5.44 / S3 / 26 % | 4.10 < 5.44 < 6.91 ✓ |
| Gen-1 (today) | Standard 2 | 3,072 / 6.53 / S5 / 28 % | 5.12 < 6.53 < 8.06 ✓ |
| Gen-1 (today) | Standard 3 | 3,584 / 7.62 / S5 / 15.5 % (thin) | 6.14 < 7.62 < 9.22 ✓ |
| Gen-1 (today) | Premium | 4,096 / 8.70 / S6 / 16 % | 7.17 < 8.70 < 10.37 ✓ |
| Gen-2 (2035) | Standard 1 | 10,752 / 22.85 / S3 / 30 % | 20.48 < 22.85 < 25.34 ✓ |
| Gen-2 (2035) | Standard 2 | 12,800 / 27.20 / S3 / 16 % | 24.58 < 27.20 < 29.95 ✓ |
| Gen-2 (2035) | Standard 3 | 13,824 / 29.38 / S5 / 26 % | 26.62 < 29.38 < 32.26 ✓ |
| Gen-2 (2035) | Premium | 16,896 / 35.90 / S6 / 21 % | 32.77 < 35.90 < 39.17 ✓ |

Worst-lane launch is ≈6.9–7.0 dBm, feasible. Military-specific environmental figures are intentionally not stated here.

Private written-concept material only. Not filed, not published, not a legal opinion.


### 23.15 Latch-coordinated laser gating (the inventive element)

**the inventive element** (12:16–, logged in the decision log): pulse or gate the external laser **in coordination with the top latch**. Light is emitted only for 0/1 transitions or data changes. The source stays dark while the data holds, because the top latch keeps the last value until the next change.

The gating hardware and parameters below are **implementation options, not the conception**. All numbers are **engineering estimates** (`verification/gating.py`, `gating_results.json`), applied to the tiered family of Section 23.14 (`rebalance_results.json`).

**Implementation assumptions (flagged):**
- **A shared comb cannot be gated per lane.** Per-lane gating therefore uses a per-lane SOA booster or a gate at the base. Blocking light with a modulator alone saves nothing, because the comb still burns the power.
- **Power split (assumption):** electrical laser power is 35 % shared comb and 65 % per-lane SOA.
- **SOA gate time ≈1 ns (assumption).** That gives 32-bit gate windows at 16–18 Gb/s, plus a 15 % guard and burst overhead. Bit-by-bit gating at 55–62 ps is not realistic.
- **Whole-comb gating:** only during stack-idle periods of at least 100 µs, with ≈5 µs wake and settling (assumption; comb wavelength and soliton re-lock is slow).
- **Bursty traffic:** stack-idle fraction is 0.5 × (1 − activity).
- **Random (iid) traffic:** no idle periods.
- **In stack:** only the light entering the stack is reduced. DRAM, latch and driver heat are unchanged.

**Table 23.15-A. Total package power (W, including laser) for the top (Premium) models, before → after gating, bursty traffic**

| Model | Before | 10 % activity | 25 % | 50 % | 100 % | In-stack change (10 % activity) |
|---|---|---|---|---|---|---|
| Gen-1 C-3584 (S5) | 245 | 183 (−25 %) | 195 (−20 %) | 214 (−12 %) | 245 (0) | −2.2 W of 160 |
| Gen-1 M-4096 (S6) (sep. app.) | 294 | 222 (−25 %) | 235 (−20 %) | 258 (−12 %) | 294 (0) | −2.5 W of 194 |
| Gen-1 P-4608 (P1) | 340 | 261 (−23 %) | 276 (−19 %) | 301 (−12 %) | 340 (0) | −2.8 W of 231 |
| Gen-2 C-16384 (S5) | 557 | 275 (−51 %) | 328 (−41 %) | 417 (−25 %) | 557 (0) | −10.0 W of 168 |
| Gen-2 M-16896 (S6) (sep. app.) | 588 | 295 (−50 %) | 350 (−41 %) | 443 (−25 %) | 588 (0) | −10.4 W of 183 |
| Gen-2 P-17408 (P1) | 618 | 315 (−49 %) | 372 (−40 %) | 468 (−24 %) | 618 (0) | −10.7 W of 199 |

Savings are larger in Gen-2 because the laser is the larger share of package power there. In Gen-1, today's DRAM dominates.

**Caveats:**
- With **random, non-bursty** data changes, a 32-bit gate window is almost always lit. Savings fall to ≤1.6 % at 10 % activity and ≈0 % at 25 % or more. The benefit depends on bursty, idle-heavy memory traffic.
- In-stack heat falls by ≤6 % (2–11 W), so the thermal verdicts and margins of Section 23.14 are unchanged.
- A fast SOA (well under 1 ns) or a per-lane source would raise the savings. Neither is assumed here.
- Comb restart time, SOA noise and patterning, and burst-mode receiver/latch timing at the first bit after wake are unverified.

**Suggested dependent claim (general wording, for counsel review):**
> The memory device of claim [1], wherein emission of light from the light source toward the stack is gated in coordination with the latching storage at the top of the stack, such that light is supplied to a data path substantially only when the logical value carried on that data path changes, and the light source or a gating element associated with that data path remains in a reduced-emission state while the latching storage holds an unchanged value.

Optional further dependent claim (implementation, general):
> ... wherein the gating is performed by at least one of (a) a per-path optical gate or amplifier between a shared multi-wavelength source and the stack, and (b) gating of the shared multi-wavelength source during periods in which no data path changes.

**Math check .** All tiered-family and gating figures were independently recomputed: bits × lane rate = TB/s for all 24 models, margins against each model's ceiling, the C < M < P order at every tier, and gating before/after watts and percentages. **No errors were found.**

Two clarifications:
- The P1 ceiling depends on the heat shape: ≈277 W for a uniform load, 277–279 W for the actual models.
- Package watts can differ by about ±2 % between separate Monte Carlo runs of the laser model. For example, C-16384 is 557 W in Table 23.14-B and 569 W in the first-proposal run.

**Optional step-up variants (simulation; headline family unchanged).** The gated laser removes ≈88 % of the light entering the stack at 10 % bursty activity. With the same cooling combos (no new cooling), **all four Gen-2 tiers could step up together by +512 bits** and still keep at least 15 % margin and the C < M < P order (`verification/stepup.py`, `stepup_results.json`):

| Gen-2 tier | Commercial (bits / TB/s / margin gated) | Military (separate app.) | Private |
|---|---|---|---|
| Standard 1 | 10,752 / 21.50 / 37 % (S3) | 11,264 / 23.94 / 30 % (S3) | 11,776 / 26.50 / 37 % (S5) |
| Standard 2 | 12,800 / 25.60 / 25 % (S3) | 13,312 / 28.29 / **18 %** (S3) | 13,824 / 31.10 / 26 % (S5) |
| Standard 3 | 13,824 / 27.65 / **19 %** (S3) | 14,336 / 30.46 / 28 % (S5) | 14,848 / 33.41 / 21 % (S5) |
| Premium | 16,896 / 33.79 / **19 %** (S5) | 17,408 / 36.99 / 23 % (S6) | 17,920 / 40.32 / 31 % (P1) |

**Bold** marks the three variants that need gating to reach 15 %. Without gating they are at 12.6–14.3 %.

None of the Gen-1 tiers can step up. Each one has at least one model below 15 % even when gated, because today's DRAM heat dominates. The exception is Gen-1 Private Standard 3 alone, which could step 4,096 → 4,608 (10.37 TB/s, 17.7 % gated) and keep the order. That would equal the Private Premium width, so it is not proposed.

**Caveat:** these variants rely on activity staying near 10 % and bursty. At sustained high activity the margin reverts to the ungated value. They would therefore need an activity or thermal cap, and they are optional variants, not headline models.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 17 is new.


### 23.16 Placement: towers on top of the GPU vs around it (engineering estimate)

*Implementation options, not the conception. Patch-only text for a later PDF update. Script: `prism_placement.py`. Results: `prism_placement_results.json`. Chart: `fig18-placement-on-top-vs-around.png`. Checked with `prism_check.py` first: PASS, with the 3 known warnings.*

#### Public inputs (each opened on 2026-11-16)
- **GPU:** NVIDIA Blackwell datasheet. Two reticle-limited dies, 8 HBM3E stacks, TDP up to 1,000 W (HGX B200) or 1,200 W (GB200). https://dam-cdn.nvd.orangelogic.com/AssetLink/y441155802qub41q118b2852i557jem5.pdf
- **Reticle size and 12-stack packages:** TSMC, reported by Tom's Hardware on 27 Apr 2026. A reticle is 26×33 mm (858 mm²). A 5.5-reticle CoWoS package with up to 12 HBM3E/HBM4 stacks is in mass production. https://www.tomshardware.com/tech-industry/semiconductors/tsmcs-details-next-gen-cowos-roadmap-over-14-reticle-packages-and-48x-leap-in-compute-power-expected-by-2029-massive-size-enables-24-hbm5e-stacks-and-additional-memory-bandwidth-jump
- **HBM4 footprint:** SK hynix at Hot Chips 2026, reported by ServeTheHome. The part is 12.8×11 mm with a 775 µm Z-height. https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
- **DRAM temperature:** a JEDEC-standard DDR4 datasheet. Normal case range is 0–85 °C. The extended range is 85–95 °C and needs double refresh. https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6465/D2516AN9EXGXN-TU.pdf
- **Competitors (already cited in §20.1):**
  - Samsung: HBM4E is 4 TB/s per stack; HBM4 is 3.3 TB/s.
  - Chip Log: 4× zHBM gives about 32 TB/s.

#### Assumptions
- Each GPU die is about 800 mm², so 2 dies are about 1,600 mm².
- Average GPU flux is 0.625 W/mm² at 1,000 W and 0.75 W/mm² at 1,200 W.
- Hotspots are not modelled. This makes the on-top result look better than it really is.
- The Gen-2 GPU is set at 1,200–1,600 W. No public spec exists.
- The thermal model is the 1-D ladder from §§23.11–23.15: a 121 mm² column, 40 °C coolant, a DRAM limit of 85 °C, and the S3/S5/S6/P1 levers.
- **On top:** the GPU patch is added as a node under the tower's base die, and the bottom cold-plate lever now cools the GPU.
- **Fit on top:** 6 sites per die, 12 in total, with no keep-out. This is optimistic.

#### Results
**On top of the GPU** (heat from the GPU soaks up into the DRAM):
- The highest GPU flux a tower can sit on at full load is 0.22–0.67 W/mm², depending on the model.
- The average flux of today's GPUs is 0.625–0.75 W/mm².
- **So 0 towers can go on top at full GPU power, for every model.** Only the P1 tiers come close: Gen-1 P-Std3 reaches 0.59 W/mm² and Gen-2 P-Premium reaches 0.67 W/mm².
- Putting a tower on top would only work over low-power areas of the GPU (SRAM or I/O) at 0.2–0.4 W/mm² or less. No public flux map exists to confirm this.
- This matches §22.3.

**Around the GPU** (limited by beachfront):
- 8 sites, as on B200-class GPUs, or 12 sites, as on TSMC's 5.5-reticle package.
- Each tower keeps its §23.14 margin of 15.5–28.8%.

| Gen | Model range | Package TB/s, 8 around | Package TB/s, 12 around | On-package heat, 8 around (GPU + towers, laser excluded) | Off-stack laser, 8 towers |
|---|---|---|---|---|---|
| Gen-1 | C-Std3 to P-Prem | 49.1–83.0 | 73.7–124.4 | 2,120–2,880 W (at 1,000 W GPU) | 573–838 W |
| Gen-2 | C-Std3 to P-Prem | 213–313 | 319–470 | 2,376–2,912 W (at 1,200 W GPU) | 2,442–3,231 W |

**Recommended mix: 0 on top + 8 around, or 12 around on a 5.5-reticle package.**
- With 8 around, every model beats 8× HBM4E (32 TB/s) and 4× zHBM (about 32 TB/s) by 1.5–2.6× in Gen-1 and 6.7–9.8× in Gen-2.
- A lower-power option for the same bandwidth:
  - 4 Gen-1 P-Premium towers give 41.5 TB/s, with 940 W of tower heat plus 419 W of laser.
  - 1 Gen-2 P-Premium tower gives 39.2 TB/s.

#### Limits
- **Package power is the real limit.** With 8 towers, the package draws 2.1–2.9 kW, more than the 1.2 kW zHBM-class budget. Gating (§23.15) reduces this.
- HBM4E power per stack is not cited, so no like-for-like power comparison against HBM is made.
- This is a 1-D model, with no lateral spreading and no hotspots. Its results are directional only.


### 23.17 Materials and shapes for tower heat (engineering estimate)

**the question (16 Nov 2026, verbatim):** ""

*Everything below except the question is an **implementation option**, not the conception. Patch-only text for a later PDF update; the PDF and the earlier files were not edited. Script: `prism_materials.py`. Results: `prism_materials_results.json`. Chart: `fig19-materials.png`. Private; not uploaded or shared.*

#### 1. What each of the categories can do (sources opened 16 Nov 2026)

| Category | Real material / shape | Key number (source) | What it does in the tower | Verdict |
|---|---|---|---|---|
| Metal | Copper, nanotwinned Cu (low-temp Cu–Cu bonds), silver, aluminium | nt-Cu bonds at 150–250 °C, near-bulk resistivity (Sci. Rep. 5, 9734, https://www.nature.com/articles/srep09734) | Thermal pillars/TSVs and bonds between dies | Already in S3; little extra gain (interfaces are not the bottleneck: L3 = +3 %) |
| Liquid metal | Gallium alloys ([REDACTED media A]) as the top TIM | 16.5 W/mK (https://en.wikipedia.org/wiki/[REDACTED media A]); shipped in PS5 (https://www.tweaktown.com/news/75545/) | Replaces grease/pad on the top path | **Buildable today**, +16 % alone |
| Foil | Pyrolytic graphite sheet; CVD diamond; cubic BAs | PGS 1,950 W/mK in-plane but only 10–20 W/mK through (Panasonic, https://industrial.panasonic.com/ww/faq/faq0103); diamond TM200 >2,000 W/mK (https://e6cvd.com/us/application/thermal/tm200-10-0x10-0x0-5mm-pl-1.html); BAs 1,000–1,300 W/mK (Science, https://www.science.org/doi/10.1126/science.aat5522) | Side-wall wrap that carries heat sideways/up to the plate; diamond already in S3 top spreader; BAs is lab-only | Side foil **buildable today** (+53 % alone, edge contact assumed) |
| Dust / fillers | BN, AlN, diamond powder in underfill/mould | BN-filled MUF ~4 W/mK; SK hynix advanced MR-MUF 1.6× heat dissipation (https://news.skhynix.com/en/rulebreaker-revolutions-mr-muf-unlocks-hbm-heat-control/) | Helps bump-bonded stacks; prism is hybrid-bonded, so only the edge fill benefits | Small gain for prism |
| Water / liquid | Microchannels etched in the top die; interlayer pin-fin cavities; a cooling die under the tower | TSMC: >2.6 kW, 4.8 W/mm² at 63 K rise (~13 mm²K/W) (https://doi.org/10.23919/vlsicircuits52068.2021.9492489; https://www.tomshardware.com/news/tsmc-exploring-on-chip-semiconductor-integrated-watercooling); TSMC IMC-Si 2 kW, 3.2 W/mm², 40 °C water, <10 W pump (https://doi.org/10.1109/ectc51529.2024.00164); Microsoft: up to 3× cold plates, −65 % max rise (https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/); IBM interlayer: 390 W from 1 cm² 3-tier stack at 54.7 K (https://research.ibm.com/publications/heat-removal-performance-scaling-of-interlayer-cooled-chip-stacks) | Biggest lever of all: brings water to the silicon | Top-die channels: **demonstrated, near-term**; interlayer: **research** |
| Gas | Helium fill; vacuum/low pressure | He 0.15 vs air 0.026 W/mK (helium HDDs, https://www.researchgate.net/publication/225162945) | Only helps where there are gas gaps; hybrid-bonded stack has none | Negligible in-stack; vacuum = insulator |
| Insulation / sand | Silica aerogel; air gap; "sand" = fused-silica filler | Aerogel sheet 0.020 W/mK (Panasonic NASBIS, https://industrial.panasonic.com/cdbs/www-data/pdf/AYA0000/AYA0000C62.pdf); refined silica sand is already the filler in mould compound | Shields DRAM from GPU or laser heat | Alone it **hurts** on-top (see §3); useful only together with a cooling path |
| Phase-change | Low-melt metal alloy pockets; paraffin | On-chip metal-PCM heat sinks extended a 0.6 s sprint 55 % and cut peak 16 °C (Penn/Michigan, https://acg.cis.upenn.edu/papers/semitherm14_pcm.pdf) | Soaks up short bursts, not steady heat | ~4 J per tower ≈ 0.08 s at 50 W over the limit: helps only sub-second spikes |
| Shapes | Pin fins (IBM: in-line circular pins best), egg-shaped micropillars (TSMC), leaf/vein branching channels (Microsoft/Corintis), thermal vias, vapor chamber | Sources above | Shape sets the 13–60 mm²K/W range used in the model | Shape matters as much as material |
| Radiation | — | σ(358⁴−313⁴) on the 141 mm² top = **0.055 W** even for a perfect black body | vs 164–430 W ceilings | **Negligible** (<0.04 %) at chip temperatures |
| Mud / dirt | — | Low conductivity, and ions/moisture corrode chips | — | Not usable in a chip |

#### 2. Model (extends §23.16, same 1-D ladder; ASSUMPTIONS flagged in the script)
- Same column (121 mm²), 40 °C coolant, 85 °C DRAM limit; S3/S5 reproduced exactly (164.4 / 200.9 W).
- ASSUMPTIONS: grease TIM 15 → liquid metal 4 mm²K/W; side foil ≈ 2 W/K total (range 1–3); top-die channels 13 mm²K/W (range 13–30); interlayer cavity 60 mm²K/W each incl. coolant heating (range 25–100), every 4 dies, 150 µm, 30 % silicon pins; GPU junction limit 105 °C; metal PCM ≈ 300 J/cm³ in a 100 µm pocket layer.
- Cross-check: interlayer option gives 431 W per tower; IBM's measured demo scaled to the same area and 45 K is ≈ 388 W. Consistent.

**Per-tower ceiling beside the GPU (W at 85 °C DRAM)**

| Option | Ceiling | vs S3 |
|---|---|---|
| S3 (current) | 164 | — |
| L1 liquid-metal TIM | 190 | +16 % |
| L2 graphite/diamond side foil | 252 | +53 % |
| L3 filled bond / pillars | 169 | +3 % |
| L4 channels etched in top die | 342 (215–342) | +108 % |
| L5 interlayer cavities every 4 dies | 431 (322–782) | +162 % |
| **C1 today: S3 + L1 + L2** | **278** | +69 % |
| **C2 near-term: S3 + L4 + L2** | **425** | +159 % |
| **C3 future: L4 + L5 + L3 + L2** | **658** | +300 % |

DRAM margin at full load (in-stack heat vs ceiling): Gen-1 P-Premium 17 % (C1) / 46 % (C2) / 65 % (C3); Gen-2 P-Premium 30 % / 55 % / 71 %. C1 alone matches the P1 lever set of §23.14 (277 W) using only parts that ship today.

#### 3. On top of the GPU
- No cooling layer (as §23.16): 0 W/mm² for P-Premium. **Still infeasible.**
- Insulator only (100 µm aerogel or air gap): **worse** — DRAM rises 106 K at 0.75 W/mm², because the tower loses its bottom path and the GPU sits at its limit.
- **A thin microfluidic "intercept" cooling die between GPU and tower** (TSMC/IBM/Bakir-style): tolerated GPU flux rises to **2.4 W/mm²** (S3 tower) and **3.0–4.7 W/mm²** (C2 tower), i.e. **3–6× the 0.75 W/mm² GB200 average**. At 0.75 W/mm², DRAM rises 16–23 K and the GPU 16–22 K. **So on-top becomes feasible in this model — but only with the intercept die.**
- Package if it works (Sec 23.16 optimistic fit of 12 top sites, P-Premium):

| Mix | TB/s | × 8×HBM4E | On-package W (no laser) | Laser W | Water at 10 K rise |
|---|---|---|---|---|---|
| Gen-1, 0 top + 8 around | 83 | 2.6× | 2,848 | 838 | 4.1 L/min |
| Gen-1, 4 top + 8 around | 124 | 3.9× | 3,772 | 1,258 | 5.4 L/min |
| Gen-1, 12 top + 8 around | 207 | 6.5× | 5,620 | 2,096 | 8.1 L/min |
| Gen-2, 4 top + 8 around | 470 | 14.7× | 3,583 | 4,847 | 5.1 L/min |
| Gen-2, 12 top + 8 around | 783 | 24.5× | 5,172 | 8,078 | 7.4 L/min |

Power, not heat removal, becomes the limit (rack power, laser supply).

#### 4. Prior art for combinations (quick check; not a legal opinion)
| Combination | Closest art (opened) | Risk |
|---|---|---|
| Cooling layer between processor and memory stacked on it | Bakir, tier-specific microfluidic cooling of 3D ICs (https://doi.org/10.1109/tcpmt.2013.2281605; https://bakirlab.gatech.edu/archives/2785); IBM interlayer (above); Micron US11915997B2; Microsoft US12219734B2 / US20230422435A1 (https://patents.google.com/patent/US20230422435A1/en) | **High** — broadly known |
| Optical data between layers so the gap can carry coolant | IBM US9748218B1, Emma (https://exa.ai/library/legal/patent/46ccdp0fftj): data exclusively optical, metal only power/ground, coolant in the gap | **High** — directly on point |
| Coolant channels that are also the light guides | Microsoft US20250284075A1 (final rejection mailed 5 Nov 2026, still prior art) (https://www.patents-review.com/a/20250284075-fluidic-channels-configured-photonic-waveguides-cooling.html) | **High** |
| PCM pockets in a chip stack | AMD US9331053B2 (https://patents.google.com/patent/US9331053B2/en) | **High** |
| Thermal isolation logic vs memory | Micron US11152333B2 (https://exa.ai/library/legal/patent/njy51bc56gd); Bakir air gap + thermal bridge (TCPMT 2014, doi 10.1109/tcpmt.2014.2364742, abstract not opened — fetch timed out) | **High** |
| **Narrow angles that may still be claimable (dependent claims):** (a) coolant/PCM control driven by the laser-gating / top-latch activity signal (predictive, not temperature-driven — IBM notes a 1.6 ms stack time constant needs predictive control; US 2026/0276921 claim 16 uses temperature); (b) per-layer-colour prism shaft crossing an interlayer cavity through a sealed transparent pillar, with the short/long split paths kept out of the fluid; (c) tower-on-GPU with intercept die where the tower's base switch die is moved off-stack (S3) so the intercept die carries only power | Nothing found for (a)–(c) as combinations; "not found" ≠ "does not exist" | **Medium**; value is as fallbacks tied to the elements, not stand-alone |

#### 5. Limits (honest)
- 1-D model: uniform flux, no hotspots (GPU hotspots reach 14–20 W/mm² per TSMC), no coolant heating along a channel except the lumped penalty, no pressure drop, pump, leak or clog model.
- Intercept die and interlayer cavities need sealed fluid ports, TSVs through pin fins (demonstrated by Bakir) and a light path across the gap; water absorption at the laser wavelength is not checked here (unverified; counsel/engineer to check, dielectric coolant may be needed).
- Side-foil gain depends on an edge contact resistance that is assumed, not measured.
- PCM numbers are order-of-magnitude.

#### 6. Source status
- **Opened in full or abstract this turn:** Microsoft feature (it also describes "cylindrical pins between the stacked chips" for 3D, another prior-art point for interlayer cooling), TSMC VLSI 2021 and ECTC 2024 abstracts, IBM ITherm 2010 and Zurich pages, Science BAs (Kang 2018), Penn/Michigan PCM paper, Bakir lab page (Thadesar & Bakir, IMAPS DPC 2013, doi 10.4071/2013DPC-wp36: title and citation only), US20230422435A1, US9331053B2, US9748218B1, US11152333B2, US20250284075A1.
- **Seen only through search-result excerpts (open before filing):** Panasonic PGS and NASBIS sheets, Element Six TM200, [REDACTED media A], PS5 liquid-metal TIM, SK hynix MR-MUF, helium HDD paper, nanotwinned Cu paper, Bakir TCPMT 2013/2014 (DOI pages returned 403 or timed out).


### 23.18 Reusing the heat, and an outside-the-box materials screen (engineering estimate)

**the question (16 Nov 2026, verbatim):** "."

*Everything below except the question and laser gating (§23.15, the idea) is an **implementation option**, not the conception. Patch-only text; the PDF and earlier files were not edited. Script `prism_heatreuse.py` (imports `prism_materials.py`), results `prism_heatreuse_results.json`, chart `fig20-heatreuse-materials.png`. Private; nothing uploaded or shared. Speeds are unchanged in every option below (all thermal/energy changes; gating keeps speed per §23.15).*

#### 1. Can the heat be turned back into power? (honest answer: very little at the chip)
Physics limit: the chip runs at most ~85 °C (DRAM) and the coolant is ~40 °C. Carnot limit = 45/358 = **12.6 %**; real Bi₂Te₃ thermoelectrics reach ~2 % for a 400→360 K source (https://pmc.ncbi.nlm.nih.gov/articles/PMC5453363/), and only about half the temperature difference actually crosses the legs (https://pmc.ncbi.nlm.nih.gov/articles/PMC5503391/). Record Bi₂Te₃ modules hit 8 % but need ΔT = 230 °C (https://pmc.ncbi.nlm.nih.gov/articles/PMC7369584/).

| Method | Where | Saved (% of a 13.25 kW Gen-2, 12-top + 8-around package incl. lasers) | Catch |
|---|---|---|---|
| Thermoelectric layer in the tower | in-chip | **0.24 %** (~1 W per tower) | It is a thermal blanket: tower cooling ceiling drops **21–56 %**. Net loss. |
| Thermoelectric on 60 °C return water | facility | 0.5–0.9 % | Cheap-ish but tiny |
| Recycle leftover laser light with laser-power PV cells (52.8 % at 1310 nm / 53.7 % at 1550 nm, https://www.mdpi.com/1996-1073/17/13/3299 and refs) | in-package | **0.9–2.3 %** (ASSUMPTION: 20–50 % of the 1.2 kW optical light is dumped) | Only light that would otherwise be wasted; heavy prior art (§4) |
| Thermophotovoltaic / heat radiation | in-chip | ~0.002 % | 85 °C glows almost nothing (0.055 W per tower) |
| Piezo / pyroelectric | in-chip | ~0 % | Needs vibration or temperature cycling; microwatts |
| Adsorption chiller on a hot (65–70 °C) GPU loop: zeolite/silica-gel, COP ~0.5–0.75, demonstrated on HPC (iDataCool, https://ar5iv.labs.arxiv.org/html/1309.4887; InvenSor/AQSOA zeolite, https://www.m-chemical.co.jp/en/news/mpi/201307010618.html) | facility | 0.9–1.7 % | Tower DRAM cannot sit on a 65 °C loop; GPU loop only |
| **Warm-water, chiller-free cooling** (≥45 °C loop, dry coolers) | facility | **0–27 % of facility power** (vs a PUE-1.5 chiller plant → PUE 1.1; ~0 if already at 1.1) (cooling 30–40 % of DC power: https://www.osti.gov/servlets/purl/3740567) | Needs hotter coolant → needs the §23.17 C1/C2 cooling (below) |
| **District heating** (Meta Odense ~45 MW to 12,000+ homes; Microsoft/Fortum Espoo up to 350 MW, ~75 % of waste heat reused: https://insidethedatacenter.com/articles/waste-heat-reuse/, https://www.fortum.com/en/media/2026/05/fortum-has-started-heat-production-two-large-data-centre-sites-finland) | city | 0 % of chip power; replaces heating fuel elsewhere | Needs a heat network + heat pumps |

**For comparison, real power cutters (same speed):**
- the laser gating (§23.15, Premium, bursty traffic): **−49–51 % package power at 10 % activity, −24–25 % at 50 %** (Gen-2; Gen-1 −23–25 % / ~12 %).
- Better lasers: wall-plug 15 → 25 % (ASSUMPTION, future parts) cuts ~24 % of this package (lasers are 61 % of it in Gen-2).
- These beat every heat-to-power idea by 10–100×.

**Coolant temperature the towers allow** (85 °C DRAM, 15 % margin): S3 only 11–33 °C (needs chilled water for Premium); **C1 (today) 41–55 °C; C2 (near-term) 56–65 °C.** So the §23.17 cooling upgrades are what unlock chiller-free, reusable warm water.

#### 2. Outside-the-box materials screen
Model test: each material used as the top heat-paste layer (50 µm, +2 mm²K/W contact; grease reference = 165 W). k = W/m·K.

| Material | k | Heat storage | Tower ceiling as paste | Verdict | Why |
|---|---|---|---|---|---|
| Down feathers / feathers / wool | 0.025 / 0.034 / 0.039 (https://www.engineeringtoolbox.com/thermal-conductivity-d_429.html) | — | 61–63 W | Not useful in chip; insulation only | Superb insulators; shed fibres, oils, moisture, burnable |
| Cork / wood / leather | 0.043 / 0.12 / 0.14 (same) | — | 63–73 W | Not useful | Insulators; outgas, absorb water, ions |
| Animal fats / paraffin waxes | ~0.2 | ~200 J/g, melt tunable 40–70 °C | 78 W | **Package/facility PCM only** | Too slow (low k), creep, oxidise; fats go rancid |
| Sheetrock (gypsum) | ~0.25 | 464 kJ/kg, but at 90–250 °C and it **releases steam** (https://journals.sagepub.com/doi/10.1177/0734904111433265) | 83 W | Not useful in chip | One-shot fire barrier, water vapour kills chips; stable only <40 °C |
| Crab/lobster shell powder (chitin + CaCO₃) | not found (no numeric value in sources); nacre ≈ 1 (https://www.cambridge.org/core/journals/journal-of-materials-research/article/abs/relationship-between-thermal-conductivity-and-structure-of-nacre-from-haliotis-fulgens/7AE27934E2C1235B4ED25929243B67A6) | — | ~122 W (as nacre) | Not useful in chip | Lower than today's paste; calcium/chloride ions and protein residue contaminate silicon; BN/AlN/silica fillers do the job better |
| Seashells / nacre / eggshell | ~1 (eggshell assumed similar, unverified) | — | 122 W | Not useful | Same as above; nacre's *brick-and-mortar shape* is useful and is already copied in BN/mica composites (https://pmc.ncbi.nlm.nih.gov/articles/PMC9268294/) |
| Bone / hydroxyapatite | not found numerically | — | — | Not useful | Ceramic insulator; phosphate/Ca contamination |
| Obsidian / volcanic glass | 0.96–1.06 (https://www.deschutesmeridian.com/IAOS/pdf/husien_2004.pdf, via search) | — | 122 W | Not useful in chip | It is basically glass (≈ fused silica, already the filler in mould compound); expanded obsidian/pumice/basalt wool = insulation |
| Spider silk | 349–416 claimed (https://web.me.iastate.edu/wang/2012_ADVMAT_spider.pdf) but **re-measured 1.2** (KU Leuven, https://lirias.kuleuven.be/handle/123456789/533341) | — | 128 W (at 1.2) | Not useful | Disputed; even at 416 W/mK, single 4 µm fibres can't be made into a chip layer |
| Mica | low cross-plane | — | — | Package insulator | Good electrical insulator, not a spreader |
| Sodium acetate trihydrate (hand-warmer salt) | ~0.5 | 264 J/g at 58 °C (https://backend.orbit.dtu.dk/ws/files/171629664/Englmair_et._al_APE_2018.pdf) | 100 W | **Facility/package heat store** | Corrosive salt, supercools; never inside the stack |
| [REDACTED media B] (sugar alcohol) | ~0.7 | 340 J/g at 118 °C (search result) | 110 W | Facility only | Melts above the DRAM limit; 70–100 °C sugar-alcohol blends exist (https://www.sciencedirect.com/science/article/abs/pii/S0927024816302215) |
| Zeolites / MOFs | — | adsorb water | — | **Facility (adsorption chillers) + "sweating" coatings** | MOF sweat coating cut a chip 7 °C (https://doi.org/10.1016/j.mtnano.2022.100198); hydrogel 5 °C (https://pmc.ncbi.nlm.nih.gov/articles/PMC11672180/) — consumer/edge devices, not sealed liquid-cooled packages |
| Ice / water tanks | — | 334 J/g (ice) | — | **Facility** | Fortum uses a 20,000 m³ / 800 MWh hot-water store |
| Gallium / [REDACTED media A] | 29 / 16.5 | Ga 80 J/g but melts 29.8 °C (always liquid here) | 187–191 W | **In package (TIM)** | Best "odd" material that works; must be sealed (attacks aluminium) |
| Natural diamond | up to ~2,200 (Science BAs paper cites diamond ~2,200) | — | 196 W | Package spreader | CVD diamond is cheaper, consistent, already in S3 |
| Biomass graphite / biochar | variable | — | — | Package (as graphite foil) | Only after high-temperature graphitisation, which turns it into PGS-like foil |
| Silica aerogel | 0.020 | — | 60 W | Package insulator | Cleanest insulator for shielding DRAM from laser/GPU heat |

**Top non-obvious engineered materials (all package/in-chip):** cubic BAs (1,000–1,300, lab), hBN (~390 in-plane, https://doi.org/10.3390/nano16020101), CVD diamond (>2,000), graphene/PGS foil (1,950 in-plane), bonded CNT arrays (0.3–3.5 mm²K/W contact, https://doi.org/10.2298/tsci180625289s), MXene films (50–200 in-plane, 1–5 cross-plane), vapour chambers, and the §23.17 microfluidic channels. As paste they all plateau at ~196 W because the rest of the top path then dominates; the big gains need the §23.17 shapes (channels, side foil).

**Bottom line on materials:** natural/animal/mineral materials are insulators (k ≈ 0.02–1.2) and contaminate silicon with ions, moisture or organics. Their *ideas* survive in engineered form: down → aerogel, shells/nacre → layered BN composites, fats/wax → sealed PCM, gypsum's water → zeolite/MOF sweating and adsorption chillers, obsidian → fused-silica filler (already used).

#### 3. Best combo (keeps speed, lowers power)
1. the laser gating (§23.15): −24–51 % package power on bursty traffic.
2. §23.17 C1 today → C2 near-term cooling, which lets the tower loop run at **41–60 °C** warm water.
3. Warm water → chiller-free dry coolers (up to ~27 % facility power vs a chiller plant) and heat sold to district heating where a network exists.
4. Optional: split loops — GPU on a hotter 65–70 °C loop feeding an adsorption chiller (+0.9–1.7 %); towers on the 40–60 °C loop.
5. Optional: laser-light recycling PV (+0.9–2.3 %), and better lasers (~−24 %).
Not recommended: thermoelectric layers inside the tower (lose 21–56 % cooling to gain ~0.2 %).

#### 4. Prior art (quick, not a legal opinion)
- Hot-water cooling + adsorption chillers on HPC: iDataCool (2013) — **high risk**, known.
- Data-centre heat to district heating: widespread practice — not patentable.
- Recovering unused light with photovoltaic detectors: US20130202292A1 "Power recapture in an optical communications system" (https://patents.google.com/patent/US20130202292A1/en) and US11509260 "Reclamation of energy leaking from waveguides" (via exa.ai, search excerpt) — **high risk**.
- PCM in stacks, insulation, microfluidics: see §23.17 (high risk).
- **Possible narrow angle (medium risk, nothing found yet):** using the gating/top-latch activity signal to *set the coolant temperature and loop split* ahead of time (raise the loop temperature when gating keeps towers cool, to maximise reusable heat), as a dependent claim. Not searched deeply; counsel to check.

#### 5. Limits
- Same 1-D model as §§23.16–23.17; ceilings scale linearly with coolant temperature.
- Package figure (13.25 kW) uses Sec 23.17 optimistic 12-top fit; gating %s are from the per-tower §23.15 tables, not re-run for this package.
- Facility savings depend entirely on the site's starting PUE, climate and whether a heat network exists.
- Several material values came from search excerpts only (engineering toolbox, obsidian, [REDACTED media B], MXene, CNT, US11509260); crab-shell, eggshell and hydroxyapatite conductivities were not found numerically.


### 23.19 Package lineup: Value / Middle / Best-in-slot × Commercial < Military < Private (engineering estimate)

**the request (16 Nov 2026, verbatim):** " 🙏 😀"

*Built on the inventions (0/1 short/long prism split, top latching storage, per-layer colour, hybrid shaft-to-edge route, laser gating). The tower counts, cooling stacks, materials, laser parts and the level definitions are **implementation options**, not the conception. Patch-only text; PDF and earlier files not edited. Script `prism_lineup.py` (reuses `verification/maxw.py` link + heat model, `verification/gating.py`, `prism_materials.py`). Data `prism_lineup.json`. Chart `fig21-lineup.png`. Private; nothing uploaded or shared. Military is kept general and belongs in the separate application.*

#### Level definitions
- **Value ("fastest for cheapest")** — buildable soonest, parts that ship today: C1 cooling, 8 towers around (B200-class package), none on top, standard lasers (15 % wall-plug), the gating on.
- **Middle** — near-term: up to C2 cooling (microchannels etched in the top die), 12 towers around (TSMC 5.5-reticle CoWoS, in production), none on top.
- **Best-in-slot** — research: up to C3 cooling (adds interlayer cavities), 12 around **plus towers on top** over a thin microfluidic cooling die (§23.17): C 4, M 8, P 12 on top; future lasers at 25 % wall-plug (ASSUMPTION).
- **Width rule:** Private = widest width that keeps ≥15 % DRAM margin, a feasible optical link and an edge pitch no tighter than the tightest already in the headline family (69.4 µm); Military = P − 512 bits; Commercial = P − 1,024 bits. Rates stay C 16 / M 17 / P 18 Gb/s. **Private always gets its level's best cooling**; C and M get the cheapest cooling on that level that still keeps ≥15 %.
- Cooling key: C1 = S3 + liquid-metal TIM + graphite/diamond side foil (shipping parts); C2 = S3 + microchannels in top die + side foil; C3 = C2 + interlayer pin-fin cavities + filled bonds.

#### Gen-1 (today's DRAM, 2.72 pJ/bit; GPU 1,000 W)
| Level | Line | Bits @ Gb/s | Cooling | Towers top+around | TB/s | × 8×HBM4E | Margin beside / on top | Pkg W no laser | Laser W | Pkg W with laser | Gated 10 % / 50 % | Max coolant °C | Build | Cost tier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Value | Commercial | 3,584 @ 16 | C1 | 0+8 | 57.4 | 1.8× | 42.4 % / — | 2,305 | 666 | 2,970 | 2,488 / 2,731 | 54.5 | today | low (lowest in level) |
| Value | Military | 4,096 @ 17 | C1 | 0+8 | 69.6 | 2.2× | 30.2 % / — | 2,582 | 753 | 3,334 | 2,789 / 3,064 | 48.0 | today | low |
| Value | Private | 4,608 @ 18 | C1 | 0+8 | 83.0 | 2.6× | 16.9 % / — | 2,881 | 845 | 3,726 | 3,113 / 3,422 | 41.0 | today | low (highest in level) |
| Middle | Commercial | 6,144 @ 16 | C2 | 0+12 | 147.5 | 4.6× | 35.6 % / — | 4,353 | 1,687 | 6,040 | 4,817 / 5,434 | 50.9 | near-term | medium (lowest in level) |
| Middle | Military | 6,656 @ 17 | C2 | 0+12 | 169.7 | 5.3× | 25.9 % / — | 4,856 | 1,878 | 6,734 | 5,372 / 6,059 | 45.8 | near-term | medium |
| Middle | Private | 7,168 @ 18 | C2 | 0+12 | 193.6 | 6.0× | 15.7 % / — | 5,390 | 1,955 | 7,344 | 5,927 / 6,642 | 40.4 | near-term | medium (highest in level) |
| Best | Commercial | 9,728 @ 16 | C3 | 4+12 | 311.4 | 9.7× | 34.0 % / 54.7 % | 8,078 | 2,146 | 10,224 | 8,669 / 9,453 | 50.0 | research | high (lowest in level) |
| Best | Military | 10,240 @ 17 | C3 | 8+12 | 435.2 | 13.6× | 26.2 % / 49.4 % | 10,886 | 2,880 | 13,766 | 11,678 / 12,731 | 45.9 | research | high |
| Best | Private | 10,752 @ 18 | C3 | 12+12 | 580.6 | 18.1× | 18.1 % / 43.8 % | 14,169 | 3,571 | 17,740 | 15,151 / 16,457 | 41.6 | research | high (highest in level) |

#### Gen-2 (2035 roadmap DRAM; GPU 1,200 W ASSUMPTION)
| Level | Line | Bits @ Gb/s | Cooling | Towers top+around | TB/s | × 8×HBM4E | Margin beside / on top | Pkg W no laser | Laser W | Pkg W with laser | Gated 10 % / 50 % | Max coolant °C | Build | Cost tier |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Value | Commercial | 16,384 @ 16 | C1 | 0+8 | 262.2 | 8.2× | 39.8 % / — | 2,650 | 3,058 | 5,709 | 3,492 / 4,610 | 53.1 | today | low (lowest in level) |
| Value | Military | 16,896 @ 17 | C1 | 0+8 | 287.2 | 9.0× | 34.5 % / — | 2,779 | 3,106 | 5,885 | 3,634 / 4,769 | 50.3 | today | low |
| Value | Private | 17,408 @ 18 | C1 | 0+8 | 313.4 | 9.8× | 29.0 % / — | 2,914 | 3,190 | 6,104 | 3,791 / 4,957 | 47.4 | today | low (highest in level) |
| Middle | Commercial | 16,384 @ 16 | C1 | 0+12 | 393.2 | 12.3× | 39.9 % / — | 3,374 | 4,548 | 7,922 | 4,626 / 6,288 | 53.2 | near-term | medium (lowest in level) |
| Middle | Military | 16,896 @ 17 | C1 | 0+12 | 430.8 | 13.5× | 34.5 % / — | 3,569 | 4,672 | 8,240 | 4,854 / 6,562 | 50.3 | near-term | medium |
| Middle | Private | 17,408 @ 18 | C2 | 0+12 | 470.0 | 14.7× | 53.7 % / — | 3,772 | 4,837 | 8,609 | 5,102 / 6,870 | 60.5 | near-term | medium (highest in level) |
| Best | Commercial | 16,384 @ 16 | C2 | 4+12 | 524.3 | 16.4× | 60.8 % / 75.4 % | 4,099 | 3,616 | 7,715 | 5,094 / 6,416 | 64.3 | research | high (lowest in level) |
| Best | Military | 16,896 @ 17 | C2 | 8+12 | 718.0 | 22.4× | 57.2 % / 73.1 % | 5,156 | 4,814 | 9,970 | 6,480 / 8,240 | 62.4 | research | high |
| Best | Private | 17,408 @ 18 | C3 | 12+12 | 940.1 | 29.4× | 69.9 % / 79.4 % | 6,348 | 5,873 | 12,221 | 7,964 / 10,110 | 69.0 | research | high (highest in level) |

"Build" for Gen-2 refers to the cooling and package parts only; Gen-2 itself depends on the 2035 DRAM roadmap.

Gen-2 widths are capped by the edge-pitch rule, not heat: Military's 20 % spare lanes make its pitch the tightest (69.4 µm), so Gen-2 bits stay at the headline Premium widths (C 16,384 / M 16,896 / P 17,408). Levels differ by tower count, cooling and laser, not bits.


#### Checks (all PASS)
- C < M < P on bits and package TB/s at every level, both generations; Value < Middle < Best for every line.
- Every model ≥15 % DRAM margin beside the GPU, and ≥15 % on top over the cooling die (no hotspots modelled); every optical link feasible at the 6.0 dB budget; every edge pitch ≥ 69.4 µm.
- `prism_check.py`: PASS (24-model headline family unchanged) with the 3 known PDF warnings.

#### Key tradeoffs
- **Value already beats the competition** (Gen-1 P 83 TB/s = 2.6× 8×HBM4E) using only shipping parts. **It also runs Gen-1 P-Premium (4,608 bits) on C1 instead of the research-tier P1 cooling** the headline family needed.
- **Middle** roughly doubles to triples TB/s (12 sites, wider towers) at about 2× the power.
- **Best** gives the most TB/s and the most TB/s per kW (Gen-1 P 35 vs Value 24 TB/s per kW gated at 50 %; Gen-2 93 vs 63), because the GPU's fixed power is shared over more towers. But package power reaches about 9–18 kW with lasers, beyond today's rack/package power delivery; it needs the research cooling die and is high-cost/high-risk.
- Gating (project) saves most on Gen-2, where lasers are about half the package power.
- Higher cooling tiers also allow warmer coolant (up to ~69 °C in Gen-2 Best P), which helps the §23.18 heat-reuse/chiller-free options.
- Cost tiers are relative only (low/medium/high), driven by package size, tower count and cooling tier. No dollar figures, because none are sourced.

#### Limits
- 1-D thermal model, uniform flux, no hotspots; on-top margins assume the §23.17 cooling die (13 mm²K/W) works as modelled.
- Package power figures exceed shipping package budgets in Middle and Best; power delivery is not modelled.
- Gen-2 GPU power, 25 % laser wall-plug, cooling-die and side-foil numbers are ASSUMPTIONS.
- Gated figures use the §23.15 bursty-traffic model; random traffic saves ~0–2 %.
- Military rows are general (rate, spares as already in §23.14-M); no further detail.


### 23.20 v2/v3 upgrades: peak ceilings, power supply, 64 colours, claim groups (engineering estimate)

*Implementation options on top of the conception, not the conception. Requested by project on 16 Nov 2026, verbatim: ".?" and: "Implement all upgrades changes fixes everything." Files: `lawyer-package/v2/`, `lawyer-package/v3/` (scripts `sims/lineup_v3.py`, `sims/power_sensitivity.py`, `sims/xt64.py`; all checks pass). Nothing filed, sent or paid.*

#### 1. Is the heat and power OK?
Yes, at the tower level:
- All lineup rows keep at least 15 % thermal margin beside the GPU and on top of it, with every optical link feasible.
- The real limit is **package and rack power and cooling** (3–33 kW).
- Towers on top cover about 91 % of the GPU, so they need a **graded cooling die** of 3 mm²K/W or less over hotspots of 14–20 W/mm² (2-D finite-difference model).
- Lasers are 46–55 % of Gen-2 package power in §23.19, which makes them the biggest power lever.

#### 2. Upgrades adopted (by level)
- **Value:**
  - 2 edge rows of lanes;
  - AR coatings plus sealed glass optical pillars through the coolant (−1.5 dB);
  - 20 % efficient lasers.
- **Middle:**
  - 64 comb-locked colours at 100 GHz with flat-top/AWG demux;
  - 2 rows;
  - −3 dB loss;
  - 25 % efficient lasers;
  - Gen-2 lanes at 22/23/25 Gb/s NRZ (latch ≤3.6 fF, or an amplifier).
- **Best:** Middle, plus:
  - interlayer coolant cavities every 2 dies;
  - on-top towers over the graded cooling die.
- **Gen-1 keeps 16/17/18 Gb/s.** It is heat-bound, so faster lanes would not add speed; they only cut power.

#### 3. Results
**Table 23.20-A. v3 lineup at the SAME package power as the §23.19 lineup (headline).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.64 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.3 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.83 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 10,752 / 16 / 344 (10.8×) / 9.94 kW / 50.2 % (63.6 %) | 11,264 / 17 / 479 (15.0×) / 13.37 kW / 44.6 % (59.5 %) | 11,776 / 18 / 636 (19.9×) / 17.26 kW / 38.7 % (55.2 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.88 kW / 28.5 % | 20,480 / 17 / 348 (10.9×) / 5.07 kW / 22.3 % | 20,992 / 18 / 378 (11.8×) / 5.27 kW / 15.9 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.3 kW / 29.5 % | 23,040 / 23 / 795 (24.8×) / 7.66 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.17 kW / 16.5 % | 470 |
| Gen-2 | Best | 17,408 / 22 / 766 (23.9×) / 7.49 kW / 75.7 % (82.3 %) | 17,920 / 23 / 1,030 (32.2×) / 9.54 kW / 73.9 % (81.0 %) | 18,432 / 25 / 1,382 (43.2×) / 12.11 kW / 70.9 % (78.8 %) | 940 |

**Table 23.20-B. v3 lineup uncapped (needs more package power / cooling).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.65 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.2 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.84 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 14,848 / 16 / 475 (14.8×) / 13.4 kW / 31.2 % (49.7 %) | 15,360 / 17 / 653 (20.4×) / 17.81 kW / 24.4 % (44.7 %) | 15,872 / 18 / 857 (26.8×) / 22.9 kW / 17.4 % (39.6 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.9 kW / 28.4 % | 20,480 / 17 / 348 (10.9×) / 5.14 kW / 22.2 % | 20,992 / 18 / 378 (11.8×) / 5.3 kW / 15.8 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.32 kW / 29.4 % | 23,040 / 23 / 795 (24.8×) / 7.68 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.2 kW / 16.4 % | 470 |
| Gen-2 | Best | 52,736 / 22 / 2,320 (72.5×) / 20.25 kW / 26.4 % (46.4 %) | 53,248 / 23 / 3,062 (95.7×) / 26.07 kW / 22.4 % (43.5 %) | 53,760 / 25 / 4,032 (126.0×) / 33.33 kW / 15.1 % (38.0 %) | 940 |

**Table 23.20-C. More package power → more speed (Private, v3 upgrades).** Package TB/s at each package power limit.

| Model | 4 kW | 6 kW | 8 kW | 10 kW | 12 kW | 15 kW | 20 kW | 25 kW | 35 kW |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Middle Private | 111 | **194** | **194** | **194** | **194** | **194** | **194** | **194** | **194** |
| Gen-1 Best Private | 111 | 193 | 249 | 332 | 415 | 525 | 719 | **857** | **857** |
| Gen-2 Middle Private | 346 | 595 | 845 | **883** | **883** | **883** | **883** | **883** | **883** |
| Gen-2 Best Private | 346 | 576 | 845 | 1,075 | 1,344 | 1,728 | 2,342 | 3,034 | **4,032** |

Bold = no longer limited by package power (tower heat / link / lane pitch takes over).

**Table 23.20-D. 64-colour crosstalk (sims/xt64.py).** Penalty median / p95 dB, fraction of closed eyes.

| Case | median | p95 | closed |
|---|---|---|---|
| repro 32λ@200GHz 106 GBd (sim_results: 0.80 / 2.58) | 0.82 | 2.03 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.66 | 99.0 | 0.18 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.515 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.17 | 0.39 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 9.29 | 14.19 | 0.01 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.68 | 99.0 | 0.155 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.59 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.26 | 0.53 | 0.0 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 10.45 | 15.62 | 0.025 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 5.2 | 99.0 | 0.45 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.82 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 1.01 | 2.17 | 0.0 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 99.0 | 99.0 | 0.93 |
| 64λ@100GHz 25 GBd comb-locked AWG, UNLOCKED filter (20 K drift) | 0.94 | 3.06 | 0.0 |
#### 4. Does a better power supply help?
Yes, for the Best models. Gen-2 Best gains about 120 TB/s per extra kW of package power, up to about 35 kW (Table 23.20-C). Gen-1 Value/Middle and Gen-2 Middle stop gaining at about 3–10 kW, where tower heat takes over.

#### 5. Options checked and not adopted
- **Gas lasers (HeNe, CO₂) and thermal or heat-driven light sources:** they cannot switch at Gb/s and are inefficient.
- **MicroLED/LED "pure light":** about 3.5 Gb/s per lane, absorbed by silicon, and covered by Avicena WO2025207532A1 (pending).
- **Photovoltaic charging of the top die:** at most about 8 % of its load, and about 10 % end-to-end efficient. The signal light already charges the latch node. The only useful version is light holding the latch while gated dark.
- **PAM4:** 3× the light for 2× the bits.
- **Round or hex towers:** less edge for lanes. Rectangles up to 4:1 give more edge.
- **Wafer-to-wafer stacking:** low yield without known-good dies.

#### 6. Claim groups for divisionals and licensing (draft for counsel)
| Group | Claims | Licensing field |
|---|---|---|
| A | Value-dependent path selector (prism, TFLN or polarization) | Photonics |
| B | Latch-coordinated gating method | Memory / controller |
| C | Cooling layer with sealed optical pillar and graded resistance | Thermal / packaging |
| D | Optical memory tower (2,048–65,536 bits; locked comb colours) | DRAM makers |
| E | Package with headroom-driven lane/rate/cooling control | GPU makers |

Each group has its own independent claim. The hardened variant stays in a separate general outline. Details: `lawyer-package/v3/01-CLAIMS-v3.md`. New patent-style figures: v3 FIG. 1–11, including the polarization selector (FIG. 10) and the comb-to-tower feed (FIG. 11).

#### 7. Corrections made in this update
- **§23.14-A:** the S5 Military 3,584 margin is 15.5 % (computed), not 15.6 %. The S3 ceiling is ≈164 W today and ≈165 W in 2035 rows.
- **§23.10 / §23.11 risk lists:** the sentence "None is feasible at today's DRAM energy" was superseded by §§23.11–23.14, which list a feasible Gen-1 family.


---

## 24. Fields of use (already described; no new features)

Added 17 November 2026, America/Los_Angeles (PT), from uses already in this written concept and in claims draft v6. This section names those uses for clarity only. It does not add new parts, methods, or performance numbers. Uses that are not already supported, or that raise export-control or nuclear questions, are held for counsel and are not listed here. Nuclear subject matter is not part of the chip provisional.

The apparatus, methods, and packages already described may be used in:

1. Rack and tray computing sites, including computer rooms and data-center halls of the kind already described (trays, racks, and rack coolant-distribution units).
2. Processor packages with stacked optical memory, including AI accelerator and GPU-and-stacked-memory packages of the kind already described.
3. High-performance, AI-lab, and supercomputer-style computing of the kind already described.
4. Laptop computing packages of the kind already described.
5. Workstation computing packages of the kind already described.
6. Edge computing packages, including the reduced-stack edge embodiment already described.
7. Computing packages in a vacuum or space-facing enclosure already described.
8. Computing packages in a sealed pod for underwater use already described.
9. Computing packages in a sealed pod for underground use already described.
10. Computing packages in a temperate, desert, cold, high-altitude, or tropical climate enclosure already described.
11. Optical connection between processors, or between dies, in a computing package already described.

### 24.1 Application of already-described packages (implementation text only; no new mechanisms)

Added 17 November 2026, America/Los_Angeles, after project asked that the previously held uses be written from the existing features, and that they stay the. Updated the same day, after noted: “.” Updated again the same day, after the 2:03– words were applied. Updated again about 2:23– the same day for quantum-system uses, the optical CPU package finding and package v2, and generic sourcing-region support: Commercial and Private (C and P) lines for drones, aircraft, ships, and vehicles on the chip draft; Military versions stay held for counsel. The following are applications of the apparatus, methods, and packages the owner already described in this written concept and in claims draft v6. They do not add new parts, methods, or performance numbers. Each item is tagged with the words (date and quote or choice) and the existing features used. Anything that would need a new idea, not just a joining of the pieces, is not in this section; it is listed as a numbered choice in `fresh-sim-2026-11-16/CHOICES-2026-11-17.md` (Choices 3 and 4 are resolved by the 2:03– words and are no longer open). A named defense or military field of use remains held for counsel. Nuclear subject matter is not part of this provisional.

12. **Phones and other handhelds.** A reduced-stack computing package already described (1, 2, or 4 memory towers, as a laptop, workstation, or edge embodiment) may be used in a handheld phone or similar small device. For size and power, the already-described data width may be as low as a single optical lane, or a named low width (including 1 to 64 bits, or 300, 800, or 1,080 bits). Hold-until-change storage and latch-coordinated laser gating already described keep the light source in a reduced-emission state while a held value is unchanged, which helps a battery-powered handheld. Cooling is at the package or base already described, including a pump driven by heat plus electrical power, and including electrical power saved by gating; a rack coolant-distribution unit is not required in a handheld. No new phone radio, battery chemistry, or housing is added.
*Source:* field named under the 1:52– 17 Nov 2026 typing permission and written at the request (“… Keep all mine”); reduced-stack 1/2/4-tower laptop, workstation, or edge package already described (claim 59; the 3:43– 17 Nov 2026 smaller stacks / fewer towers); width down to a single optical lane or named low widths (claims 48–52; the 9:48– 17 Nov 2026 “” and “”); hold-until-change storage and latch-coordinated laser gating already described (the 12:16– 13 Nov 2026 pulsed / change-only laser with the top storage); package or base pump driven by heat plus electrical power, including power saved by gating (the 17 Nov 2026 “”; claims 159–161, 167–168).

13. **On-board computers for vehicles and self-driving (Commercial and Private lines).** A computing package already described, including the Commercial and Private lines of the already-described family, may be installed in a vehicle computer, including in a temperate, desert, cold, or tropical climate enclosure already described, with cooling matched to that climate. Optical links between processors or dies in a package, hold-until-change storage, and latch-coordinated laser gating already described reduce activity when held data is unchanged, which helps a limited vehicle power budget. A hybrid heat-plus-electrical pump may sit at the package, base, or tray already described, and an electrical hold-up store at a tray may be charged or dispatched from the activity signal already described. This is a use of the chip package. It does not add vehicle sensors, steering, or driving methods, and it does not expand the separate service-and-care vehicle draft (PPA-1). Military or defense versions of this use stay held for counsel.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; the 17 Nov 2026 “?” and “” (Commercial and Private lines for vehicles; Military held); also the 16 Nov 2026 “[card@1609]” (this item is the civilian vehicle-computer application, not a named defense field); climate enclosures already described (claim 84; the 16 Nov 2026 place-and-climate optimization); optical links, gating, hybrid pump, and activity-signal hold-up already described (claims 85, 89, 159–161, 167–168); Commercial and Private lines already described in Section 23.19 and FIG. 26.

14. **Telecom offices, radio base stations, and network switches.** A tray or rack computing package already described, or a smaller edge or reduced-stack package already described, may be used as the computing or memory package in a telecom office, a radio base station, or a network switch. Optical links between processors or dies, and data widths from a single optical lane up through the wider families already named, may be used as already described. Cooling may use a package, base, tray, or rack coolant-distribution pump already described, including a pump driven by heat plus electrical power and by power saved by gating. Climate enclosures already described may be used at an outdoor or shelter site. No new radio circuit, optical-transport protocol, or switch fabric is added.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; rack, tray, and rack coolant-distribution already described (the 16 Nov 2026 “Yes all 4 including rack”); optical links, width ladder, hybrid pump, and climate enclosures already described (claims 48–52, 84, 159–161, 167–168).

15. **Medical imaging machines and other medical devices (as the computer or memory inside them).** A workstation, edge, or reduced-stack computing package already described may be used as the computer or memory inside an imaging system or other medical device. Hold-until-change storage, laser gating, optical memory paths, and package or base cooling already described apply as already written, including gating that saves power while a value is held. This is an application of the existing package. It does not add a scanner, a sensor, a treatment method, or a medical claim.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; workstation, edge, or reduced-stack package, gating, optical memory, and package or base cooling already described (claims 59, 48–52, 159–161).

16. **Factory robots and industrial controllers.** An edge or reduced-stack package already described, or a tray or rack package already described, may be used as the computer or memory in a factory robot or an industrial controller. Climate enclosures already described may be matched to a hot, cold, or other work-site climate. Hold-until-change storage and laser gating already described reduce activity when held data is unchanged. Flood-gate or gravity-driven setup, cooling-valve, shielding, or environmental adaptation already described may be used in those settings as already written. No new robot arm, motion method, or factory process is added.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; packages, climate enclosures, and gating already described; flood-gate uses applied as the owner directed 17 Nov 2026 (“.”; claims 162–163).

17. **Aircraft and avionics computers (Commercial and Private lines).** A computing package already described, including the Commercial and Private lines of the already-described family, may be used in an aircraft or avionics computer, including in a high-altitude climate enclosure already described, with cooling matched to that climate, or in a dry-gas or vented equipment case already described. A reduced-stack or edge package, a single optical lane or other already-named low width, hold-until-change storage, and laser gating already described help a limited aircraft power and cooling budget. A package or base pump driven by heat plus electrical power, including power saved by gating, may be used as already described. This is an application of existing enclosure and package features. It does not add a new avionics system. Military or defense versions of this use stay held for counsel.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; the 17 Nov 2026 “?” and “” (Commercial and Private lines for aircraft; Military held); also the 16 Nov 2026 “airborne” use (no named platforms or weapons); high-altitude climate enclosure and dry-gas or vented case already described (claims 84 and 82; the 16 Nov 2026 vented cooling case, and 16 Nov 2026 climates including high altitude); reduced-stack, low width, gating, and hybrid pump already described (claims 59, 48–52, 159–161); Commercial and Private lines already described in Section 23.19 and FIG. 26.

18. **Scientific instruments.** A workstation, edge, or high-performance / AI-lab / supercomputer-style computing package already described may be used as the computer or memory in a scientific instrument. Optical links, hold-until-change storage, laser gating, and package, base, tray, or rack cooling already described apply as already written. No new measurement method or instrument optic is added.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; packages, optical links, gating, and cooling already described.

19. **Wearables and AR / VR headsets.** The smallest already-described form may be used: a reduced-stack edge package (1, 2, or 4 memory towers), with a data width as low as a single optical lane or a named low width (including 1 to 64 bits, or 300, 800, or 1,080 bits). Hold-until-change storage and latch-coordinated laser gating already described keep emission reduced while a held value is unchanged, which helps a battery-powered wearable. Cooling is at the package or base already described, including a pump driven by heat plus electrical power, and including electrical power saved by gating; a rack coolant-distribution unit is not required. No new display, headset optic, or strap is added.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests; same existing reduced-stack, single-lane / low-width, gating, and package-level pump features as item 12 (claims 59, 48–52, 159–161; the 3:43–3:46 AM, 9:48–10:04 AM, 12:16–12:19 AM 13 Nov, and 12:13 PM 17 Nov words cited there).

20. **Hospital computers and imaging-suite computers.** A workstation, edge, or rack computing package already described may be used as the computer or memory in a hospital or imaging-suite system, with cooling, climate enclosures, optical links, hold-until-change storage, and laser gating already described. This is a use of the chip package. It does not add a hospital building or a new medical scanner. The separate care-vehicle uses already described in PPA-1 (emergency-care, disaster or mass-gathering support, remote-area clinic, and patient-transfer vehicles) stay in that draft and are not expanded here into a fixed hospital.
*Source:* field named under the 1:52–1:54 and 17 Nov 2026 requests, applied to the chip package only; packages, cooling, climate, optical links, and gating already described. PPA-1 is not expanded (that draft is a vehicle; a fixed hospital building would be new matter, not a joining of the existing PPA-1 features).

21. **Power sources already named for laptop, workstation, and edge packages.** The already-described reduced-stack laptop, workstation, or edge package may be powered from a normal home or office electrical outlet, a dryer outlet, a USB power connection, or a barrel or similar power jack of the kind already used on laptops. This is a power-source application of the existing package. It does not add a new power-supply circuit or a new battery chemistry.
*Source:* project, 17 Nov 2026: “.” Combined with the already-described reduced-stack laptop, workstation, and edge packages (claim 59; the 3:09– 17 Nov 2026 workstation and laptop directions). “Dyer” is recorded as the word for a dryer outlet.

22. **Civilian drones and unmanned aerial vehicles (Commercial and Private lines).** A reduced-stack or edge computing package already described, including the Commercial and Private lines of the already-described family, may be used as the computer or memory in a civilian drone or unmanned aerial vehicle. A high-altitude or other climate enclosure already described, or a dry-gas or vented equipment case already described, may be used. For size and power, the already-described data width may be as low as a single optical lane or a named low width (including 1 to 64 bits, or 300, 800, or 1,080 bits). Hold-until-change storage and latch-coordinated laser gating already described keep emission reduced while a held value is unchanged, which helps a limited power or battery budget. Cooling is at the package or base already described, including a pump driven by heat plus electrical power, and including electrical power saved by gating; a rack coolant-distribution unit is not required in a small drone. This is a use of the chip package. It does not add a new airframe, flight-control method, payload, or weapon. Military or defense versions of this use stay held for counsel.
*Source:* project, 17 Nov 2026: “?” and: “.” Those words ask for Commercial and Private lines for drones on the chip draft. Also the 16 Nov 2026 “unmanned” use, applied here only as a civilian chip-package use, with no named platforms or weapons. Existing features: reduced-stack or edge package (claim 59); width ladder including a single optical lane (claims 48–52); high-altitude or climate enclosure and dry-gas or vented case (claims 84 and 82); hold-until-change storage and laser gating, and a package or base hybrid pump (claims 159–161, 167–168); Commercial and Private lines already described in Section 23.19 and FIG. 26.

23. **Civilian ships and other marine computers (Commercial and Private lines).** A computing package already described, including the Commercial and Private lines of the already-described family, may be used as the computer or memory in a civilian ship or other marine vessel, including in a temperate, desert, cold, tropical, or other climate enclosure already described, or in a dry-gas, vented, or sealed equipment case already described. A reduced-stack, edge, tray, or rack package already described may be used as the size of the install requires. Hold-until-change storage, laser gating, optical links, and a package, base, tray, or rack pump already described, including a pump driven by heat plus electrical power and by power saved by gating, apply as already written. Flood-gate or gravity-driven setup, cooling-valve, shielding, or environmental adaptation already described may be used in those marine settings as already written. This is a use of the chip package. It does not add a new hull, navigation method, or weapon. Military or defense versions of this use stay held for counsel.
*Source:* project, 17 Nov 2026: “?” and: “.” Those words ask for Commercial and Private lines for ships on the chip draft. Also the 16 Nov 2026 “shipboard” use, applied here only as a civilian chip-package use, with no named platforms or weapons. Existing features: climate, dry-gas or vented, and sealed enclosures already described (claims 82–84); packages, optical links, gating, and hybrid pump already described (claims 59, 159–161, 167–168); flood-gate environmental uses already described (claims 162–163); Commercial and Private lines already described in Section 23.19 and FIG. 26.

24. **Quantum-computer control racks and other quantum-system computers (application of already-described packages only).** A tray, rack, workstation, edge, or reduced-stack computing package already described may be used as the classical computer, controller, memory, or optical-link package in a quantum-computer control rack or in another quantum system. Hold-until-change storage, latch-coordinated laser gating, optical links between processors or dies, a hybrid heat-plus-electrical pump, activity-signal thermal or electrical hold-up, and climate, vented, dry-gas, sealed, or vacuum enclosures already described apply as already written. The already-described option of cryogenic operation of the optical path, the latches, or the stack (Section 11.4) may be used when that package sits next to a cold quantum system; this is an application of that already-described option, not a new cryogenic or quantum-control mechanism, and it does not claim cryogenic photonics in general. Commercial and Private lines of the already-described family may be used. Military or defense versions stay held for counsel. This is a use of the chip package. It does not add a qubit, a quantum gate, an error-correction method, or a dilution-refrigerator design.
*Source:* project, 17 Nov 2026: “Add quantum computer control racks as a use.”: “.” Existing features only: packages and optical links (claims 14, 59); hold-until-change storage and laser gating (claims 1–6); activity-signal control (claims 7–9, 85, 89); hybrid pump and later cooling (claims 159–161, 167–168); enclosures including vacuum and climate (claims 81–84); cryogenic-operation option already in Section 11.4; Commercial and Private lines in Section 23.19 and FIG. 26.

## 25. Manufacturing method concepts (teaching level only; recipes stay trade secrets)

Added 17 November 2026, America/Los_Angeles, because the five factory method concepts were already in claims 96–100 and in FIG. 25 and FIG. 30, and project’s 1:21– trade-secret split said those method concepts go in the patent, while recipes, settings, cutoffs, suppliers, cost models, and the US-only line stay NDA trade secrets. This section teaches the method ideas at the arrangement level already claimed. It does not add a sixth method, and it does not disclose secret recipes or the US-only line.

The following method concepts, already described and claimed, are part of this written description:

1. Testing a tile by counting or reading a hold-until-change storage element on the tile, and sorting the tile as a known-good tile before bonding the tile into the memory tower (claim 96; FIG. 25).
2. Using the first optical path and the second optical path as an optical loopback at test or calibration (claim 97; FIG. 25).
3. Feeding an activity signal from a storage element forward to a thermal control of a test or burn-in apparatus (claim 98; FIG. 25).
4. Replacing a memory tower by optically uncoupling the memory tower from a base and optically coupling a replacement memory tower to the base, without requiring a soldered electrical data connection through the stacked memory dies (claim 99; FIG. 30).
5. Forming a ceramic carrier with a coolant passage, a vent channel, or both, described at the arrangement level and not by a production tooling dimension (claim 100; FIG. 30).

Exact vectors, yield cut-offs, tool set-points, supplier lists, cost models, and US-only factory-line know-how stay out of this description, as already recorded in `TRADE-SECRET-vs-PATENT.md`. Counsel makes the final cut of what is patented and what stays secret.

## 26. Optical CPU package, and an improved package (not a new processor core)

Added 17 November 2026, about 2:23–, America/Los_Angeles, after project said “I did a cpu already I thought,” asked to “,” and said to “.”

**Finding (search of the transcripts, idea log, word dumps, reports, and drafts).** No CPU core, instruction set, arithmetic unit, or pipeline designed by project was found in the files. What exists is Use 8 in `improve-list/MASTER-IMPROVE-LIST.md` and the 16 November 2026 CPU simulation in `fresh-sim-2026-11-16/sims/cpu_sim.py` and `FRESH-SIM-REPORT.md` §6: the TwinPath paths, HoldGate hold-until-change storage, latch-driven laser gating, and activity-signal control are used in a computing package that includes a processor, optionally with on-package memory towers. That simulation compared the package with public AMD EPYC 9965 and Intel Xeon 6980P baselines. The same write-ups state that core logic itself is unchanged and comes from an open instruction set or a licensed core. Claim 14 already recites a computing package comprising a processor and the memory towers. There is no separate CPU-invention claim group (report audit G10). A new processor core is **not** invented here.

**Improved optical CPU package (package v2), combining only the later pieces with that already-described package.** Per the direction to start a new improved version with things added since the November 16 simulation, the already-described computing package of a processor coupled to the optical memory may also use the later methods already described and claimed, including: a gate that opens at least one timing window before a predicted change of a held data value (the 17 Nov 2026 adoption of the one-window-early rule); data widths down to a single optical lane and the named low widths 1,080, 800, and 300 bits (the 9:48– 17 Nov 2026 words); a hybrid pump driven by heat plus electrical power, including power saved by gating, and a heat-driven coolant loop taller than the memory tower and disposed outside the tower (the 12:13 and words; claims 159–161, 167–168, 173–174); flood-gate or gravity-driven setup, cooling-valve, shielding, or environmental adaptation (the 11:52 AM and words; claims 162–163); typographic, keyboard, nature, egg, shell, and path shapes already described (claims 116, 127, 129, 153–155); shutters and a cycling element already described; Commercial and Private lines of the same family (the 2:13 AM and 2:20– words); and the already-described climate, vented, vacuum, and sealed enclosures. Military or defense versions stay held for counsel except as a generic Military line already flagged in claims draft v7. This section does not add a new processor core, instruction set, or arithmetic unit. If project later describes a new CPU core in the words, that description can be added as the.

*Source:* 16 Nov 2026 “”; “Yes, run a CPU sim”; 17 Nov 2026 “I want to design my own new CPU”; “I did a cpu already I thought”; “Start a new one too….” Methods combined here are methods the owner already described, as cited above. Implementation options in the November 16 simulation that are not otherwise stated are not treated as the.

## 27. Manufacturing or sourcing region (generic only; trade secrets stay out)

Added 17 November 2026, America/Los_Angeles, to support claims draft v7 after project said to put US / allies / global in the claims but not to reveal trade secrets.

The apparatus, memory towers, and computing packages already described may be manufactured or sourced in the United States; or in the United States and one or more allied countries; or in a global manufacturing or sourcing region. This section recites only that region option, which requested for 16 Nov 2026 and 17 Nov 2026. Recipes, tool settings, test cutoffs, supplier lists, cost models, US-only factory-line setups, and US-only bay layouts stay NDA trade secrets and are not described here, matching the 1:21– trade-secret split.

## 28. Scale range, smallest to largest (already-described embodiments only)

Added 17 November 2026, America/Los_Angeles, after project said to scale every invention, down to its components, from the smallest possible to the largest possible use that to strengthen the claims and the money path. This section organizes embodiments already described. It does not add a new mechanism, a new CPU core, or a new millimeter housing.

**Form-factor ladder (computing package).** The already-described computing package may be used, from smallest to largest, as: a single-tower package or a die-to-die or processor-to-processor optical-link package; a handheld or wearable package; a laptop, workstation, or edge package with 1, 2, or 4 memory towers; a tray or rack package at 12 to 24 sites; a package at a multi-rack computing campus; and a package in a vacuum, space-facing, or orbital enclosure. Commercial and Private lines may be used at each of those scales. Military or defense versions stay held for counsel except as a generic Military line already flagged in claims draft v7 and v8.

**Towers, widths, and components.** A package may have one memory tower, or from 1 to 48 memory towers, as already claimed. Data width may be at least one optical lane, or from 1 bit to 16,384 bits, including the named widths already claimed. The smallest already-described component is a single storage element on a single optical lane, or a single tile tested and sorted before bonding. The largest already-described assembly of the chip itself is a multi-tower package at a multi-site rack, and, as a place of use, a campus or an orbital or space-facing enclosure.

**Cooling and power.** Cooling may be at the package or base (and a rack coolant-distribution unit is not required in a handheld, wearable, or other small package), or at a tray, a rack coolant-distribution unit, a campus or facility loop, or a radiator of a vacuum or space-facing enclosure. Power sources already named for laptop, workstation, and edge packages (a USB connection, a barrel or similar power jack, a home or office outlet, or a dryer outlet) apply at the small end. Tray, rack, campus, and space-facing facility power connections apply at the large end. Modelled hook-up caps in the small-stack screen stay in that screen and are not restated here as product ratings.

**CPU package v2.** The improved optical CPU package of Section 26 uses this same scale range. It is still not a new processor core.

**Factory methods.** The five method concepts already described apply from a single tile or a single path pair up to a bonded tower, a replaceable tower on a package, and a ceramic carrier at arrangement level. Recipes stay trade secrets.

*Source:* 17 Nov 2026, together with the earlier single-lane, reduced-stack, outlet, rack, campus, orbital, and enclosure directions already cited in this written concept.

## 29. Fanless all-techniques CPU package, and quantum-rack control build (already-described pieces only)

Added 17 November 2026, about 2:47–, America/Los_Angeles, after project asked to invent first from all of the words and ideas to see whether the owner needs a new CPU or qubit version with new concepts or words; to consider not needing the fan and using that space for other stuff; to find out whether on record to lift a figure; to keep it all as the; and then to apply all of the techniques, technologies, concepts, and materials from everything on record done, and make it work as the. A coverage test of every ordinary CPU part and every ordinary qubit-system part is in `CPU-QUBIT-COVERAGE-TEST-2026-11-17.md`. This section records the two builds that can be assembled *only* from pieces the owner already described. It does not add a processor core, a qubit, an error-correction method, a fridge, or a new millimeter housing.

**Fanless all-techniques optical CPU package.** The already-described computing package (a processor plus one or more of the memory towers), including the improved package of Section 26, is here used with every later technique already given, at the scale range of Section 28. Wires on the already-described optical paths are replaced with light. Hold-until-change storage and side-of-stack latches serve as a fast buffer and as optical memory. TwinPath short and long paths, a flip, bounces or folds, a mid-elevator then edges, many lanes or a serialized beam or a hybrid, and both prism and non-prism steering (shutters, a cycling element, flood-gate path setup or blocking, fiber for source delivery, and electro-optic options) are used as already described. Light is pulsed or gated so that it is emitted or passed only when a bit changes, including the already-adopted one-window-early gate and a higher or earlier rate on a shorter path, and including shutters and a cycling element in the mechanical, micro-electromechanical, or electro-optic forms already adopted. Paths, pillars, or planforms may use the already-adopted letter, keyboard, typographic, symbolic, and nature (including nautilus-type) shapes, and materials already in the adopted genus (recipes stay trade secrets). Cooling does not require an air fan: a hybrid heat-and-electrical pump (including the already-named thermoelectric, thermoacoustic, thermosiphon, vapor or bubble, and regular-electrical drives, and combinations), a taller heat-driven loop outside a tower, a pump at a package, a base, a tray, or a rack coolant-distribution unit, a hollow-core micro-assist if space permits, a gravity-driven or flood-gate movement of a gas, a liquid, a solid, or a powder as a cooling valve or flow control, an activity signal, heat reuse, and, in a vacuum or space-facing enclosure, a radiator, are used as already described. A volume that is not occupied by an air fan may be used to save power, to charge or power a top piece of a memory tower, to hold a pump or a hollow-core micro-assist, or to hold another already-described element of the package (an additional memory tower or optical lane, a shutter, a cycling element, or a flood-gate). Power hook-ups and form factors follow Section 28. Commercial and Private lines may be used. Military or defense versions stay held except as the already-flagged generic Military line. This package may be used as an onboard computer of the already-described original-6 systems (a service or care vehicle, a floating module or hull, a computing campus, an orbital block or pack, or a fab-park computer), as a place of use only. It is still not a new processor core.

**Quantum-rack control, memory, timing, and cooling build.** The same fanless all-techniques package may be used as the classical or optical control and memory electronics in a quantum-computer control rack or other quantum apparatus, at any already-described scale, as already directed in Section 24.1 item 24. The optical lanes, timing, shutters, cycling element, and flood-gate path setup may be used as signaling or control paths into a rack that already contains a quantum processor. The detectors and hold-until-change compare-and-update path may sit in a classical readout or data path. If the package sits next to a cryogenic system, Section 11.4 already describes cryogenic operation of the stack or of the optical path and latches, with the honest limits already written there. No qubit, no quantum error-correction method, and no dilution-fridge design is added.

**Whether a new figure of a CPU core or a qubit is required.** It is not, unless a core or a qubit is described later. Existing figures already show the package, towers, paths, pumps, flood gates, enclosures, and radiators. Scale-range figures and a separate educational explainer (general public background, not the invention, and not part of the filing) are made only after checks, with a coverage overlay.

*Source:* and 17 Nov 2026, together with the earlier directions cited in the coverage test (including 2:20, 2:23, 2:24, and the same day, and the pump, flood-gate, shutter, timing, shape, material, width, and “room to spare” directions already on file).

## 30. Tiers, Commercial / Military / Private lines, and five selling generations (already-described only)

Added 17 November 2026, America/Los_Angeles, after project asked to improve everything with the newest pieces, to lay out all tiers and Commercial / Military / Private lines for profit, to keep the builds and variants, and to use five generations or whatever number is best. The full write-up is `IMPROVEMENT-TIERS-GENS-2026-11-17.md`. This section only points to embodiments already described. It does not add a new mechanism, a new CPU core, a new qubit, or a numbered Gen-5 with invented knobs.

The optical computing package, including the fanless all-techniques package of Section 29, may be offered in a cheapest / fastest tier, an in-between tier, or a best-in-slot tier, and in a Commercial line, a Military line, or a Private line of the same family, at any already-described scale, and in a United States, United States-and-allies, or global sourcing region already described (recipes and US-only factory-line setups stay trade secrets). The Military line remains the generic line already flagged for counsel. Named defense fields stay held. Release order remains Commercial, then Military, then Private.

Five selling generations are already supported and are the best number to use: Gen-1 (first-ship / today's DRAM), Gen-2 (main commercial), Gen-2.5 (already-run mid-cycle projection), Gen-3 (forward projection, not proven), and Gen-4 (later forward projection, not proven). Gen-5 remains concept-only, with no numbers invented here. Gen-1.5 remains a label for existing first-ship steps, not a new model family.

*Source:* 17 Nov 2026, together with the earlier C / M / P, cheapest / in-between / best, generation, scale, and fanless directions already on file.








---

## 31. All-ways improvement pass: older pieces applied to newer builds, newer to older, and sideways (already-described pieces only)

Added 17 November 2026, America/Los_Angeles (section number 31 because Section 30 was already taken by the tiers and generations text). project asked: “[logB-4286]?” and then “”. This section joins only pieces already on record: the recorded words, or pieces in the draft files (PPA-1 to PPA-6, Sections 3-30 of this written concept). Each item gives its source and the tradeoff when two options compete. It adds no processor core, qubit, new mechanism, new part, or new performance number; any figure quoted is an example from the earlier draft, tagged to it. Anything that would need a new idea from someone else is not here; it is a numbered choice in `ALLWAYS-PASS-CHOICES-2026-11-17.md`. Military stays the generic line already flagged for counsel. Recipes, tool settings, cutoffs, suppliers, cost and yield models, and exact tuning stay trade secrets. Nuclear is not part of this section; its site-level cross note is in a separate file (`reactor-and-portfolio/ALLWAYS-NUCLEAR-SITE-NOTE-2026-11-17.md`).

**Basis marks.** W = the words carry the idea. D = the piece is in the draft file; the specific detail was not found in the chat-word excerpts searched, and the origin is confirmed by the owner (17 Nov 2026,  verbatim “1. Yes 2. Yes go”; choice A12 resolved; counsel still decides inventorship). P = an inventor pick: the card value (or  17 Nov 2026, verbatim in the choices file) adopted a combination that needed a decision, written at a generic level. X = the older draft carries an export or secrecy flag, so the item is written at a civil, generic level, kept, and held for counsel export review (inventor, 17 Nov 2026,  verbatim “1. Yes 2. Yes go”; choice A11 resolved).

### 31.1 A. Older original-6 pieces applied to the newer chip family

**1. Passive two-phase thermosyphon as the no-fan form of the taller heat-driven loop.** [D] The taller heat-driven coolant loop outside a memory tower (claims 173-174) may be a passive two-phase thermosyphon of the kind in PPA-2: a sealed tube with an evaporator section at the heat source and a finned condenser section above it that exposed to cooler air, returns liquid by gravity, and moves heat with no power while the air is colder than the source. In the fanless package of Section 29 it is the passive way to reject heat without an air fan.
*Source:* PPA-2 [0020], FIG. 2 (passive two-phase thermosyphons, finned condenser above); claims 173-174, 17 Nov 2026 (taller loop); the 17 Nov 2026 'maybe even not needing the fan'.
*Tradeoff:* Passive only works while ambient is colder than the tower. The hybrid pump (R2) covers the rest. Fins and height cost volume, which is the volume the fanless build frees.

**2. Assist only when the passive path cannot hold the setpoint, with embedded sensors and a controller.** [D] The hybrid heat-plus-electrical pump (claims 159-161) may be arranged as PPA-2 arranges its chiller: the electrical assist runs only when the passive heat-driven path cannot hold a temperature setpoint, with temperature (and, if wanted, strain) sensors feeding a controller that logs alarms. The latch activity signal already described may set the setpoint ahead of time.
*Source:* PPA-2 [0021] (chiller runs only when thermosyphons cannot hold setpoint), [0023] (sensors, controller, alarms); the 17 Nov 2026 ; claims 7-9 (activity signal).
*Tradeoff:* Sensors and a controller add parts and a failure point. The saving is electrical power in cool hours.

**3. Closed-cell foam-glass blocks in a retaining grid, outboard only, in the volume freed from the fan.** [D] Volume not occupied by an air fan (Section 29) may hold non-combustible closed-cell foam-glass blocks in a retaining grid, placed in outboard voids of an enclosure and not in the inboard space that carries the coolant, pump, and light paths, as PPA-3 places them. They give insulation between a hot processor and a cooler memory tower, and a fire barrier, in the same enclosure.
*Source:* PPA-3 [0021] (foam-glass blocks in a retaining grid in outboard voids; inboard spaces free of fill); PPA-2 [0019] (foam-glass cells); the 17 Nov 2026 'use that space for other stuff'; the insulation category in the 16 Nov 2026 materials question (CONCEPT 23.17).
*Tradeoff:* Insulation helps shield the tower but can trap heat next to the package if put inboard. PPA-3's own rule (outboard only) is the guard.

**4. Breach-limiting cell grid for the sealed underwater and floating pod.** [W] A sealed pod for underwater use (Section 24.1 item 8), or a floating enclosure, may use the closed-cell buoyancy-cell grid of PPA-2, arranged so that a breach floods only the local cell, together with the foam-glass-in-gaps flood limit of PPA-3, so that a breach admits water only into the gaps between blocks.
*Source:* PPA-2 [0019], [0024] (cells in a grid; a breach floods only a local cell); PPA-3 [0021], FIG. 4 (water enters only the gaps); the 9 Nov 2026 ; the 16 Nov 2026 .
*Tradeoff:* Cells and blocks take volume from heat exchange and add insulation. The cell size is a design choice left open.

**5. Floating warm-water pontoon platform as a place of use for the package and its cooling loop.** [W] The scale ladder of Section 28 may include a floating platform made of PPA-2 warm-water pontoons (foam-cored, cells in a grid, fibre-reinforced geopolymer or UHPC shell) that carries trays or racks of the package, with the PPA-4 closed liquid loop rejecting heat to the water body or to dry coolers.
*Source:* PPA-2 [0024]-[0025], FIG. 5-6 (pontoon, combined platform); PPA-4 [0019] (closed loop); the 16 Nov 2026 .
*Tradeoff:* Heat rejected into a water body is a siting and permit matter, not a chip matter. Water-body temperature sets the loop supply.

**6. The cement-type and fibre shells as the 'ceramic stuff in my inventions'.** [W] Fibre-reinforced geopolymer or ultra-high-performance concrete shells and steel-skin sandwich panels with a pumped cement-type core (PPA-2, PPA-3) may be used as enclosure shells for sealed, underground, vacuum, or space-facing packages, alongside the ceramic carrier already described (claim 100).
*Source:* The 16 Nov 2026 ; PPA-2 [0024]; PPA-3 [0024]; claim 100.
*Tradeoff:* Cement-type shells are heavy and poor heat spreaders. They are for the enclosure, not the package base.

**7. Laser-welded steel sandwich panel as rack, tray, or pod wall.** [D/X] An enclosure wall for a tray, rack, or sealed pod may be a laser-welded steel sandwich panel (two face sheets on a web or corrugated core, selected cells optionally filled with foam glass or lightweight cement), as in PPA-3.
*Source:* PPA-3 [0019], FIG. 2.
*Tradeoff:* Strong and fire-resistant but heavier than a plain sheet wall. Use of the core as a coolant or vent passage is item 44 (pick A5,  17 Nov 2026).

**8. Fire-barrier composite for light enclosures.** [D/X] A light enclosure (vehicle, aircraft, vented dry-gas case, or space-facing housing) may use a fibre-reinforced composite with a fire barrier, as PPA-3 uses for its superstructure.
*Source:* PPA-3 [0020]; Section 24.1 items 13 and 17 (Commercial and Private lines).
*Tradeoff:* Light but a poor heat path; the cooling stays at the package or base.

**9. Defined trusted-supply-list embodiments as the older source of US / allies / global.** [D/X] The sourcing regions of Section 27 and the US / allies / global lines may be selected from a defined trusted-supply list, the way PPA-3 Embodiments A (domestic list) and B (allied list excluding a designated adversary supply base) and the 'any defined trusted-supply list' wording do. Only the region option is recited. Lists, suppliers, and settings stay trade secrets.
*Source:* PPA-3 [0022]-[0023], [0027]; the 16 Nov 2026 and 17 Nov 2026 'US only, allies, and global'; Section 27.
*Tradeoff:* Adds a precedent from the earlier draft. PPA-3 carries an export flag, so counsel checks the wording.

**10. Factory-built, pre-outfitted, pre-tested blocks at tray, rack, and campus rungs.** [D] A tray, rack, or campus block of the package may be built as a factory-made block, pre-outfitted with its pipes, cables, and power and cooling skids and pre-tested before it ships, populated with replaceable towers that were sorted as known-good tiles (claims 96-99). The campus rung of Section 28 is the PPA-4 block of about 50 MW of IT load and about 350 racks with a matching power skid and cooling skid.
*Source:* PPA-3 [0025]-[0026] (pre-outfitted blocks); PPA-4 [0021] (factory-built compute blocks, power and cooling skids); PPA-6 [0014] (pre-tested utility skids); Section 25 items 1 and 4; Section 28; the 17 Nov 2026 'make manufacturing or packaging... faster and or easier and or cheaper'.
*Tradeoff:* Bigger blocks need heavier transport. The 50 MW figure is a PPA-4 example (estimate), not a product rating.

**11. Co-packaged optical switching fabric as the large-scale form of the optical links.** [D] At the large end of the scale ladder, racks may be connected by a co-packaged optical switching fabric on a rail-optimised topology as in PPA-4, using the optical link between processors or dies already described (Section 24 item 11) with the hold-until-change and gating pieces at the lanes.
*Source:* PPA-4 [0021] (co-packaged optical fabric 37); Section 24 item 11; claims 14, 48-52.
*Tradeoff:* The in-stack path is free-space light; the rack fabric is a different medium. Only the arrangement is joined, not the physics.

**12. Warm-water chiller-free loop named as the source of the 40-45 C rack loop.** [D] The rack coolant loop for the package may be a sealed closed liquid loop with cold plates on every accelerator and a warm supply (at least about 35 C, for example 40-45 C) rejected mostly by dry coolers, with a small evaporative stage only on the hottest days and no chiller plant, as in PPA-4.
*Source:* PPA-4 [0019] (supply 40-45 C, dry coolers, adiabatic stage only on hottest days); fresh-sim loop assumptions (30 and 45 C); the fresh-sim 30 and 45 C loop runs.
*Tradeoff:* A warmer loop lowers package speed in the model already on file (results/reverse_cover_screen.json). A cooler loop suits top bins; a warm loop suits heat-sale sites.

**13. Heat pump lift, thermal store, and heat export for the package's warm water.** [D] Warm return water from the package loop may be lifted by a heat pump, charged into a thermal store (water tanks or shafts), and exported to a heat network, greenhouses, or an absorption chiller, as in PPA-4. The latch activity signal may charge or discharge the store ahead of a change.
*Source:* PPA-4 [0020]; Section 23.18 (heat reuse); claims 7-9; the 17 Nov 2026 loop idea.
*Tradeoff:* Heat-pump electricity eats part of the gain. This is a money and heat-reuse route, not a speed route.

**14. Curtailable tie priority order and grid-stress signal for the tray hold-up store.** [D] A tray's electrical hold-up store (Section 24.1 item 13) may be charged or dispatched on a grid-stress signal under the priority order of PPA-4 (grid emergency first, campus load second, export third), as well as from the activity signal.
*Source:* PPA-4 [0018]; Section 24.1 item 13; claims 167-168; the 17 Nov 2026 .
*Tradeoff:* The activity signal predicts chip load, not grid events. Two signals are joined, neither replaces the other.

**15. DC bus direct to racks at the large end of the power ladder.** [D] At the rack and campus rungs of Section 28, the package may be powered from a DC bus fed by solid-state transformers directly to the racks, as in PPA-4, together with the hold-up store and gating already described.
*Source:* PPA-4 [0017]; Section 28 (tray, rack, and campus power connections); the words '' (chat position 1453).
*Tradeoff:* A DC bus at this level is known art in general. Only its joining with the gating and hold-up store is the.

**16. Pooled spare towers shared across sites.** [D] Replaceable memory towers (claim 99) may be kept as a spare pool shared across sites, as PPA-4 pools spare transformers and PPA-6 pools spare and refurbished tools in a staging hall.
*Source:* PPA-4 [0017]; PPA-6 [0017]; Section 25 item 4 (claim 99).
*Tradeoff:* A pool ties up stock. It lowers downtime. The size of the pool is a business choice.

**17. Two-sided edge-on radiators and a pumped cold-plate loop as the radiator of the vacuum and space-facing build.** [D/X] The radiator of a vacuum or space-facing enclosure (Section 24 item 7) may be the PPA-5 arrangement: cold plates on the accelerators, a pumped liquid loop, and two-sided deployable radiators held edge-on to the sun, with the hybrid pump already described driving the loop.
*Source:* PPA-5 [0016]-[0017], FIG. 1-2; Section 24 item 7; the 16 Nov 2026 radiator idea; the 17 Nov 2026 pump words.
*Tradeoff:* Needs an orbit that keeps the radiator edge-on. PPA-5 is flagged weak and export-sensitive, so counsel checks it. The 'run hot in space' idea is NOT used (it was optional-sourced).

**18. Latency-tolerant workload scheduling joined to latch-activity job placement.** [D/X] Job placement from the latch activity signal (claims 7-9, level L3 of the  16 Nov 2026 rack-signal answer) may also use the PPA-5 idea of selecting latency-tolerant workloads to run in quiet or cool windows.
*Source:* PPA-5 [0015], [0018] (latency-tolerant workload, ground scheduler); the 16 Nov 2026 '[logB-4067].'
*Tradeoff:* Only helps where jobs are truly latency-tolerant. Data-change activity and job slack are different signals.

**19. Energy return packs as the hold-up or eclipse store of the orbital build.** [D/X] In a space-facing enclosure the electrical hold-up store may be a rechargeable energy pack charged from the solar arrays through a charging port, as PPA-5 describes.
*Source:* PPA-5 [0019]-[0021], FIG. 4-5; the 9 Nov 2026 'chargeable power-pack... '; the 17 Nov 2026 storage-device word.
*Tradeoff:* Packs add mass. Return-to-Earth packs are a separate PPA-5 branch and are not used here.

**20. Orbital compute block as the defined orbital rung, with optical links between blocks.** [D/X] The orbital rung of Section 28 is the PPA-5 compute block (about 100 MW example; 10 to 1,000 MW range) in a dawn-dusk orbit, and the package's optical link may connect to the PPA-5 optical space-to-ground and inter-satellite links. Only data crosses the atmosphere; no power is beamed.
*Source:* PPA-5 [0016], [0018]; Section 28; Section 24 item 11.
*Tradeoff:* Flagged weak and export-sensitive; sizes are PPA-5 estimates.

**21. Factory methods placed in a fab park: HBM and advanced-packaging plants, pre-tested skids, tool hall.** [W] The five method concepts of Section 25 may be carried out in a PPA-6 fab park: in a memory or advanced-packaging building of the standard kit, with the tile-count sort and optical-loopback stations in the shared tool-staging hall, the burn-in head fed from the activity signal, the ceramic-carrier shop on the same site, and the park's power island and cooling loops shared. Layouts, recipes, and settings stay trade secrets.
*Source:* PPA-6 [0013]-[0019] (park, kit bays, FFU modules, pre-tested skids, tool hall, plant types incl. HBM and advanced packaging); Section 25; the 17 Nov 2026 .
*Tradeoff:* PPA-6 is rated weak and better as know-how. Only the arrangement is joined; no layout is given.

**22. Ordered independent-channel interlock chain for tower replacement and service.** [D] Replacing a memory tower (claim 99) may be done under an ordered chain of independent-channel interlocks of the kind in PPA-1: each condition sensed by its own channel, a latched inhibit, a hard-wired emergency stop that works even if the controller has failed, and an advisory computer outside the safety chain. Which conditions are used is named in item 43 (pick A2,  17 Nov 2026).
*Source:* PPA-1 [0022]-[0027], FIG. 2-3; PPA-1 [0037] ('same interlock chain also applies to other deployable mobile work spaces'); Section 25 item 4.
*Tradeoff:* Adds safety and parts. The chain is an arrangement; no threshold or sequence is written.

**23. Service-vehicle models as field service and mobile test of towers.** [D] A PPA-1 service vehicle (roadside or scheduled fleet maintenance on a customer's pad, battery swap or mobile charging, rail-mounted robot arm with human supervision, mobile laboratory or workshop use) may be the field-service or mobile-test unit for replacing and testing towers, and a PPA-1 care or service body may carry an edge or workstation package as its onboard computer.
*Source:* PPA-1 [0018], [0030]-[0031], [0037]; Section 24.1 items 13, 15, 16, 20; Section 25 items 1, 2, 4.
*Tradeoff:* PPA-1 is a vehicle draft; this is a use of it with the chip draft, not a change to it.

**24. Three placements applied to the CPU and quantum-control packages.** [D] The three co-equal placements of Section 22 (standalone optical stack; stack on the processor; stack beside the processor on an interposer with the optical hop in place of the PHY) apply to the processor in the CPU package v2 and to the processor in the quantum-rack control package.
*Source:* Section 22; the three-placements direction (FRESH-SIM-REPORT word-map row 17); Sections 26 and 29.
*Tradeoff:* On-processor 3D is the hottest option; beside-processor is the safest. Section 23.16 results apply as estimates.

**25. Radiation-hardened optical latches for space-facing, high-altitude, and generic Military uses.** [D/X] The top-of-stack latches may be radiation-hardened (Section 11.3) in the vacuum or space-facing, high-altitude, and quantum-rack builds, and in the generic Military line already flagged.
*Source:* Section 11.3 (implementation option in the draft, from the  12 Nov 2026 request for advanced versions); Sections 24, 29, 30.
*Tradeoff:* Qualified parts are costly. This is an option in the draft, not the inventive element. Military stays generic and flagged for counsel.

**26. Tamper-evident path monitor for the Private and generic Military lines and the control path.** [D/X] The power, timing, or path-integrity monitor and opening-seal of Section 11.6 may be used in the CPU package v2, in the quantum-rack control path, and in the Private and generic Military lines.
*Source:* Section 11.6 (same status as R25); Sections 26, 29, 30.
*Tradeoff:* Not a complete security system. Known tamper methods are not claimed in general.

**27. Reroute around a failed column joined to the known-good-tile sort.** [D] A tower of the CPU package v2 or of any tier may keep working by routing around a failed column or degraded layer (Section 11.7) after the tile-level test and sort of claim 96 (Section 25 item 1) has found it; the flip flag (530) is the limited form already described.
*Source:* Section 11.7; Section 25 item 1; claim 96; Section 9 (flip).
*Tradeoff:* Needs a map of working columns and extra drivers. Selling a rerouted tower as a lower tier is item 45 (pick A6,  17 Nov 2026).

**42. Hard-wired inhibit, independent of the gating controller (pick A1).** [P] A hard-wired inhibit, independent of the gating controller, may hold the light source off and stop the coolant pump, so that a failed gating controller cannot leave the source or the pump on. It is the hard-wired emergency stop arrangement of PPA-1 applied to the package's light source and pump, and it sits beside the latch-coordinated gating of Section 23.15.
*Source:* inventor pick, (“add it, general wording”); PPA-1 [0025]; Section 23.15.
*Tradeoff:* Adds a part and a failure path to check; helps eye safety and fail-safe use.

**43. Five swap checks for replacing a memory tower (pick A2).** [P] Replacing a memory tower (claim 99) may be done only when each of these checks is sensed by its own independent channel and all are satisfied: the light source is latched off; the coolant to the tower is isolated; the coolant loop is depressurised; a person is clear of the work area; the tower is restrained. A latched inhibit and a hard-wired emergency stop that works even if the controller has failed complete the chain (the PPA-1 pattern of item 22). No threshold, timing, or sequence setting is written.
*Source:* inventor pick, (“name a short list of checks”); PPA-1 [0022]-[0027]; claim 99; item 22.
*Tradeoff:* A named list is more specific and narrower than the general chain. Other conditions are not excluded.

**44. Sandwich-panel core as a coolant or vent passage (pick A5).** [P/X] An enclosure wall for the package may be a sandwich panel whose web or corrugated core carries coolant, vent gas, or both. This is an enclosure option. The ceramic carrier with a coolant passage or vent channel (claim 100) is the existing relative.
*Source:* inventor pick, (“add as an enclosure option”); PPA-3 [0019]; claim 100. Export flag from the PPA-3 source: kept; counsel export review.
*Tradeoff:* Combines two of the pieces in a new way; needs a test before any statement.

**45. A partly-failed tower sold as a lower tier (pick A6).** [P] A memory tower that has lost a column or layer, found by the tile-level test and sort (claim 96; Section 25 item 1), and kept working by routing around it (Section 11.7; item 27), may be offered as a lower tier of the same family: a tier route for towers that would otherwise be scrapped. No marking or warranty wording is written here.
*Source:* inventor pick, (“adopt as a tier route”); Section 11.7; Section 25 item 1; the 17 Nov 2026 'levels all the way down'.
*Tradeoff:* Could raise usable output; could blur tier quality and brand. The counsel question on marking and warranty was not picked.

**46. Local fallback mode for remote, handheld, vehicle, and aircraft packages (pick A8).** [P] A package used remotely, as a handheld or wearable, in a vehicle, or in an aircraft may keep working with no remote link by running from its held data values and local control until the link returns. It is the outage-mode idea of PPA-1 applied to a package with held values.
*Source:* inventor pick, (“adopt, general wording”); PPA-1 [0033].
*Tradeoff:* Helps remote uses; adds control logic. Military and aircraft use stay the generic line, flagged for counsel.

**47. [card@2750], concept only (pick A9).** [P/X] The quantum-rack control package of Section 29 may be sited in a cold, space-facing setting that joins the radiator-to-deep-space idea of PPA-5 with the cryogenic operation of Section 11.4. Concept only. No qubit, error-correction method, or fridge is added, and no performance is claimed.
*Source:* inventor pick, (“add as a concept only”); PPA-5 [0016]-[0017]; Section 11.4. Export flag from the PPA-5 source: kept; counsel export review.
*Tradeoff:* Interesting but unproven; honest limits are unknown.

**51. Six standard tower ratings per generation by default; a fully distinct per-tier build as an optional client choice (pick A7).** [P] The package family of each generation may use, by default, six standard tower ratings (bit widths) shared across its tiers, each tier using the nearest standard rating at or below its own width, so that spares and tooling fit. A fully distinct per-tier build, with its own tower width for every tier, stays available as an optional choice so that clients have more options. This applies the standard-ratings idea of PPA-6 to towers.
*Source:* inventor pick, (verbatim: “”); PPA-6 [0016]; idea log 12 Nov 'lower the version count looking at how the competition ships'; PICKS-SIM-REPORT-2026-11-17.md.
*Tradeoff:* In the existing model data six ratings per generation give 12 spare pools instead of 30 and lose about 1-2% of throughput overall (a model result, not a rating); fully distinct builds keep every width and need every pool.

### 31.2 B. Newer pieces applied back to the original-6 structures (this direction rechecked)

**28. Activity signal as an input to the PPA-4 controller and the PPA-5 scheduler.** [W] The latch activity signal (claims 7-9) may be an input to the PPA-4 tie controller, so that the controller sees a chip-side change before the load moves, and to the PPA-5 ground scheduler.
*Source:* Claims 7-9; the 16 Nov 2026 rack-signal answer; PPA-4 [0018]; PPA-5 [0018].
*Tradeoff:* Prediction quality is untested at campus scale.

**29. Hybrid heat-plus-electrical pump in the PPA-5 and PPA-4 pumped loops.** [W] The pumped loops of PPA-5 (loop to the radiators) and PPA-4 (closed loop to dry coolers) may use the hybrid pump of claims 159-161, driven by heat plus electrical power, including power saved by gating.
*Source:* The 17 Nov 2026 pump words (also item 6 'use them anywhere possible across all inventions'); PPA-5 [0017]; PPA-4 [0019].
*Tradeoff:* In space the heat source is the same, so the pump has a ready heat supply; on the ground a warm loop is lower grade.

**30. The adopted shapes as cell, core, and block outlines in the original-6 structures.** [W] The typographic, keyboard, nature (including hexagonal and honeycomb-type) and path shapes the owner adopted may be used as outlines of PPA-2 buoyancy cells, PPA-3 panel cores and foam-glass blocks, and PPA-1 bin or bay layouts.
*Source:* The 17 Nov 2026 items 1 and 6 ('use them anywhere possible across all inventions'); claims 116, 127, 129, 153-155; the 'what shape did i choose... hexagon, honeycomb' question (chat position 2029, 16 Nov 2026 evening).
*Tradeoff:* Shape changes strength and breach limits. Needs a test.

**31. The adopted materials genus as fills, insulation, fibres, and carriers in the original-6.** [W] The composition genus the owner adopted (metals,  and the shell, down, fat, and volcanic-glass starting materials, each in a usable engineered form) may serve as fill, insulation, fibre, or carrier in PPA-2, PPA-3, PPA-4 and PPA-6 structures.
*Source:* The 17 Nov 2026 '# '#3 do all keep mine' and item 6; the 16 Nov 2026 materials question (chat position 1426, 1431).
*Tradeoff:* Many natural materials do not work as is (moisture, ions). Only engineered forms; the honest screen is in MASTER-IMPROVE-LIST 1.3.

**32. Fanless direction applied to the PPA-4 dry coolers through the passive thermosyphon.** [W] Where PPA-4 dry coolers or PPA-6 shared cooling loops reject heat to air, the passive thermosyphon with finned condenser of PPA-2 (R1) may reject heat without a powered fan in the hours when the air is colder than the warm loop.
*Source:* PPA-2 [0020]; PPA-4 [0019] (warm supply makes ambient colder most hours); the 17 Nov 2026 'not needing the fan'.
*Tradeoff:* Does not remove fan-filter units in a cleanroom (PPA-6), which clean air. Hot hours still need a powered path.

### 31.3 C. Sideways between the original 6

**33. Steel-skin sandwich with a pumped cement core as the Warmcrete pontoon shell.** [D/X] The PPA-2 pontoon shell may be made of PPA-3 Embodiment C sandwich panels (steel skins, tie bars, pumped cement-type core with the skins as permanent formwork), and the PPA-3 void fill may use the PPA-2 cell grid.
*Source:* PPA-2 [0024]; PPA-3 [0024].
*Tradeoff:* Heavier than foam-cored shells. Breach behaviour needs a test.

**34. One precast yard and one shipyard for pontoon, sandwich, and kit parts.** [D] PPA-6's shared precast yard with reusable molds may cast PPA-2 pontoon shells and PPA-3 cement cores, and the PPA-2 and PPA-3 'Forgeport' yard may build the PPA-6 precast elements, so one yard serves all three.
*Source:* PPA-6 [0013]-[0014]; PPA-2 [0022]; PPA-3 [0026].
*Tradeoff:* A shared yard concentrates risk. Already named Forgeport in both drafts; this only states the join.

**35. DC bus and solid-state transformers for the orbital block and the fab power island.** [D/X] The PPA-4 DC bus fed by solid-state transformers may power the PPA-5 orbital racks from the solar arrays and may feed the fab buildings of PPA-6 from its power island.
*Source:* PPA-4 [0017]; PPA-5 [0016]; PPA-6 [0016].
*Tradeoff:* In orbit the array output is already DC. Fab loads are mixed AC and DC; this is arrangement only.

**36. Shared power island and spare pools already linked; stated once.** [D] PPA-4's power island may serve a fab on the same tie [0022] and PPA-6's park may share a power island with a computing campus [0016]. Spare transformer pools (PPA-4) and standard-rating spares (PPA-6) are the same pooled-spares idea. No change; recorded so the link is visible both ways.
*Source:* PPA-4 [0017], [0022]; PPA-6 [0016]-[0017].
*Tradeoff:* None new.

**37. Backup communication paths and a local fallback.** [D/X] Recorded as already present: PPA-1 uses cellular, satellite, and agency-radio links, each a backup for the others, and PPA-5 uses optical and satellite-internet links. No change is made. A local fallback mode for remote packages is item 46 (pick A8,  17 Nov 2026).
*Source:* PPA-1 [0020]; PPA-5 [0018].
*Tradeoff:* None new.

**48. Interlock chain for PPA-3 block lifts and PPA-6 tool-hall robots (pick A3).** [P/X] The PPA-1 chain of independent-channel interlocks (each condition on its own channel, a latched inhibit, a hard-wired emergency stop that works if the controller has failed, an advisory computer outside the chain) may guard the gantry lifts of PPA-3 blocks and the tool-hall robots of PPA-6. Written in the PPA-3 and PPA-6 addenda.
*Source:* inventor pick, (“add to PPA-3 and PPA-6”); PPA-1 [0037], PPA-3 [0026], PPA-6 [0017]. Export flag from the PPA-3 side: kept; counsel export review.
*Tradeoff:* Gantry lifts and tool robots are different machines from the PPA-1 vehicle; the chain is an arrangement, not a new safety design.

**49. Site-level cold store for the campus loop (pick A4).** [P] In a cold region, the fibre-ice body of PPA-2 may serve as a site-level cold store or heat sink for the campus coolant loop of PPA-4, where cold air or cold water is available. Site-level use only. It is not placed inside the chip package. Written in the PPA-4 and PPA-2 addenda.
*Source:* inventor pick, (“site-level cold store only”); PPA-2 [0017]-[0022]; Section 11.4. Export review stays with counsel; anything counsel has not cleared stays private and out of the drafts.
*Tradeoff:* Cold-region only; needs cold air or cold water.

**50. Energy return packs as swap packs for service vehicles, concept only (pick A10).** [P/X] An energy return pack of PPA-5, after it has delivered its energy, may be used as a swap pack of the PPA-1 service vehicles. Concept. Written in the PPA-5 and PPA-1 addenda.
*Source:* inventor pick, (“adopt as a concept”); PPA-5 [0019]-[0020]; PPA-1 [0030]. Export flag from the PPA-5 source: kept; counsel export review.
*Tradeoff:* PPA-5 is weak and export-flagged.

### 31.4 D. Newer pieces applied to newer builds (cross-check)

**38. Factory methods applied to the CPU, fanless, and quantum-rack packages.** [D] The tile-count sort, optical loopback test, activity-feed burn-in, tower replacement, and ceramic carrier of Section 25 apply to the towers and carriers inside the CPU package v2, the fanless package, and the quantum-rack control package.
*Source:* Section 25; Sections 26, 29; the 17 Nov 2026 manufacturing words.
*Tradeoff:* Already implied; stated so the method claims reach these builds.

**39. Fan-volume reuse and the scale ladder carried onto each tier and line.** [W] The freed fan volume (Section 29) and the form-factor ladder (Section 28) apply to every tier and to the Commercial, Private, and generic Military lines at each rung, with the CPU package v2 at every rung.
*Source:* The and 17 Nov 2026 words; Sections 28, 29, 30.
*Tradeoff:* Already in Sections 28-30; recorded as a cross-check.

**40. Gen-1 high-width heat shortfall: candidate relief levers already in the files.** [D] The Gen-1 miss at 8,192 bits and above (model: not thermally feasible) may be attacked with levers already on record: the passive thermosyphon and assist (R1, R2), an outboard foam-glass shield (R3), the cooler 30-35 C loop (R12), and two-sided cooling (Section 23.11). Result of the A13 run (inventor pick,  “all four, one run”; CONCEPT 31.8): with the model terms that exist, none of these levers, singly or together, makes Gen-1 (today's DRAM, C1 cooling) feasible at 8,192 bits and above; the in-stack cooling class (C2 to C4) is what closes the gap, and those classes are the Gen-1 near and ceiling horizons already in the ladder. The thermosyphon and the foam-glass shield have no term in the model, so they received no credit.
*Source:* Sections 23.11, 23.19; TIERS-GENS-SIM-REPORT-2026-11-17.md (Gen-1 high-width misses); R1-R3, R12.
*Tradeoff:* Each lever costs volume, parts, or speed. The A13 sim is done (PICKS-SIM-REPORT-2026-11-17.md). A lab test would be needed for the two levers the model cannot represent.

**41. CPU package v2 as the classical controller and memory electronics of the quantum rack.** [D] The improved optical CPU package of Section 26 (a processor coupled to the optical memory, with the later pieces) may be the classical control and memory electronics of the quantum-rack build of Section 29, at any already-described scale. It is still not a new processor core, and no qubit is added.
*Source:* Section 26; Section 29 ('including the improved package of Section 26'); Section 24.1 item 24; the 17 Nov 2026 quantum-use direction.
*Tradeoff:* Same limits as Section 29: the rack, qubit, and fridge are not the invention here.

### 31.5 Which source improves which target (matrix)

Numbers are the items above (R-numbers). All choices are resolved, so no choice letters remain in the matrix; items 42-51 are the picks. “sep.” means nuclear, which stays separate.

| Source \ Target | Chip Gen-1..4 | CPU package v2 | Fanless build | Quantum rack | Scale ranges | Tiers x C/M/P | Factory methods | PPA-1 | PPA-2 | PPA-3 | PPA-4 | PPA-5 | PPA-6 | Nuclear site |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **PPA-1 Starhitch/Lifehaven** | R22,R42,R43 | R22,R42,R46 | R42,R46 | R22 | R23,R46 | R23 | R22,R23,R43 | R37 | · | R48 | · | R37 | R48 | sep. |
| **PPA-2 Cold-Core/Warmcrete** | R1,R2,R3,R4,R5 | R1,R2,R3 | R1,R2,R3,R4,R5,R6 | · | R1,R2,R3,R4,R5,R6 | · | R6 | · | R33,R34 | R33,R34 | R49 | · | R34 | sep. |
| **PPA-3 lightweight hull** | R3,R4,R7,R10 | R3 | R3,R4,R6,R7,R8,R44 | R10 | R3,R4,R6,R7,R8,R9,R10,R44 | R9,R10 | R6,R9,R10 | · | R33,R34 | R33,R34 | · | · | R34 | sep. |
| **PPA-4 Wellspring** | R5,R10,R11,R12,R13,R14,R15 | R11,R14 | R5,R13 | R10,R11,R14,R15,R16 | R5,R10,R11,R12,R13,R14,R15,R16 | R10,R12,R16 | R10,R16 | · | · | · | R36 | R35 | R35,R36 | sep. |
| **PPA-5 Sunreach** | R17,R18,R20 | R18,R20 | R17,R19 | R47 | R17,R18,R19,R20 | · | · | R37,R50 | · | · | · | R37 | · | sep. |
| **PPA-6 Swiftforge** | R10,R51 | · | · | R10,R16 | R10,R16,R21 | R10,R16,R21,R51 | R10,R16,R21 | · | R34 | R34 | R36 | · | R34,R36 | sep. |
| **Older chip pieces (CONCEPT 3-23)** | R27 | R24,R26,R27 | R24,R25 | R24,R25,R26 | R24,R25 | R25,R26,R27,R45 | · | R30 | R30,R31 | R30,R31 | R28,R29,R31 | R28,R29 | R31 | sep. |
| **Factory methods (25)** | R27 | R27,R38 | R38 | R38 | · | R27,R45 | · | · | · | · | · | · | · | sep. |
| **CPU package v2 (26)** | · | · | · | R41 | · | · | · | · | · | · | · | · | · | sep. |
| **Fanless + quantum rack (29)** | R40 | R39 | · | · | · | R39 | · | · | · | · | R32 | · | R32 | sep. |
| **Scale ranges (28)** | · | R39 | · | · | · | R39 | · | · | · | · | · | · | · | sep. |
| **Tiers x C/M/P + 5 gens (30)** | R40 | · | · | · | · | · | · | · | · | · | · | · | · | sep. |
| **Nuclear site use (separate)** | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. | sep. |

### 31.6 Status

39 older, newer, or sideways combinations and 10 inventor picks (items 42-51) are written above, and 2 existing links are only recorded: 51 items in all. All choices A1-A13 are resolved: A11 and A12 17 Nov 2026 (verbatim “1. Yes 2. Yes go”), A1-A6, A8-A10 and A13, and A7 (verbatim “”). Items 42-51 are the picks, folded into the count and the matrix at the refresh. Drawings, claims (v11), and the market and money text were refreshed in the order after the content, sims, tests and math, and checks.

*Source:* 17 Nov 2026, together with the “use them anywhere possible across all inventions”, “”, scale, and order of operations.


### 31.7 Inventor picks from the open choices (record; items 42-51 above)

project picked the open choices and on 17 Nov 2026. Verbatim card values: A1 “add it, general wording”; [card@2747] “add to PPA-3 and PPA-6”; A4 “site-level cold store only”; A5 “add as an enclosure option”; A6 “adopt as a tier route”; A7 “decide after sims”; A8 “adopt, general wording”; A9 “add as a concept only”; A10 “adopt as a concept”; A13 “all four, one run”. At the owner answered A7 after the sims: “” (“Next” approves the full refresh). Each pick is written at a generic level with no numeric setting, and carries the source line *inventor pick, Nov 17, 2026* with its time. Items from older drafts keep the export flag **X** (kept; counsel export review, the “Yes”). Military stays the generic line, flagged for counsel. Nuclear stays in its own folder.

| Pick | Item above | Where written |
|---|---|---|
| A1 hard-wired inhibit | 42 | chip draft |
| A2 five swap checks | 43 | chip draft |
| A5 sandwich-panel core passage (X) | 44 | chip draft |
| A6 partly-failed tower as a lower tier | 45 | chip draft |
| A8 local fallback mode | 46 | chip draft |
| A9 quantum rack, cold space-facing, concept only (X) | 47 | chip draft |
| A3 interlock chain on PPA-3 lifts and PPA-6 robots (X) | 48 | PPA-3 and PPA-6 addenda |
| A4 site-level cold store | 49 | PPA-4 and PPA-2 addenda |
| A10 energy return packs as swap packs, concept only (X) | 50 | PPA-5 and PPA-1 addenda |
| A7 six standard ratings by default; distinct per-tier optional | 51 | chip draft  |
| A13 four Gen-1 levers, one run | 40 (result added) | sims, 31.8 |


### 31.8 Sim results for the picks (engineering estimates; model results, not product ratings)

**A13, Gen-1 relief levers at 8,192 / 12,288 / 16,384 bits.** Run on a copy of the merged model, with the four levers of item R40 applied only where the model has a term. The baseline reproduced the saved run exactly. Result: **Gen-1 (today's DRAM, C1 cooling) does not become thermally feasible at any of the three widths, in any line (C, M, P), at any site count, with any lever or all four together** (0 of 135 in every case). The 30 C loop is already the baseline, so it is not a further lever. Two-sided cooling (about 4 C colder inlet equivalent) and the predictive setpoint from the activity signal move the margin by about 7.5 points at 8,192 bits, 11 points at 12,288, and 15 points at 16,384 (Private line), and at 8,192 bits the Commercial line comes within about 2.6 points of the 10% spare it needs. The thermosyphon and the foam-glass shield have no term in the model, so they get no credit; this is a limit of the model, not a finding that they do nothing. The real lever in the model is the in-stack cooling class: C2 makes 8,192 feasible in all lines, C3 makes 12,288 feasible, and 16,384 bits needs C4 (or C3 with all four levers, Commercial line only). Those classes are already the Gen-1 near and ceiling horizons.

**A7, few standard tower ratings versus every tier distinct.** Existing model data only (12 cells x C/M/P = 36 tower configs, 30 distinct widths today: 12 in Gen-1 and 18 in Gen-2). Three ratings per generation (PPA-6's three) costs about 11% to 13% of throughput on a weighted basis and up to 42% to 67% on a few configs. Six ratings per generation (12 pools instead of 30) costs about 1.8% (Gen-1) and 0.8% (Gen-2) weighted, rounding only down so heat does not rise (within 0.2 margin points). Cost per tower or SKU and a spare-rate policy are not in the files, so the cost saving is not estimated. **The pick (17 Nov 2026): six standard ratings per generation by default, with a fully distinct per-tier build kept as an optional client choice (item 51).** No new physics sim was needed for the pick; the A7 numbers above are the saved run.

## 32. CPU and quantum combo pass: the pieces joined for the open CPU and quantum problems (content pass, pending the pick)

Added 18 Nov 2026, after project asked: “. 💛” This section only joins pieces already on record: the recorded words, or pieces in the draft files (Sections 3-31 of this written concept and claims draft v11, read only). It adds no processor core, instruction set, arithmetic unit, cache rule, clock tree, qubit, error-correction method, fridge, quantum memory, quantum sensor, single-photon source or detector, or quantum key link. Classical optical gating is not quantum. Items marked T are already in the drafts and are listed to show the role. Items marked J are new joins. Every item is tagged "content pass, pending the pick". Nothing here is a claim. Military stays generic and held for counsel. Quantum and cryogenic items are held for counsel export review. Recipes and settings stay trade secrets. Nuclear is not part of this section. The full list, with the flagged weak joins, is in `fresh-sim-2026-11-16/CPU-QUANTUM-COMBO-PASS-2026-11-18.md`.

### 32.1 P1 Core: fetch, decode, run

**32-1. Instruction feed over the optical memory link.** [T; basis W; flags K1] Instructions come from the towers over the optical memory links into the processor. The links replace wires between memory and processor. *Source:* Computing package: a processor plus the memory towers (16 Nov 2026, : 'Yes, run a CPU sim'): “Yes, run a CPU sim” [claim 14; CONCEPT §26; Use 8]; Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]; Prism paths with angles (12 Nov 2026): “.” [CONCEPT §§3-9; claims 10, 32]; HoldGate: side/top latch holds a value until it changes (12 Nov 2026): “” [claims 1-3, 15-20]. *Tradeoff:* This is the feed path only. The part that reads, decodes and runs instructions is not the yet. *Status:* content pass, pending the pick.

**32-2. Open or licensed core inside the package.** [T; basis W; flags none] The core itself is an open or licensed core inside the package. The package works with it today. the core is the stated wish, with no design words yet. *Source:* Computing package: a processor plus the memory towers (16 Nov 2026, : 'Yes, run a CPU sim'): “Yes, run a CPU sim” [claim 14; CONCEPT §26; Use 8]; The intent for a better CPU (16 Nov 2026): “” [CONCEPT §26 (package only); claims 14, 137]. *Tradeoff:* Use 8 and claim 14 keep core logic unchanged. The words show intent only. *Status:* content pass, pending the pick.

**32-3. Activity signal steers package power and heat.** [T; basis W; flags N] The activity signal tells the controller what changed on the feed link, so cooling and job placement can follow it. *Source:* HoldGate: side/top latch holds a value until it changes (12 Nov 2026): “” [claims 1-3, 15-20]; Pulsed / change-only light gated by the latch (13 Nov 2026): “” [claims 4-6, 169; CONCEPT §23.15]; Activity signal from the latches; rack signal, three levels (16 Nov 2026): “[logB-4067]” [claims 7-9, 85-86]. *Tradeoff:* It steers power and heat for the package. It does not decode anything. *Status:* content pass, pending the pick.

**32-4. Feed link width matched to core size.** [T; basis W; flags N] One lane to 16,384 bits. A core at any size can have a feed link at a matching size. *Source:* Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]; Scale: smallest to largest, down to components (17 Nov 2026): “.” [claims 184-195; CONCEPT §28]; Hollow core (power, speed, heat, wires) (17 Nov 2026): “Hollow should help power, speed, heat” [claims 56, 125, 161]. *Tradeoff:* Width sets feed bandwidth only. *Status:* content pass, pending the pick.

**32-5. No-fan cooling and power for the core package.** [T; basis W; flags N] No-fan package cooling, a pump on heat plus power, flood-gate valves, and dropping the biggest power cost serve whatever core sits inside. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Pump driven by heat plus regular power (17 Nov 2026): “?” [claims 159-161, 166-168, 173-174]; Flood-gate (gravity) movement of gas, liquid, solid or powder (17 Nov 2026): “” [claims 150-151, 162-164]; Drop what costs the most power (17 Nov 2026): “.” [claims 169-172]; Cooling and power supply at the racks; cooling classes (16 Nov 2026 (afternoon)): “.” [CONCEPT §23.20, §31.8 (classes C1-C5)]. *Tradeoff:* Cooling and power only. The core is untouched. *Status:* content pass, pending the pick.

### 32.2 P2 Math unit (ALU)

**32-6. Operands travel over the optical feed link.** [T; basis W; flags K1] A normal electronic math unit inside the core gets its numbers over the optical feed link. *Source:* Computing package: a processor plus the memory towers (16 Nov 2026, : 'Yes, run a CPU sim'): “Yes, run a CPU sim” [claim 14; CONCEPT §26; Use 8]; Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]; Prism paths with angles (12 Nov 2026): “.” [CONCEPT §§3-9; claims 10, 32]. *Tradeoff:* Transport only. *Status:* content pass, pending the pick.

### 32.3 P3 Cache levels and registers

**32-7. Latch as the nearest, fastest level.** [T; basis W; flags K1, O] The top or receiving-end latch holds a value until it changes. That is the fast buffer, the nearest level. *Source:* HoldGate: side/top latch holds a value until it changes (12 Nov 2026): “” [claims 1-3, 15-20]; Latch placements; receiving end with the hub tile preferred (16 Nov 2026, 5:28 PM and): “[card@1721]” [claims 15-20]; Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]. *Tradeoff:* Optical latches and optical caches are published. The edge is hold-until-change that keeps the light dark. *Status:* content pass, pending the pick.

**32-8. Tower as the bulk level.** [T; basis W; flags K1] The memory tower is the bulk level under the latch. *Source:* Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]; Computing package: a processor plus the memory towers (16 Nov 2026, : 'Yes, run a CPU sim'): “Yes, run a CPU sim” [claim 14; CONCEPT §26; Use 8]. *Tradeoff:* Capacity levels only. *Status:* content pass, pending the pick.

**32-9. Levels by placement: on, beside, standalone.** [J; basis W; flags K1, N] Three placements already named: standalone stack, stack on the processor, stack beside the processor. They give near, middle and far levels by distance. *Source:* Latch placements; receiving end with the hub tile preferred (16 Nov 2026, 5:28 PM and): “[card@1721]” [claims 15-20]; Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]; Scale: smallest to largest, down to components (17 Nov 2026): “.” [claims 184-195; CONCEPT §28]. *Tradeoff:* Placements are in CONCEPT §22. Calling them levels is a join, not yet in the drafts. *Status:* content pass, pending the pick.

### 32.4 P4 Core clock

**32-10. Latch aligns unequal paths to a common reference.** [T; basis W; flags K1] The latch lines up bits that arrive over unequal paths to one common timing reference. *Source:* HoldGate: side/top latch holds a value until it changes (12 Nov 2026): “” [claims 1-3, 15-20]; Top latch for perfect timing (12 Nov 2026): “” [claim 18 (deskew to a common timing reference)]. *Tradeoff:* The latch needs a reference. The source of that reference is not in the words. *Status:* content pass, pending the pick.

**32-11. Early gate times the light.** [T; basis W; flags N] The gate opens one window before a predicted change. Light fires on that timing window and not otherwise. *Source:* Open the gate one window early (17 Nov 2026): “.” [claims 21, 169-172]; Pulsed / change-only light gated by the latch (13 Nov 2026): “” [claims 4-6, 169; CONCEPT §23.15]. *Tradeoff:* This times the links. It is not a core clock. *Status:* content pass, pending the pick.

**32-12. Shutter or cycler sets gate timing.** [T; basis W; flags N] Shutters and the cycling element open and close at set speeds, lengths and sizes. They time the gate. *Source:* Shutters and a cycling element (eye-test machine) (17 Nov 2026): “” [claims 144-145, 156, 170-172]; Open the gate one window early (17 Nov 2026): “.” [claims 21, 169-172]. *Tradeoff:* Mechanical, MEMS or electro-optic. Speed limits are physics, not yet measured here. *Status:* content pass, pending the pick.

**32-13. Short path, faster firing and bounces tune arrival time.** [T; basis W; flags N] Short path, faster firing and bounces tune arrival times. *Source:* TwinPath: short path and long path by bit value (12 Nov 2026): “.” [claims 10, 137, 145]; Faster-firing light on the short path (12 Nov 2026): “” [claims 171-172]; Bounces add delay on the short or long path (12 Nov 2026): “.” [CONCEPT §9.4]. *Tradeoff:* Timing of the memory path only. *Status:* content pass, pending the pick.

### 32.5 P5 Fan space: further use

**32-14. Pump or micro-assist in the freed fan volume.** [T; basis W; flags none] A pump or hollow-core micro-assist in the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Room to spare: save power or charge the top piece (16 Nov 2026 (afternoon)): “?” [claim 197]; Pump driven by heat plus regular power (17 Nov 2026): “?” [claims 159-161, 166-168, 173-174]; Hollow core (power, speed, heat, wires) (17 Nov 2026): “Hollow should help power, speed, heat” [claims 56, 125, 161]. *Tradeoff:* Claim 197 already lists it. *Status:* content pass, pending the pick.

**32-15. Heat-to-energy path in the freed volume.** [T; basis W; flags N] A heat-to-energy recovery path in the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Room to spare: save power or charge the top piece (16 Nov 2026 (afternoon)): “?” [claim 197]; Absorb and reuse the heat as energy (16 Nov 2026 (afternoon)): “?” [claims 85, 174, 197]. *Tradeoff:* Claim 197 lists it. Yield not measured. *Status:* content pass, pending the pick.

**32-16. Power or charge the top piece.** [T; basis W; flags none] Charge or power the top piece of the tower from the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Room to spare: save power or charge the top piece (16 Nov 2026 (afternoon)): “?” [claim 197]. *Tradeoff:* Claim 197 lists it. *Status:* content pass, pending the pick.

**32-17. Extra tower or lane in the freed volume.** [T; basis W; flags none] One more tower or optical lane in the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Towers; widths down to a single light lane (17 Nov 2026): “.” [claims 13, 14, 48-52, 191, 193-195]. *Tradeoff:* Claim 197 lists it. *Status:* content pass, pending the pick.

**32-18. Shutter, cycler or flood gate in the freed volume.** [T; basis W; flags none] A shutter, cycler or flood gate in the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Shutters and a cycling element (eye-test machine) (17 Nov 2026): “” [claims 144-145, 156, 170-172]; Flood-gate (gravity) movement of gas, liquid, solid or powder (17 Nov 2026): “” [claims 150-151, 162-164]. *Tradeoff:* Claim 197 lists it. *Status:* content pass, pending the pick.

**32-19. Battery or storage device in the freed volume.** [J; basis W; flags N] A battery or storage device in the freed volume, as a hold-up store. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Battery or storage device; heat/power loop; reverse so heat feeds storage (17 Nov 2026, (also and)): “” [claims 85, 125; CONCEPT §24.1 item 13]; Room to spare: save power or charge the top piece (16 Nov 2026 (afternoon)): “?” [claim 197]. *Tradeoff:* The words say battery or storage device. Placing it in the fan volume is a join. *Status:* content pass, pending the pick.

**32-20. Heat store and heat-and-power loop in the freed volume.** [J; basis W; flags N] A heat store and a loop where one side feeds heat and one feeds power. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Battery or storage device; heat/power loop; reverse so heat feeds storage (17 Nov 2026, (also and)): “” [claims 85, 125; CONCEPT §24.1 item 13]; Absorb and reuse the heat as energy (16 Nov 2026 (afternoon)): “?” [claims 85, 174, 197]. *Tradeoff:* The loop words are from and. Size and gain not measured. *Status:* content pass, pending the pick.

**32-21. Magnetic shielding in the freed volume.** [J; basis W; flags N, TS] Magnetic shielding material where a magnet-using pump or bearing sits near latches or detectors. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Magnets: four uses, shielding options, store or convert the field, spinning and power lines (17 Nov 2026, (also, and)): “?” [claim 88; idea log to; FRESH-SIM-REPORT.md part 34]; Materials genus, ceramic, pykrete, insulation, foil covers (16 Nov 2026 (afternoon); 12 Nov; 17 Nov): “” [claims 141-142, 204; CONCEPT §23.17]. *Tradeoff:* Which shield and how thick are test items. Recipes stay secret. *Status:* content pass, pending the pick.

**32-22. Outboard insulation blocks in the freed volume.** [T; basis W; flags I, N] Closed-cell insulation blocks, outboard only, in the freed volume. *Source:* No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]; Materials genus, ceramic, pykrete, insulation, foil covers (16 Nov 2026 (afternoon); 12 Nov; 17 Nov): “” [claims 141-142, 204; CONCEPT §23.17]; Shapes: alphabet and keyboard, honeycomb, leaf veins, golden ratio, egg and shell (17 Nov 2026): “Also perhaps golden ratios if that helps” [claims 113, 115, 116, 127-129, 153]. *Tradeoff:* From PPA-3 and §31 item 3. Never inboard where coolant and light run. *Status:* content pass, pending the pick.

### 32.6 P6 Qubit

**32-23. Rack around someone else's qubits.** [T; basis W; flags Q, K1, X] A control, memory, timing and cooling rack around someone else's qubits, with no fan. *Source:* Quantum control racks as a use (place of use only) (17 Nov 2026): “” [CONCEPT §24.1 item 24, §29; claim 198]; Computing package: a processor plus the memory towers (16 Nov 2026, : 'Yes, run a CPU sim'): “Yes, run a CPU sim” [claim 14; CONCEPT §26; Use 8]; Pump driven by heat plus regular power (17 Nov 2026): “?” [claims 159-161, 166-168, 173-174]; Flood-gate (gravity) movement of gas, liquid, solid or powder (17 Nov 2026): “” [claims 150-151, 162-164]; No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]. *Tradeoff:* No qubit is described. Optical-fibre control of qubits is published art. *Status:* content pass, pending the pick.

### 32.8 P8 Cold fridge (cryostat)

**32-24. Path and latches run cold next to a cryogenic system.** [T; basis D/W; flags Q, I, X, N] The path and latches run cold next to a cryogenic computer, with the honest limits already written. *Source:* Cryogenic operation of the stack or the path and latches (CONCEPT §11.4, §29; honest limits written there; draft piece); Quantum control racks as a use (place of use only) (17 Nov 2026): “” [CONCEPT §24.1 item 24, §29; claim 198]. *Tradeoff:* The cold stage is someone else's. *Status:* content pass, pending the pick.

**32-25. Pumps and flood gates cool the warm side.** [T; basis W; flags Q, N] Pumps, flood gates and hollow core cool the warm electronics around the cold system. *Source:* Pump driven by heat plus regular power (17 Nov 2026): “?” [claims 159-161, 166-168, 173-174]; Flood-gate (gravity) movement of gas, liquid, solid or powder (17 Nov 2026): “” [claims 150-151, 162-164]; Hollow core (power, speed, heat, wires) (17 Nov 2026): “Hollow should help power, speed, heat” [claims 56, 125, 161]; Cooling and power supply at the racks; cooling classes (16 Nov 2026 (afternoon)): “.” [CONCEPT §23.20, §31.8 (classes C1-C5)]; No fan; use that space for other stuff (17 Nov 2026): “.” [claims 196-197, 199]. *Tradeoff:* Warm side only. *Status:* content pass, pending the pick.

**32-26. Cold, space-facing site, concept only.** [T; basis P/W; flags Q, X, N] Put the rack in a cold, space-facing setting so the radiator faces deep space. Concept only (the A9 pick). *Source:* A4/A9 picks: fibre-ice cold store; quantum rack cold and space-facing, concept only (17 Nov 2026): “A9: add as a concept only” [CONCEPT §31 items 47 and 49]; Radiator and vacuum like outer space (16 Nov 2026, 10:43 PM and): “” [claims 81, 86-87, 189]; Climates and enclosures (16 Nov 2026): “.” [claims 81-84]. *Tradeoff:* A radiator alone reaches tens of kelvin at best. JWST's passive radiators sit near 35-40 K. Millikelvin still needs a fridge stage. *Status:* content pass, pending the pick.

**32-27. Site-level cold store for the warm-side loop.** [T; basis P/W; flags Q, N] A site-level fibre-ice cold store as a heat sink for the warm-side loop, in cold regions (the A4 pick). *Source:* A4/A9 picks: fibre-ice cold store; quantum rack cold and space-facing, concept only (17 Nov 2026): “A9: add as a concept only” [CONCEPT §31 items 47 and 49]; Materials genus, ceramic, pykrete, insulation, foil covers (16 Nov 2026 (afternoon); 12 Nov; 17 Nov): “” [claims 141-142, 204; CONCEPT §23.17]. *Tradeoff:* Near freezing, not cryogenic. *Status:* content pass, pending the pick.

### 32.9 P9 Quantum tech beyond qubits

**32-28. Control and readout data paths for a quantum rack.** [T; basis W; flags Q, K1, X] Control and readout rack: the classical paths, hold-until-change, early gate, shutters and activity signal as control and data paths. *Source:* Quantum control racks as a use (place of use only) (17 Nov 2026): “” [CONCEPT §24.1 item 24, §29; claim 198]; TwinPath: short path and long path by bit value (12 Nov 2026): “.” [claims 10, 137, 145]; HoldGate: side/top latch holds a value until it changes (12 Nov 2026): “” [claims 1-3, 15-20]; Open the gate one window early (17 Nov 2026): “.” [claims 21, 169-172]; Shutters and a cycling element (eye-test machine) (17 Nov 2026): “” [claims 144-145, 156, 170-172]; Activity signal from the latches; rack signal, three levels (16 Nov 2026): “[logB-4067]” [claims 7-9, 85-86]. *Tradeoff:* Use only. Optical fibre control and readout of qubits is published. The edge must come from HoldGate, TwinPath or gating. *Status:* content pass, pending the pick.

**32-29. Gated or pulsed classical light sources.** [T; basis W; flags Q, K1] Photon sources: gated or pulsed sources, tray lasers with rack backup, gas laser or pure light named in the words. These are classical sources fired in windows. *Source:* Pulsed / change-only light gated by the latch (13 Nov 2026): “” [claims 4-6, 169; CONCEPT §23.15]; Open the gate one window early (17 Nov 2026): “.” [claims 21, 169-172]; Other light sources: gas laser, pure light, tray lasers plus rack backup (16 Nov 2026 (afternoon)): “?” [claims 4-6, 77; CONCEPT §19]. *Tradeoff:* Single-photon and entangled-pair sources are not the. *Status:* content pass, pending the pick.

### 32.10 Status

Content pass only. Pending the pick. No sims, drawings or claims were run or changed. Claims v9, v10 and v11 are untouched. Open problems for the owner are in `CPU-OPEN-PROBLEMS-2026-11-18.md`. Nothing filed, sent, paid or contacted.

---

## 33. Space, size and recombine pass: component optima, fill, places and ladder (content pass, pending the pick)

Added 18 November 2026, after project asked (12:58 AM, 12:59 AM and) to check every component for optimal amounts, sizes, shapes, materials and positions, to use space perfectly, to confirm all climates, space and C / M / P, and to recombine from the smallest part to the full system with more slots, tiers, gens and levels as needed. Full text: `fresh-sim-2026-11-16/SPACE-AND-RECOMBINE-PASS-2026-11-18.md`; report `FULL-REPORT-2026-11-18.md`. Everything below is an **engineering estimate from saved or new model runs**, tagged "content pass, pending the pick". Items marked *optional-found option* become the only when selection open them. No claims were edited. The 28 new joins of §32 are the pick of 18 Nov 2026 ("inventor pick Nov 18") and are folded in by the redo the owner queued, not here.

**33.1 Latch count and place (the HoldGate, 'more latches, the two-way thingy').** One latch per lane at the receiving end plus one hub tile per tile group is the best count in the saved runs. Two per lane never beats it at its own best settings and loses up to 20.7% on the Private line. Extra latch sets inside the tower fit the heat margin (at least 10 full-width sets per tower on the Private line) and each adds 0.005 pJ/b. *Source:* 12 Nov 6:30 PM, 16 Nov 5:24 PM and 6:18 PM, 17 Nov.

**33.2 Gates (the latch-driven laser gating).** One gate per lane is best for bursty traffic; random traffic saves under 3%. A shared gate for a group helps only if lanes change together (not measured). *Source:* 13 Nov.

**33.3 Endpoint area and tiles (optional-found options R1, R2).** Size the endpoint area per line (C, M, P): 5 of 36 saved builds gain, mean 9.4%, max 16.0%. Use a tile ladder of 6.25 / 12.5 / 25 / 50 mm2: mean round-up extra area 4.1% to 42.3%. Charge spare-lane area (5% C and P, 20% M); 13 builds need more area when spares are charged. *Source:* 16 Nov 5:28 PM (hub tile, endpoint tiles), 17 Nov 2:42 PM (scale down to components); the numbers are mine.

**33.4 Tower slot and hollow core (optional-found option R3).** The 121 mm2 column fills 85.9% of the 12.8 x 11 mm HBM4-class slot. A hollow core of 14.1% of the outer area fills it exactly. Model run: +7.9% TB/s against the plain square at Gen-2 ceiling. Hollow-core vertical waveguides are published art (K1). *Source:* 17 Nov 10:38 AM "Hollow should help power, speed, heat".

**33.5 Package edge (optional-found option N12; no direct words of the).** Mix tower orientations along each GPU die edge. Short edge 26.0 mm: 2 towers (1 turned 12.8 mm, 1 turned 11 mm): leftover 1.2 mm = 4.6%. Long edge 30.8 mm: 2 towers (2 turned 12.8 mm, 0 turned 11 mm): leftover 4.2 mm = 13.6%. Gap 1.0 mm is an assumption.

**33.6 Places and C / M / P.** All 12 places x 3 lines x 3 horizons are feasible and keep C <= M <= P (36 of 36). Seven places have no screen row (corrosion, dust, deep pressure, moon surface, radiation dose, shock, winter start-up). *Source:* 16 Nov 10:43 PM, 10:44 PM,.

**33.7 Ladder choices.** Twelve numbered choices N1 to N12 (new tier slots T2.5 and T0, place packs, an Ultra level, Gen-3a/b/c and Gen-4a/b labels, area rule R1, tile rule R2, slot-fill core R3, latch level, gate level, spare-lane level, edge rule) are in the pass file, Part F. None is adopted.

*Source:* 18 Nov 2026 12:58 AM, 12:59 AM, 1:01 AM and, together with the earlier directions cited in each item.

## 34. Heating, cooling and storage media, places and gaps (content pass, pending the pick)

Added 18 November 2026 , after project asked (1:06, 1:08, 1:30, 1:32 and) for a redo of all inventions with heating and cooling media in every form from every category, the 28 joins, all the ideas, and the gaps ('Moon etc'). Everything below is an option for the owner; none is adopted until selection open it. Recipes are held as trade-secret implementation options. Nothing here changes a claim.

**34.1 Media registry (the 1:30 AM words 'gels, liquids, gases, pastes, powders, solids, combos ... every category like organic').** 125 materials in 18 categories and 8 forms, 32,130 filled-paste formulations, 4,544 tower stacks, run through the saved tower model and a tiny-channel model. Known commercial art is flagged (thermal pastes, phase-change packs, liquid-metal interface layers, in-chip liquid cooling).

**34.2 Findings.** The top-path floor is the contact (about 3 mm2K/W), so paste choice barely matters. A 50 to 100 um graphite side wrap instead of 25 um gives about +31% tower heat today (a sizing option). Water in passivated tiny channels is the near-term cavity fluid. Water and CO2 boiling cannot work in 150 um cavities (a vapour-flow cap); only ammonia (toxic) or propane (flammable) boiling passes the saved C5, and R1233zd stays below it. Nanofluids and slurries give no gain. Sodium acetate in foam is the best heat store; zeolite the best heater.

**34.3 Correction.** The earlier class values for water and CO2 boiling (ceiling) were not physical and are replaced by the vapour-flow cap. Logged as fix F6 with F1 to F8 in the stringent check.

**34.4 Places and gaps.** 18 places (14 earlier, Moon equator, Moon pole, Mars, Venus stated not a target) with C <= M <= P kept; screens added for shock, vibration and seismic loads, corrosion, dust, deep-sea pressure, radiation dose and cold start, and for Moon and Mars radiators (dust, night hold, regolith burial as an insulator not a radiator). Remaining unscreened: lightning, fire, flood, hail and ice, biofouling.

**34.5 Choices.** MC1 to MC12 (media-derived classes, organic line, natural-ester coolant, magnetohydrodynamic liquid-metal pumping, phase-change pocket, regolith cover, damping cells, dry-case rule, oil-filled deep case, cold-start pack, place packs, gap-place packs) join N1 to N12. Optional-found; the pick makes them the; counsel decides inventorship.

*Source:* 18 Nov 2026 1:06, 1:08, 1:30, 1:32 and, with the earlier place and climate words cited in each item. Full detail: `HEATING-COOLING-MEDIA-2026-11-18.md`, `REDO-ALL-INVENTIONS-2026-11-18.md`, `FULL-REPORT-REDO-2026-11-18.md`.

## 35. Keys, locks, clocks and overlapping rotating parts (content pass, pending the pick)

Added 18 November 2026 , after project asked  to rerun key and lock and clock principles (Swiss, grandfather), to try rotating parts that overlap so bits, energy, heat, laser light or cooling are passed at the overlaps, in different counts and patterns (three in a triangle, spinning or stationary), all shapes and sizes, then to fold it into everything and redo with checks. Everything below is an option for the owner; none is adopted until selection open it. Existing art is wide and nothing here is claimed as new; counsel decides what is claimable.

**35.1 Principles.** 10 lock principles (pin tumbler, wafer, lever, disc-detainer, combination, warded, rotary plug, indexing, master key, magnetic) and 12 clock principles (verge, anchor and grandfather, Swiss lever with balance wheel and hairspring, gear train, regulator, remontoire, complications, tourbillon, planetary, jewels, self-winding, quartz and MEMS), mapped in analysis to the shutters and cycler, rotating lens wheel, HoldGate, TwinPath, laser gate, the core-clock problem P4, pumps, flood gates, heat exchange and store, magnets, radiator and tamper levels (17 mappings, each tied to the 1:46 AM words and the earlier 17 Nov 11:52 AM and 2:47 PM words).

**35.2 Findings.** Mechanical rotation suits setup, routing, pumping, heat or cooling exchange and slow timing. It cannot gate single bits (shortest window about 45 ns, about 4,500 bit times at 100 Gb/s) or be a GHz core clock (event ceiling about 1.9e8 per second). Overlapping rotors beat a plain copper bar for heat only at large size with solid copper pockets (best 3.8x at 0.3 m). Three rotors in a triangle cannot mesh in one plane; a spinning triangle adds no more than a plain one; rotors at different heights or a sun gear avoid lock-up. A 10 to 20 mm gear pump meets one tower's coolant flow. A heat wheel in the freed fan volume moves about 350 W per 20 K at 0.3 m for about 3 W of fan (model upper limit; air only). Balance wheel is gravity independent; the grandfather pendulum fails in zero g.

**35.3 Fold-in.** Eight part types K33 to K40 added to the inventions registry as choices. Pump efficiency sensitivity: near-term water class 15 to 18 percent lower at pump efficiency 0.25; everything else unchanged. Fixes F9 to F14 logged in the keys document.

**35.4 Choices.** KC1 to KC12 (overlap exchanger at different heights, heat wheel, planetary gear pump with remontoire buffer, disc-detainer aperture stack, balance-wheel or MEMS regulator, cam schedule, counter-rotating pairs, magnetic gear coupling, contactless bearings, spinning carrier, space rotary joint and heat wheel, key-hierarchy levels) join MC1 to MC12 and N1 to N12. Optional-found; the pick makes them the; counsel decides inventorship.

*Source:* 18 Nov 2026, with the earlier words cited in each mapping. Full detail: `KEYS-LOCKS-CLOCKS-2026-11-18.md`, `FULL-REPORT-FINAL-2026-11-18.md`.

## Figure list (files)

- `fig1-stack-side-view.png` / `.svg` — FIG. 1, stack side view
- `fig2-prism-split-bounce.png` / `.svg` — FIG. 2, one prism, 0/1 split and bounce path
- `fig3-timing.png` / `.svg` — FIG. 3, timing
- `fig4-throughput-flip-bounce.png` / `.svg` — FIG. 4, parallel channels, serialized beam, the flip, and short-path bounces
- `fig5-best-mode-block.png` / `.svg` — FIG. 5, preferred-embodiment (best mode) block diagram
- `fig6-hybrid-shaft-edge.png` / `.svg` — FIG. 6, hybrid shaft-to-edge route and shaft-to-edge fan-out (preferred variant)
- `fig7-product-family-tiers.png` / `.svg` — FIG. 7, product-family bandwidth versus interface width, commercial / private / military (Sections 18 and 19; speeds unchanged)
- `fig8a-improved-architecture.png` / `.svg` — FIG. 8(a), improved best-feasible architecture (external comb, fiber to base, few shaft switches, silicon-nitride tower) (Section 19); also the detailed drawing of co-equal preferred placement (1), the standalone stack (Section 22.2)
- `fig8b-family-table.png` / `.svg` — FIG. 8(b), reworked fifteen-version table with estimated in-stack power and relative cost (Section 19)
- `fig8-improved-architecture-family.png` — combined reference copy of FIG. 8(a) and 8(b)
- `fig9a-high-width-bandwidth.png` / `.svg` — FIG. 9(a), high-width family bandwidth versus logical width, with published HBM4E and illustrative 8 TB/s lines (Section 20; now an alternative family)
- `fig9b-high-width-family.png` / `.svg` — FIG. 9(b), high-width fifteen-version table with estimated in-stack power, external laser power, and relative cost (Section 20; now an alternative family)
- `fig10a-highest-width-bandwidth.png` / `.svg` — FIG. 10(a), preferred nine-version family bandwidth versus logical width at 8,192 / 12,288 / 16,384 bits, with published HBM4E and illustrative 8 TB/s lines (Section 21)
- `fig10b-highest-width-family.png` / `.svg` — FIG. 10(b), nine-version table with estimated in-stack power, external laser power under the BF budget, and relative cost (Section 21)
- `fig11a-on-gpu-placement.png` / `.svg` — FIG. 11(a), co-equal preferred placement (2): logic die, interlayer optical die, optical memory stack, off-assembly comb laser (Section 22)
- `fig11b-beside-gpu-fallback.png` / `.svg` — FIG. 11(b), co-equal preferred placement (3): stack and GPU on an interposer, optical hop in place of the PHY, same off-package comb (Section 22; filename kept)
- `fig12-thermal-corrected-family.png` — FIG. 12, Section 23 thermally corrected family: in-stack heat breakdown per version (engineering estimate)
- `fig13-width-vs-heat.png` — FIG. 13, logical width vs in-stack heat at unchanged per-bit rates, with 14,000 and 15,000 bits marked as roadmap (Section 23)
- `fig14-heat-levers.png` — FIG. 14, Section 23.11 heat levers: in-stack heat vs cooling ceiling, before and after two-sided cooling, hybrid bonding and an off-stack switch die (engineering estimate)
- `fig15-lever-combos.png` — FIG. 15, Section 23.13 thermal lever combinations: cooling ceiling, today-DRAM max bandwidth, and number of 2035-family versions feasible (engineering estimate)
- `fig16-max-width.png` — FIG. 16, Section 23.14: (a) maximum feasible width per line (today / 2035 DRAM, S3 / S5) at full lane rates; (b, c) tiered family, Commercial < Military < Private (engineering estimate)
- `fig17-laser-gating.png` — FIG. 17, Section 23.15 latch-coordinated laser gating: package power vs data-change activity for the Premium models (engineering estimate)

- `fig18-placement-on-top-vs-around.png` — FIG. 18, Section 23.16 placement
- `fig19-materials.png` — FIG. 19, Section 23.17 materials
- `fig20-heatreuse-materials.png` — FIG. 20, Section 23.18 heat reuse
- `fig21-lineup.png` — FIG. 21, Section 23.19 lineup
- `lawyer-package/v3/drawings/FIG1–FIG11.png` — patent-style attorney drawing set v3 (Section 23.20)

- `drawings/FIG49.png` / `.svg` — FIG. 49, cheapest / in-between / best-in-slot tiers across Commercial, Military, and Private lines, at already-described scales (Section 30)
- `drawings/FIG50.png` / `.svg` — FIG. 50, five already-supported selling generations; Gen-5 reserved, concept only, no numbers (Section 30)
- `drawings/FIG51.png` / `.svg` — FIG. 51, matrix of which already-described piece improves which already-described build (Section 31)
- `drawings/FIG52.png` / `.svg` — FIG. 52, pieces flowing older to newer, newer to older, sideways, and newer to newer (Section 31)
- `drawings/FIG53.png` / `.svg` — FIG. 53, tower-swap interlock chain, each check on its own channel (Section 31 items 43, 48; picks A2, A3)
- `drawings/FIG54.png` / `.svg` — FIG. 54, local fallback mode for a remote package (Section 31 item 46; pick A8)
- `drawings/FIG55.png` / `.svg` — FIG. 55, sandwich-panel enclosure wall with a core passage (Section 31 item 44; pick A5)
- `drawings/FIG56.png` / `.svg` — FIG. 56, six standard tower ratings per generation by default, every tier distinct as an option (Section 31 item 51; pick A7)
