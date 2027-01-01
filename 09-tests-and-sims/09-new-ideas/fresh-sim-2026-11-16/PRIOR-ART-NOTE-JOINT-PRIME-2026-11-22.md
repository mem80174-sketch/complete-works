# Prior-art class note — joint priming / boost (private, for the prior-art phase)

Written: | America/Los_Angeles
PRIVATE. For project and counsel only. NOT A FILING. **No claim text is included. Public searches used physics and protocol-class terms only.**
100% the project. review is not a co-inventor. Nothing filed, paid, or sent.

## Why this note exists

 adds unique row #241 HJOINTPR1: a proximity-activated priming and/or boost emitter on plug-in and screw-in joints. Public near-field coupling, wake-on-approach, connector presence detect, and link training standing alone are public (PJOINTPR1). This note flags those overlaps for the later prior-art phase.

## Search terms actually used (no claim text)

- NFC typical operating distance 4 cm ISO 14443 near-field communication range
- PCIe link training LTSSM time auto-negotiation Ethernet handshake after connector mate hot-plug detect

## Public class pointers (not a clearance opinion)

- Near-field / proximity RF: ISO/IEC 14443 proximity cards; NFC typically about 0-4 cm (Analog Devices NFC overview; GSMA NFC overview 2018; Ars Technica 2011 primer). ISO/IEC 15693 vicinity and some active modes can be longer.
- Connector mating and presence: public hot-plug detect, USB attach detect, PCIe slot presence / receiver detect (TI SNLA415; DenseChip protocol compare).
- Link bring-up after mate: PCIe LTSSM Detect / Polling / Configuration / L0; PCI-SIG Detect timing 20 ms, relaxed to 100 ms for >5 GT/s (2021 ECN). Ethernet auto-negotiation and link training, including published 50 ms TX-disable and 500 ms training-timeout examples (AMD PG292).
- Wake-on-approach is a crowded consumer and industrial class (phones, access, inductive wakeup). Counsel should run a formal search before any claim draft around a pre-mate joint prime.

## Honest takeaway

A pre-mate short-range signal that wakes a port or starts advertising a mode is in a crowded public class. The combination on plug-in and screw-in joints, with cable and/or port, send-to-prime and/or receive-to-boost, optional pin placement, and already-logged pass-through / pin / retention / diode rows, is what is the to consider. Public NFC, hot-plug detect, and link training standing alone are not the. Priming does not, on paper, raise a steady-state bandwidth cap.

Nothing filed.
