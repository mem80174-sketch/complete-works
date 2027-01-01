# PRIVACY-AUDIT , category level

Scanner: `PRIVACY-SCAN.py` run over PUBLIC-SONG (10,636 files). Result by category (no private terms are spelled out here):

| category | hits | disposition |
|---|---|---|
| private project / master-file references | 2 files | two frozen replication-B files (hash-frozen, left unchanged); flagged for the owner, not edited |
| mechanism-name, power-source and electric-path categories (private-layer terms) | 0 | scrubbed earlier (generic boxcar-gate wording kept in public files; backups kept outside PUBLIC-SONG) |
| credentials / SSN-like / street addresses | 0 | clean |
| email | 14 | third-party addresses inside public datasets and dependency docs (including the dataset README of the lensing tarball); no personal addresses |
| phone | 1 file | CODATA table digits, false positive |
| birth/age | 5 | catalog/dependency text, false positives |
| private-layer reference | 14 files | the public docs mention that a sealed private layer exists (hashes only); no contents |

Other checks: sealed keys (blind injection, drive-response, walker, QUANTUM-FISSION, CLOCK-ENTANGLE twin keys) are in the private layer, mode 600; only SHA-256 hashes are public. Two older public salt key files in twin-results were noticed and flagged. No source, flux, dose, shielding, handling or acquisition numbers appear in the late modules (none were used). Nothing was posted or sent.
