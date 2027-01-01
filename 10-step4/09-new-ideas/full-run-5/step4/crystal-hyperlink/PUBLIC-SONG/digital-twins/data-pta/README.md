# PTA data (not redistributed here; 5+ GB)

`pta_fit.py` (EPTA) and `pta_fit2.py` (IPTA, PPTA) expect this layout under `data-pta/`:

- `epta/DR2full_hd_fs`, `DR2new_hd_fs`, `DR2full+_hd_fs`, `DR2new+_hd_fs`, `DR2full_hd_pl`, `DR2new_hd_pl`: tarballs from Zenodo record 8091568 (EPTA DR2 chains, CC-BY 4.0), extracted (`rangezip.py` can read single members of a remote zip via HTTP Range).
- `ipta/x/iptadr2-free_spec_CP/`: `iptadr2-free_spec_CP.tgz` from Zenodo record 5787557 (IPTA DR2 free-spectrum chain, CC-BY 4.0; md5 checked against the record), extracted.
- `ppta/PPTA-DR3/`: `git clone --depth 1 https://github.com/danielreardon/PPTA-DR3.git` (commit fdbe6eb1c86d4c6cf2f1f518711e44ad1a9fd3fa); uses `analysis_codes/data/all/chains/`. The repository has no LICENSE file: analysis use only, do not redistribute.

Zenodo returns 403 to browser-like User-Agents; use plain curl/urllib. Results: `../twin-results/pta_epta_fit.json`, `pta_ppta_ipta_fit.json`.
