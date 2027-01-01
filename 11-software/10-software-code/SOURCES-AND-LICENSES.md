# Sources and licenses (for counsel)

Private. Local only. Nothing published, pushed or downloaded for this build. Checked 18 Nov 2026 .

## What the code uses at run time
| Source | URL | License | What was used |
|---|---|---|---|
| Python standard library (3.13): `fractions`, `math`, `random`, `hmac`, `hashlib`, `secrets`, `itertools`, `dataclasses`, `enum`, `bisect`, `heapq`, `argparse`, `json`, `unittest` | https://docs.python.org/3/license.html | PSF License (permissive) | Language and library only; already on the box. |
| NumPy (already installed on the box; not downloaded) | https://numpy.org/doc/stable/license.html | BSD-3-Clause | float32 arithmetic as the vendor-style CPU stand-in. |

## Algorithms (published; implemented from scratch, no code copied)
| Algorithm | Where described | Note |
|---|---|---|
| TwoSum error-free transformation | D. E. Knuth, *The Art of Computer Programming*, vol. 2; S. Rump, "Error-Free Transformations and ill-conditioned problems", https://www.tuhh.de/ti3/paper/rump/Ru09.pdf ; https://accurate-algorithms.readthedocs.io/en/latest/ch04summation.html | Well-known public algorithm, rewritten in `translator/rounding.py` from its three-line definition. |
| Round-half-to-even (ties to even) | IEEE 754 | Standard rule; implemented from the definition. |
| Roman numerals, bijective numeration, Unicode Braille patterns (U+2800 block), Fibonacci/binary/prime numerals | Public-domain mathematics / Unicode standard code chart | Original code (`translator/codes.py`). Only the code-point layout of the 6-dot Braille block is used. |

## Searched, looked at, and NOT used (kept for the record)
| Source | URL | License found | Decision |
|---|---|---|---|
| dokidoki-haniwa/EFT (TwoSum etc., Python) | https://github.com/hanyohanyo820/EFT | MIT | Not used; own implementation written instead. |
| xsum (exact summation, C) | https://github.com/radfordneal/xsum | MIT | Not used. |
| uniaccurate (error-free transforms, Python binding) | https://pypi.org/project/uniaccurate/ | Apache-2.0 | Not used. |
| pybraille / braille packages | https://pypi.org/project/pybraille/ | MIT / Apache-2.0 | Not used. |
| pytest | https://docs.pytest.org/en/stable/license.html | MIT | Not used (not installed; tests use stdlib `unittest`, nothing downloaded). |

## Rules followed
- Only permissive licenses (MIT, BSD, Apache-2.0, PSF). No GPL, LGPL, AGPL, copyleft or unknown-license code anywhere.
- Prefer original code: all modules are written from scratch for this build.
- Vendor-style behaviour is a numpy stand-in. No Nvidia code, headers, libraries or documentation text is included. Counsel should still check the "no vendor code is copied" line (brief, OS-A limits).
- A test (`TestLicenseHygiene`) fails if any module imports something outside the standard library and numpy.
- NumPy wheels from PyPI vendor other components (some under GCC-exception GPL for libgfortran in some wheels, per NumPy's own pyproject). NumPy is used here as an installed, unmodified dependency and is not redistributed in this folder. Counsel: if the stack is ever shipped with NumPy, review NumPy's bundled license files first.
- Searches used only generic terms. No claim text, secrets or design details were put into any search.
- 18 Nov 2026: no new dependencies. The standard-library `secrets` module was added in `swstack/memory.py` (shadow-brain ids). All new code written from scratch; no searches were made.
- 18 Nov 2026: no new dependencies and no searches. New code (`translator/nonnum.py`, mesh policy in `translator/dmz.py`) uses only the standard library (`itertools`, `math`) and was written from scratch.
- 18 Nov 2026: no new dependencies and no web searches. New modules (`commands.py`, `translator/shield.py`, `learning.py`, additions in `open_items.py`, `tiers.py`, `backend.py`) use only the standard library (`hashlib` blake2b, `hmac`, `json`, `os`, `tempfile`, `re`, `collections`, `time`) and were written from scratch. The shield and the unlock token are STAND-IN crypto built on `hashlib`/`hmac`, not a vetted cipher; counsel/security review is needed before any real use. No GPL or copyleft code.
