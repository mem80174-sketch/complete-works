# SKIPPED-AND-LOW-RANKED 

CONFIDENTIAL. the project, sole inventor. Not filed, not sent, not paid, not published. Generated.

Skipped pairs: 0. Nothing was dropped. The low items below stay selectable and are listed with the reason.

## Low-ranked options (kept, with reason)
- Raising pressure in the ion trap (B2): NO-GO by physics; lower pressure is the useful direction.
- Fluids, gels and pastes around trapped ions (B13): NO-GO (needs UHV). They stay listed for photonic or spin hosts.
- FP4-E2M1 alone for wide-range data: loses about 98% of tiny values in the wide case.
- One global loss-scale for wide-spread data: no better than plain FP8.
- Catch-net on wide-spread data: zero loss but about 24 bits/value. Use it only on narrow data.
- On-chip radio as the default route: rarely beats optical on energy, and it sits in the broad microwave band. Kept selectable.
- Own ISA alone (no compat layer): lowest ecosystem score. The hybrid is better.
- Optical trapping of ions: research only, short holds.
- Superconducting qubit as first try: needs mK and makes heat at scale (point). Kept for comparison.

## Low cross pairs (GPU x qubit groups, score <=1)
FMT->QCOLD=0, FMT->QFEED=0, FMT->QION=0, FMT->QLAY=0, FMT->QTRAP=0, FMT->QVAC=0, FMT->ROUTE=0, FMT->SUPER=0, FMT->SYL=0, ISA->MEM=0, ISA->QCOLD=0, ISA->QFEED=0, ISA->QION=0, ISA->QLAY=0, ISA->QTRAP=0, ISA->QVAC=0, ISA->ROUTE=0, ISA->SUPER=0, MEM->ISA=0, MEM->QCOLD=0, MEM->QFEED=0, MEM->QION=0, MEM->QLAY=0, MEM->QQEC=0, MEM->QTRAP=0, MEM->QVAC=0, MEM->SYL=0, QCOLD->FMT=0, QCOLD->ISA=0, QCOLD->MEM=0, QCOLD->QION=0, QCOLD->QLAY=0, QCOLD->QQEC=0, QCOLD->QTRAP=0, QCOLD->ROUTE=0, QCOLD->SYL=0, QFEED->FMT=0, QFEED->ISA=0, QFEED->MEM=0, QFEED->QION=0, QFEED->QLAY=0, QFEED->QQEC=0, QFEED->QTRAP=0, QFEED->QVAC=0, QFEED->ROUTE=0, QFEED->SYL=0, QION->FMT=0, QION->ISA=0, QION->MEM=0, QION->QCOLD=0, QION->QFEED=0, QION->QQEC=0, QION->ROUTE=0, QION->SUPER=0, QION->SYL=0, QLAY->FMT=0, QLAY->ISA=0, QLAY->MEM=0, QLAY->QCOLD=0, QLAY->QFEED=0, QLAY->QQEC=0, QLAY->QVAC=0, QLAY->SUPER=0, QLAY->SYL=0, QQEC->MEM=0, QQEC->QCOLD=0, QQEC->QFEED=0, QQEC->QION=0, QQEC->QLAY=0, QQEC->QTRAP=0, QQEC->QVAC=0, QQEC->ROUTE=0, QQEC->SUPER=0, QTRAP->FMT=0, QTRAP->ISA=0, QTRAP->MEM=0, QTRAP->QCOLD=0, QTRAP->QFEED=0, QTRAP->QQEC=0, QTRAP->QVAC=0, QTRAP->SUPER=0, QTRAP->SYL=0, QVAC->FMT=0, QVAC->ISA=0, QVAC->MEM=0, QVAC->QFEED=0, QVAC->QLAY=0, QVAC->QQEC=0, QVAC->QTRAP=0, QVAC->ROUTE=0, QVAC->SUPER=0, QVAC->SYL=0, ROUTE->FMT=0, ROUTE->ISA=0, ROUTE->QCOLD=0, ROUTE->QFEED=0, ROUTE->QION=0, ROUTE->QQEC=0, ROUTE->QVAC=0, ROUTE->SYL=0, SUPER->FMT=0, SUPER->ISA=0, SUPER->QION=0, SUPER->QLAY=0, SUPER->QQEC=0, SUPER->QTRAP=0, SUPER->QVAC=0, SYL->FMT=0, SYL->MEM=0, SYL->QCOLD=0, SYL->QFEED=0, SYL->QION=0, SYL->QLAY=0, SYL->QTRAP=0, SYL->QVAC=0, SYL->ROUTE=0

## Viable cross pairs (>=3)
FMT->ISA=4, FMT->MEM=3, ISA->FMT=4, ISA->QQEC=3, ISA->SYL=5, MEM->FMT=3, MEM->ROUTE=4, MEM->SUPER=5, QCOLD->QFEED=3, QCOLD->QVAC=4, QCOLD->SUPER=3, QFEED->QCOLD=3, QFEED->SUPER=4, QION->QLAY=5, QION->QTRAP=5, QION->QVAC=5, QLAY->QION=5, QLAY->QTRAP=4, QLAY->ROUTE=3, QQEC->ISA=3, QQEC->SYL=3, QTRAP->QION=5, QTRAP->QLAY=4, QTRAP->ROUTE=4, QVAC->QCOLD=4, QVAC->QION=5, ROUTE->MEM=4, ROUTE->QLAY=3, ROUTE->QTRAP=4, ROUTE->SUPER=5, SUPER->MEM=5, SUPER->QCOLD=3, SUPER->QFEED=4, SUPER->ROUTE=5, SUPER->SYL=5, SYL->ISA=5, SYL->QQEC=3, SYL->SUPER=5