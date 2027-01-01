# PPA-FS-C — Short specification (draft)

**DRAFT FOR COUNSEL REVIEW. NOT A FILING. NOT LEGAL ADVICE.** Written:, America/Los_Angeles.
Inventorship: 100% the project. review is not a co-inventor.
Nothing in this file has been filed, sent, paid, or published.
This text stays private. Do not place claim text in any public search.
No trade-secret recipes, no nuclear details, and no sealed-card content are recited.
No unique product names are used in the claims. Unmeasured performance leftovers are not claimed as results.


## Technical field

This disclosure relates to path arrangements in a computing package or rack, including multiple path geometries, placement of an element at a tightest node, and branching through a switchable midpoint.

## The invention

The invention is a path system for a computing package or rack that combines three arrangements, which may be used together or in subsets. First, a path family: path pairs, stacked paths, a rotated stack as an alternate, a tall or thick lane, and a stacked-bridge lane. Second, a loss-map placement: among nodes along a path, a selected element is placed at a tightest node, and lane sizes are matched to spots along the path; a smaller unit may sit at a condense point. Third, a branching fabric: a trunk, a switchable midpoint, branches, and a depot, optionally with a control-layer interface.

Public on-chip wavelength multiplexing and folded optical fabrics, standing alone, are not the invention. The invention is this path-family geometry plus tightest-node placement plus a midpoint switch and depot in this package or rack, optionally with value-dependent short and long assignment as described in PPA-FS-A.

## How it works

Path pairs and stacks carry traffic through the package. A stack may be rotated as an alternate orientation. A tall lane and a stacked-bridge lane provide further geometries. A map of nodes identifies an example tightest node, where a selected element is placed, and lanes are sized narrow, mid, or wide as examples. A trunk reaches a switchable midpoint that fans into branches and a depot. An optional wavelength-splitting block may direct wavelengths onto different lanes, with an optional boost on a slower wide lane. An optional control layer, described more fully in PPA-FS-F, may command the midpoint and the depot.

## Further embodiments 

The path system may further include, as combinations in this system only, a composed capacity-increase arrangement using already-described path elements — additional path pairs, a wider or open lane, a stacked or tall lane, and branching from a trunk — without a measured path-capacity result; a reconfigurable displacement array of pins or a displaceable granular medium to change which lanes or nodes are used; and a central circulation hub of a selected shape, including an octagon as an example and not a required shape, that receives incoming traffic, circulates it internally by rotation or by a field-driven circulation that does not require a physically spinning body, and exits onto sized straight pathways to the branches or the depot. Circulation does not create energy. Public parallelism, packing, pin-impression or sand-drawing toys, rotary distributors, traffic roundabouts, star couplers, and conveyor belts standing alone are not the invention.

## Brief description of the drawings

FIG. 58 shows the path family. FIG. 60 shows wavelength split and a boost on a wide lane. FIG. 62 shows the loss-map, the element at the tightest node, lane sizes, and a smaller unit at a condense point. FIG. 63 shows the trunk, midpoint switch, branches, depot, and a generic control-layer block.
