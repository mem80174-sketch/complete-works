# PPA-FS-A — Optical memory hold-until-change and value-dependent path system (claims draft)

**DRAFT FOR COUNSEL REVIEW. NOT A FILING. NOT LEGAL ADVICE.** Written:, America/Los_Angeles.
Inventorship: 100% the project. review is not a co-inventor.
Nothing in this file has been filed, sent, paid, or published.
Claim text stays in this private folder. Do not place claim text in any public search.
No trade-secret recipes, no nuclear details, and no sealed-card content are recited.
No unique product names are used. Performance leftovers and unmeasured headlines are not claimed as results.


Supported by existing FIG. 1–56 and, as further support, FIG. 58 and FIG. 60. Counsel may also consult frozen `CLAIMS-DRAFT-v11.md` for additional dependents. This set is the provisional-ready core.

## Claims

**1. (Independent — apparatus.)** An optical memory apparatus comprising:

a storage element configured to hold a data value until the data value is changed;

a detector optically coupled to a light path and coupled to the storage element, the detector configured to receive an optical signal representing an incoming bit; and

a controller configured to compare the incoming bit with the held data value, to update the held data value when the incoming bit differs from the held data value, and to leave the held data value unchanged when the incoming bit does not differ from the held data value.

**2. (Independent — method.)** A method of holding optical memory values, the method comprising:

receiving a sequence of incoming bits represented by optical signals;

for each incoming bit, comparing the incoming bit with a data value held by a storage element;

updating the held data value when the incoming bit differs from the held data value; and

holding the held data value unchanged, without a refresh of the held data value, when the incoming bit does not differ from the held data value.

**3. (Independent — apparatus.)** An optical signaling apparatus comprising:

a storage element configured to hold a data value until the data value is changed;

a light source; and

a controller configured to enable the light source when an incoming bit differs from the held data value and to leave the light source disabled when the incoming bit does not differ from the held data value.

**4. (Independent — apparatus.)** A computing package comprising:

a processor site; and

an optical path system optically coupled to the processor site, the optical path system comprising a first path having a first delay and a second path having a second delay longer than the first delay,

wherein a more frequently occurring value, in a window of bits or by a predetermined assignment, is preferentially assigned to the first path, and a less frequently occurring value is assigned to the second path.

**5. (Independent — method.)** A method of routing values in a computing package, the method comprising:

providing a first optical or signaling path having a first delay and a second path having a second delay longer than the first delay;

determining a more frequently occurring value in a window of bits or by a predetermined assignment; and

assigning the more frequently occurring value preferentially to the first path and a less frequently occurring value to the second path.

**6. (Independent — system.)** A computing system comprising the apparatus of claim 1 and the optical path system of claim 4, wherein the controller is further configured to hold a stored value until a change is detected and to assign values to the first and second paths as recited in claim 4.

**7.** The apparatus of claim 1, wherein the storage element is disposed in a memory tower of a computing package.

**8.** The apparatus of claim 1, wherein the controller is further configured to gate a light source so that the light source is not fired when the incoming bit does not differ from the held data value.

**9.** The apparatus of claim 4, wherein the first path and the second path are a path pair disposed in a package.

**10.** The apparatus of claim 4, wherein the window of bits is a predetermined assignment window.

**11.** The apparatus of claim 4, further comprising a turning element having a silicon face or a mirror-coated face as a primary face, the turning element optically coupled to the first path or the second path.

**12.** The apparatus of claim 4, further comprising a wavelength-splitting element configured to direct different wavelengths onto different lanes.

**13.** The system of claim 6, further comprising a package, a tray, and a rack, the package being disposed on the tray in the rack.

**14.** The apparatus of claim 3, wherein leaving the light source disabled reduces firing of the light source relative to refreshing the held data value on every incoming bit.

**15.** The method of claim 2, further comprising assigning a more frequently occurring held or incoming value to a shorter path and a less frequently occurring value to a longer path.

**16.** The apparatus of claim 1, in combination with a computing package having unequal-delay paths as recited in claim 4.

**17.** The apparatus of claim 4, wherein the first path and the second path are optical paths.

**18.** The apparatus of claim 4, wherein the first path and the second path are electrical signaling paths.

**19.** The system of claim 6, further comprising a detector on at least one of the first path and the second path.

**20.** The method of claim 5, wherein assigning is performed without requiring a refresh of a held value when an incoming bit matches the held value.

**21.** The apparatus of claim 1, wherein the detector is a photodiode or other optical detector of a public class; no new detector device is required by this claim.

**22.** A computing package comprising the apparatus of claim 1, the apparatus of claim 3, and the apparatus of claim 4.


**23.** The apparatus of claim 4, further comprising a small send/receive aperture along a path, configured for optical send or receive at a low energy per transmission, without requiring a new detector device.

**24.** The apparatus of claim 12, or the apparatus of claim 4, wherein more than one wavelength or signaling frequency is used so that incoming work can join a path without a round trip back to an origin.

**25.** The method of claim 5, further comprising joining incoming work onto a path by using more than one wavelength or signaling frequency, without requiring a recycle of that work back to a beginning of the path.

## Notes for counsel (not claim limitations)

Public co-packaged optics and on-chip wavelength multiplexing are crowded standing alone. The intended distinction is the hold-until-change behavior combined with value-dependent unequal-delay paths in this package. Do not add unmeasured performance numbers or trade-secret recipes. Sealed-card content is not recited.

