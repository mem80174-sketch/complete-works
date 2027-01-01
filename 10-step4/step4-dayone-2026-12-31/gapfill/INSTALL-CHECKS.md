# Software Safety and Install Checks for 3D Flow Sims

Date: December 31, 2026 (America/Los_Angeles)
Rule: the standing security requirement (""). Every candidate package is checked for official source, checksum or signature verification, maintainer history, and OSV vulnerability status before any install.

## Candidates Checked

### 1. OpenFOAM (Debian package openfoam)
- Official source: OpenCFD / OpenFOAM Foundation, packaged in Debian repositories.
- Local availability check: `apt-cache search openfoam` returned no package in the configured apt sources, and the box runs as non-root user `box` (uid=1000) without passwordless sudo.
- OSV query (`https://api.osv.dev/v1/query`, Debian ecosystem, package `openfoam`): HTTP 200, 1 known CVE listed (`DEBIAN-CVE-2025-61982`).
- Decision: NOT installed. Unavailable via signed system apt without root, and building from a third-party GitHub tarball or unverified binary is rejected under the safety rule.

### 2. SU2 (Stanford University Unstructured CFD)
- Official source: SU2 Foundation (GitHub `su2code/SU2`).
- Local availability check: `apt-cache search su2` returned no package in Debian apt, and `pip` is not installed on this box.
- Maintainer and supply-chain check: Installing SU2 would require cloning and compiling third-party C++ dependencies from GitHub without a signed Debian package.
- Decision: NOT installed. Rejected to avoid pulling unverified GitHub build trees onto the box.

### 3. Pre-installed Debian System Toolchain: gcc 14.2.0 + libgomp1 (OpenMP) + Python 3 + NumPy 2.5.5 + SciPy 1.18.1
- Official source: Debian 14 signed system packages (`gcc 4:14.2.0-1`, `libgomp1 14.2.0-19`, `python3-numpy`) and pre-installed Python scientific libraries (`numpy 2.5.5`, `scipy 1.18.1`). No new external download, pip install, or GitHub clone required.
- Package integrity check (`dpkg -V gcc libgomp1 python3-numpy`): exit code 0. Zero binary or library checksum mismatches (only stripped manpages and Debian doc files absent, standard for container images).
- Binary SHA-256 recorded:
  - `/usr/bin/gcc`: `a23ecab8ff08f09ad8c80602c2c5df7f49e09c25905cb8975902e101bf72635f`
  - `/usr/bin/python3`: `889c603f0d17cb54060951bcf4c4f9b8c9ebd9e52b392c70209bbb9755d797d9`
- OSV vulnerability checks (`https://api.osv.dev/v1/query`):
  - `numpy 2.5.5` (PyPI): HTTP 200, 0 vulnerabilities.
  - `scipy 1.18.1` (PyPI): HTTP 200, 0 vulnerabilities.
  - `gcc-14 14.2.0-1` (Debian): HTTP 200, 7 Debian advisories listed for compiler edge cases (`DEBIAN-CVE-2026-102010`, `DEBIAN-CVE-2026-114690`, `DEBIAN-CVE-2026-114691`, `DEBIAN-CVE-2026-115455`, `DEBIAN-CVE-2026-115456`, and 2 related entries); gcc is run strictly on our own local C source files with no untrusted external input.
- Decision: SELECTED. We write, compile, and run a transparent, self-contained 3D finite-volume compressible Euler/Navier-Stokes solver in C (`gcc -O3 -fopenmp`) on all 8 CPU cores, with HLLC Riemann fluxes, MUSCL reconstruction, RK2 time integration, viscous/heat-flux terms, and 3-level grid convergence. Zero third-party code downloaded from GitHub.
