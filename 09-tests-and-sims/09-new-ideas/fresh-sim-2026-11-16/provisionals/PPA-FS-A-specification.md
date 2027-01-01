# PPA-FS-A — Short specification (draft)

**DRAFT FOR COUNSEL REVIEW. NOT A FILING. NOT LEGAL ADVICE.** Written:, America/Los_Angeles.
Inventorship: 100% the project. review is not a co-inventor.
Nothing in this file has been filed, sent, paid, or published.
This text stays private. Do not place claim text in any public search.
No trade-secret recipes, no nuclear details, and no sealed-card content are recited.
No unique product names are used in the claims. Unmeasured performance leftovers are not claimed as results.


## Technical field

This disclosure relates to optical or opto-electronic memory and signaling in a computing package, including holding a stored value until that value changes, and routing more frequent values onto a shorter path than less frequent values.

## The invention

the project’s invention is a computing-package memory and path system that does two things together. First, a storage element holds a data value until an incoming bit differs from that value. When the incoming bit matches the held value, the held value is left unchanged and a light source used to write or refresh need not be fired. When the incoming bit differs, the held value is updated. Second, the package provides unequal-delay paths: a more frequently occurring value, in a window of bits or by a predetermined assignment, is preferentially assigned to the shorter path, and a less frequently occurring value is assigned to the longer path.

Public co-packaged optics and ordinary wavelength multiplexing, standing alone, are not the invention. The invention is this hold-until-change behavior combined with value-dependent unequal-delay paths in the same package or system, including a controller that compares, updates or holds, and gates a light source accordingly.

## How it works

A detector receives an optical signal representing an incoming bit and is coupled to a storage element. A controller compares the incoming bit with the held value. On a difference, it updates the held value and may enable a light source. On a match, it leaves the held value unchanged and leaves the light source disabled, so the source is not fired on every bit. The storage element may sit in a memory tower of the package.

Separately or together with that hold behavior, a first path has a shorter delay than a second path. The controller or an assignment function determines the more frequent value in a window, or uses a predetermined assignment, and sends that value down the shorter path. The paths may be optical or electrical. A turning element with a silicon or mirror-coated primary face, and an optional wavelength-splitting block that directs different wavelengths onto different lanes, may be used. A package may sit on a tray in a rack.

Optional embodiments include a small send/receive aperture along a path, and the use of more than one wavelength or signaling frequency so incoming work can join a path without a round trip back to the origin. Those embodiments do not invent a new detector device and do not claim a measured energy-per-bit result.

## Brief description of the drawings

Existing FIG. 1–56 show the preferred package, tray, rack, paths, turning elements, cooling, and related embodiments. FIG. 58 shows a path family in the package. FIG. 60 shows a wavelength split and a boost on a slower wide lane, as support for the optional multi-lane forms. Later figures are not required to understand the core hold-until-change and unequal-path system.

The claims of this provisional are supported by this specification and those figures. A longer frozen claim ladder also exists for counsel in CLAIMS-DRAFT-v11.md; it is not a substitute filing.
