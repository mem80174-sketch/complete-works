# vbench public-repository file list

Prepared 5 December 2026, after the pre-release double check. This is a list of exactly the files that would go into a public GitHub repository named `vbench` under the account [REDACTED]. No repository was created, and nothing was published or submitted.

**24 files, 2,512,894 bytes (2.40 MiB) in total.** One file is larger than 1 MB: `src/vbench/data/ng15_hd_ceffyl/density.npy` (2,400,128 bytes (2.29 MiB)), which is redistributed NANOGrav data under CC-BY 4.0 (see `src/vbench/data/NOTICE.md`). There are no PDFs or large caches in this list.

## Top-level items

- `.gitignore`
- `CITATION.cff`
- `LICENSE`
- `README.md`
- `paper.bib`
- `paper.md`
- `pyproject.toml`
- `src/` (the Python package and bundled data)
- `tests/` (13 tests in four files)

## File-by-file list

| Path | Size | What it is |
|---|---|---|
| `.gitignore` | 214 bytes | Ignore rules so virtual environments, Python caches, and build outputs are not committed. |
| `CITATION.cff` | 1,157 bytes (1.1 KiB) | Citation file for the software: title, version 0.1.0, MIT licence, the project, ORCID, affiliation, and the credit line in the abstract. |
| `LICENSE` | 1,075 bytes (1.0 KiB) | MIT licence, copyright holder the project, year 2026. |
| `README.md` | 4,635 bytes (4.5 KiB) | What the package is, how to install and run the tests from the repository root, a short usage example, and data/licence notes. |
| `paper.bib` | 1,863 bytes (1.8 KiB) | Bibliography for the short paper: seven entries, each with a DOI. |
| `paper.md` | 6,482 bytes (6.3 KiB) | Short Journal of Open Source Software-format paper (Summary, Statement of need, State of the field, Software design, Research impact, Limitations, AI usage disclosure, Acknowledgements, References). |
| `pyproject.toml` | 715 bytes | Python package metadata (name vbench, version 0.1.0, author name only with no email, MIT licence, NumPy and SciPy dependencies, test extra, packaged data files). |
| `src/vbench/__init__.py` | 241 bytes | Package initialiser and version string 0.1.0. |
| `src/vbench/analysis.py` | 1,289 bytes (1.3 KiB) | Look-elsewhere (global five-sigma) helper and minimum-detectable-coupling helpers. |
| `src/vbench/data/NOTICE.md` | 1,200 bytes (1.2 KiB) | Attribution and licence notice for the bundled NANOGrav arrays (CC-BY 4.0, Zenodo 8060824) and the digitised ALPS I curve. |
| `src/vbench/data/alps1_fig5_digitised.csv` | 1,523 bytes (1.5 KiB) | Numerical reading of the lower boundary of the ALPS region in Ehret et al. 2010 Fig. 5 (not a copy of the figure). |
| `src/vbench/data/ng15_hd_ceffyl/bandwidths.npy` | 368 bytes | NANOGrav 15-yr HD free-spectrum KDE bandwidths array, copied unchanged from Zenodo 8060824. |
| `src/vbench/data/ng15_hd_ceffyl/density.npy` | 2,400,128 bytes (2.29 MiB) | NANOGrav 15-yr HD free-spectrum KDE density array, copied unchanged from Zenodo 8060824. This is the only file larger than 1 MB (2,400,128 bytes, about 2.29 MiB). |
| `src/vbench/data/ng15_hd_ceffyl/freqs.npy` | 368 bytes | NANOGrav 15-yr HD free-spectrum frequencies array, copied unchanged from Zenodo 8060824. |
| `src/vbench/data/ng15_hd_ceffyl/log10rhogrid.npy` | 80,128 bytes (78.2 KiB) | NANOGrav 15-yr HD free-spectrum log10-rho grid, copied unchanged from Zenodo 8060824. |
| `src/vbench/lsw.py` | 2,600 bytes (2.5 KiB) | Light-shining-through-wall hidden-photon twin of ALPS I. |
| `src/vbench/ng15.py` | 2,581 bytes (2.5 KiB) | Pulsar-timing spectral pipeline twin that fits the public NANOGrav 15-yr Hellings–Downs free spectrum. |
| `src/vbench/noise.py` | 517 bytes | Standard noise forms (thermal, shot, flicker, phonon occupation). |
| `src/vbench/ringbec.py` | 2,884 bytes (2.8 KiB) | Expanding ring Bose–Einstein condensate twin (analog, calibrated-scaling). |
| `src/vbench/scoring.py` | 663 bytes | Four-number scoring (PAPER / WORST / NORMAL / BEST). |
| `tests/test_alps1.py` | 893 bytes | Five tests of the ALPS I / light-shining-through-wall twin (floor, four-number order, scaling, curve above the floor, shape vs the digitised figure). |
| `tests/test_analysis.py` | 532 bytes | Three tests of the analysis helpers (trial-count threshold, integration scaling, NOT SCORED when a spec is missing). |
| `tests/test_eckel2018.py` | 523 bytes | Three tests of the ring-condensate twin (rim speed, frequency-ratio exponent, phonon quanta after expansion). |
| `tests/test_ng15.py` | 315 bytes | Two tests of the NANOGrav pipeline twin (free-spectrum fit inside published 90% intervals, fixed-slope amplitude). |

## Left out of the public list

- Python caches (`__pycache__/`, `.pytest_cache/`) and any `build/` or `*.egg-info/` folders created by a local install. These are also listed in `.gitignore`.
- The working citation-check log, which had an internal label in its title. It was moved out of the package to `CITATION-CHECK-vbench.md` in the parent folder and is not part of the public list.

