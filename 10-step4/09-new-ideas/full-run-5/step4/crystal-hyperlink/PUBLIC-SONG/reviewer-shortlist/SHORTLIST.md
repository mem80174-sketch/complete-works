# vbench v0.1.0: reviewer shortlist (research and draft only)

Prepared Dec 5, 2026 (PT). Nothing was sent, posted or contacted. Contact routes below are public pages only; no private emails are listed.
Every fact was checked this session against the source URL beside it. "Endorser: likely" means the person has recent arXiv papers in that area. It is NOT confirmed, because arXiv only shows eligibility to the person themself.

## What vbench actually reproduces (from paper.md in 11-software/vbench-repo)
- ALPS I light-shining-through-wall (Ehret et al. 2010, arXiv:1004.1313): twin floor 2.905e-7 vs 2.911e-7 digitised from Fig. 5 (ratio 0.998). Single pass only; no cavity designs.
- NANOGrav 15-yr free spectrum (data: https://zenodo.org/records/8060824, CC-BY 4.0, creator "The NANOGrav Collaboration"): power-law fit amplitude 7.1e-15 and slope 3.12, both inside the published 90% intervals. An agreement test, not a re-derivation.
- Eckel et al. 2018 ring BEC (PRX 8, 021021): scaling checks only. Amplitude and Hubble friction are NOT calibrated.

## Ranked candidates

### 1. Jeffrey S. Hazboun, Assistant Professor, Oregon State University (Physics; leads the "hazgrav" group; NANOGrav member)
- Fit: written hasasia, the PTA sensitivity-curve package (JOSS 2019, MIT license; Hazboun, Romano, Smith): https://joss.theoj.org/papers/10.21105/joss.01775 and https://github.com/Hazboun6/hasasia. The owner co-wrote "A sensitivity curve approach to tuning a pulsar timing array in the detection era" (Baier, Hazboun, Romano; Class. Quantum Grav. 2025): https://arxiv.org/abs/2409.00336. That is the same forecast/sensitivity niche as vbench. The owner is a NANOGrav member, so the NG15 anchor is the field. Prior publications include JOSS.
- Open-source record: hasasia has outside issues opened by others from 2019 to May 2026 (https://github.com/Hazboun6/hasasia/issues); 54 public repos (https://github.com/Hazboun6).
- Active: arXiv papers Jul-Nov 2026, e.g. 2611.31196 (gr-qc, Nov 23, 2026), 2608.00250 (astro-ph.IM, Jul 31, 2026). Affiliation Oregon State since 2022 per INSPIRE: https://inspirehep.net/authors/1272186
- Reach: faculty page https://physics.oregonstate.edu/directory/jeff-hazboun (lists the OSU email and office); group page https://hazgrav.github.io/. No page says "welcomes questions"; that is my read, not a stated policy. The owner is a busy assistant professor, so a reply is not guaranteed.
- Endorser: likely for astro-ph.IM (two astro-ph.IM papers in Jul-Aug 2026) and gr-qc. Not confirmed.

### 2. review D. Spector, Optics Team Leader and Optics Working Group Leader, ALPS II, DESY (Hamburg)
- Fit: ALPS I is the predecessor of ALPS II at DESY. The owner is first author of "Any Light Particle Searches with ALPS II: Description of the first science campaign" (hep-ex, Jan 2026): https://arxiv.org/abs/2601.18684 and of an interferometry paper, https://arxiv.org/abs/2510.14064. ALPS II first science results (PRL, accepted) set |eps| < 2.0e-7 for hidden photons: https://arxiv.org/abs/2512.14110. The ALPS I authors (Ehret et al.) are separate. I did not verify awareness of the 2010 paper.
- Open-source record: not verified. The work is hardware and optics, not public code.
- Active: 2025-2026 papers (see above). Affiliation DESY per INSPIRE: https://inspirehep.net/authors/1670773
- Reach: public DESY group page https://alps.desy.de/our_group/members/dr_reviewer_d_spector/ (lists the DESY email).
- Endorser: likely for hep-ex (first-author hep-ex paper Jan 2026). Not likely for physics.ins-det or astro-ph. Not confirmed.

### 3. Stephen Eckel, Group Leader, Fundamental Thermodynamics Group, NIST (Physical Measurement Laboratory)
- Fit: First author of the ring-BEC paper vbench uses (Eckel, Kumar, Jacobson, Spielman, Campbell, PRX 8, 021021, 2018): https://journals.aps.org/prx/abstract/10.1103/PhysRevX.8.021021. The owner co-authored the 2021 follow-up that measures Hubble attenuation accurately (Banik et al., https://arxiv.org/abs/2107.08097). That is exactly the part vbench does NOT calibrate, so the owner is the person most able to say whether the ring twin is fair.
- Open-source record: co-author of the open-source RF driver (https://arxiv.org/abs/1908.02156; code at https://github.com/JQIamo/aom-driver) and of PyLCP, a Python laser-cooling package (https://pmc.ncbi.nlm.nih.gov/articles/PMC9890571/; https://github.com/JQIamo/pylcp).
- Active: 2026 papers, e.g. https://arxiv.org/abs/2609.09464 (Sep 2026, cond-mat.quant-gas) and https://arxiv.org/abs/2602.06230 (Feb 2026). PECASE 2024.
- Reach: NIST staff page https://nist.gov/people/stephen-eckel (lists NIST contact details). Federal scientist; the current work is vacuum metrology, not analog gravity, so the owner may not engage with this.
- Endorser: unlikely for ins-det or gr-qc (recent papers are cond-mat.quant-gas, physics.atom-ph, quant-ph). Likely only in those areas. Not confirmed.

### 4. William G. Lamb, astrophysicist, Vanderbilt University (INSPIRE); author of ceffyl
- Fit: ceffyl is the engine that fits spectra to the NANOGrav free-spectrum "KDE" data products, the very Zenodo record vbench redistributes. https://github.com/astrolamb/ceffyl ; home https://astrolamb.github.io/ . First author of https://arxiv.org/abs/2511.09659 (gr-qc, Nov 2025).
- Open-source record: ceffyl on pip and conda, 24 GitHub stars; runs NANOGrav analysis pipelines; teaches PTA summer-school materials.
- Active: 2026 NANOGrav papers (e.g. 2609.32306, 2608.09781).
- Reach: personal site and GitHub https://github.com/astrolamb . Caution: the website says Vanderbilt, INSPIRE says Vanderbilt, but the GitHub profile lists University of Birmingham. Check before writing.
- Endorser: likely for gr-qc (first-author gr-qc paper Nov 2025). Not confirmed.

### 5. Ciaran O'Hare, Senior Lecturer, University of Sydney (School of Physics)
- Fit: Runs AxionLimits (https://cajohare.github.io/AxionLimits/; https://github.com/cajohare/AxionLimits), the standard public compilation of axion/dark-photon limits, which includes light-shining-through-wall limits. The site says the owner welcomes corrections and missing limits. Good for a small, specific ask: "does my ALPS I curve match the data file?"
- Active: first-author hep-ph papers Sep 2025, Feb 2026 and Sep 2026 (https://arxiv.org/abs/2609.21444). Faculty page: https://profiles.sydney.edu.au/ciaran.ohare
- Reach: public email is on the AxionLimits page; GitHub issues on the repo.
- Endorser: likely for hep-ph, which is not vbench's category. Not confirmed.

Others considered: Andrea Mitridate (PTArcade, https://arxiv.org/abs/2306.16377; INSPIRE shows the owner moving to Imperial College London in 2026; new-physics focus, so a weaker match). Daniel C. Brotherton (ALPS II data analysis, PhD student; too junior to endorse). project D. Romano (hasasia and sensitivity-curve co-author; senior; reach route not verified). Jeremy Baier (graduate-level co-author; hasasia maintainer issues; not verified as an endorser).

## Recommendation
Top 3, one per anchor, contacted one at a time (not all at once):
1. Hazboun first. The owner covers the tool niche, the NANOGrav anchor, JOSS experience, and is the most likely arXiv endorser (astro-ph.IM).
2. Spector second, for the ALPS anchor.
3. Eckel third, for the ring-BEC anchor, which is vbench's weakest twin.
Back-ups: Lamb (NANOGrav data and gr-qc endorsement), O'Hare (a narrow check of the LSW curve).

## Things the repo and project need to know before the ask (found while researching)
1. JOSS now requires the repo to be public for MORE THAN SIX MONTHS before submission, with active development across that period and evidence of releases, issues and PRs. A repo made public right before submission, or a single code drop, is rejected ("not yet", can resubmit). It also asks for evidence of research impact, and says minor utility or thin packages are not accepted. Sources: https://joss.theoj.org/about and https://joss.readthedocs.io/en/latest/submitting.html . So going public soon starts that clock; the earliest realistic JOSS submission is about six months after public release.
2. JOSS's AI-usage disclosure asks for the tools/models used and their versions, and says AI may not be used for conversation between authors and editors/reviewers. project must write all editor and reviewer replies the owner. The tool/version wording is for project to decide; the paper currently names only "review, project-tooling".
3. arXiv (policy of Jan 21, 2026): institutional email alone no longer qualifies. Without an institutional email project needs a personal endorsement from an established author in the same endorsement domain (physics subclasses such as physics.ins-det are their own domains; astro-ph and gr-qc are domains). Endorsers need papers submitted between 3 months and 5 years ago. arXiv says to endorse people you know or whose paper you have seen, and not to email many endorsers at once. Sources: https://blog.arxiv.org/2026/01/21/attention-authors-updated-endorsement-policy/ and https://info.arxiv.org/help/endorsement.html . So the review conversation should come first; an endorsement ask only after someone has read the work.
4. The ring-BEC twin only checks scaling; Eckel's group has a 2021 paper measuring the Hubble attenuation that vbench says it does not calibrate. A reviewer will likely point to it.
5. The repo is private, so the repo link does not open for a reviewer until project adds their GitHub username as a collaborator.

## Note template (about 170 words; project sends it the owner)

Subject: Could you look over a small open-source calibration toolkit? (vbench)

Hi Dr. [LAST NAME],

I'm the project, an independent researcher in California. I'm not an academic. My ORCID is [REDACTED].

I wrote a small Python package called vbench, with help from an AI assistant that I credit openly in the paper and repo. It builds simple digital twins that are allowed to forecast only after they reproduce a published result, and it reports sensitivity as four numbers that vary only engineering parameters, never physics.

One of its twins reproduces [YOUR PUBLISHED RESULT]. [ONE SENTENCE: what matches, and what the twin does not cover]. The toolkit makes no new-physics claims, and the paper lists its limits.

Would you be willing to look over the repo and the two-page paper, or point me to someone who would? If yes, I'll add you as a collaborator on the private repo; just send me your GitHub username. "This is wrong here" is as useful to me as "looks fine."

Thank you for your time either way.

the project

## Personalized note for the #1 pick (Jeffrey Hazboun)

Subject: Could you look over a small open-source calibration toolkit? (vbench)

Hi Dr. Hazboun,

I'm the project, an independent researcher in California. I'm not an academic. My ORCID is [REDACTED].

I wrote a small Python package called vbench, with help from an AI assistant that I credit openly in the paper and repo. It builds simple digital twins that are allowed to forecast only after they reproduce a published result, and it reports sensitivity as four numbers that vary only engineering parameters, never physics. Your hasasia paper in JOSS is the kind of clear, small, honest software paper I'm aiming for.

One twin fits a power law to the public NANOGrav 15-year free-spectrum data. Its amplitude (7.1e-15) and slope (3.12) fall inside the published 90% intervals. That is an agreement test, not an independent analysis, and it doesn't model anything beyond the free spectrum. vbench makes no new-physics claims, and the paper lists its limits.

Would you be willing to look over the repo and the two-page paper, or point me to someone who would? If yes, I'll add you as a collaborator on the private repo; just send me your GitHub username. "This is wrong here" is as useful to me as "looks fine."

Thank you for your time either way.

the project

## Slot fills for the other picks
- Spector: "...reproduces the ALPS I hidden-photon limit (Ehret et al. 2010). The twin's kinetic-mixing floor is 2.905e-7, within 0.2% of the 2.911e-7 I digitised from the paper's Fig. 5. It is single-pass only and does not model the cavity designs in ALPS II."
- Eckel: "...checks the ring-condensate expansion in your 2018 PRX paper. It is a linear-phonon twin and only checks the phonon-redshift scaling; amplitude and Hubble friction are not calibrated, and I'd value your view on whether it is fair to your result and the 2021 Banik et al. follow-up."
- Lamb: "...fits the NANOGrav 15-year free-spectrum KDE products that ceffyl uses (amplitude 7.1e-15, slope 3.12, inside the published 90% intervals). It is an agreement test only."
- O'Hare (CHECK FIRST that the ALPS I hidden-photon limit is in the dark-photon data files; I only confirmed ALPS appears in the axion-photon LSW plot): "...reproduces the ALPS I limit, to within 0.2% at the floor. Could you tell me if my digitisation matches your data file?"

Privacy check: no address, phone, health, or birth date appears in this file. The AI assistant is named only as "review, project-tooling", as in the paper.
