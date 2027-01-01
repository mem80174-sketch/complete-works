# LEAK AUDIT — #385 secret-free draft (2026-12-02)

Checked: 01-SPECIFICATION, 02-CLAIMS, 03-FIGURES, 04-ABSTRACT, 06-COVER-NOTE (the note is for counsel and names the project goal verbatim, see below).

Method: (1) term scan; (2) 7-word-phrase overlap against all 966 text/JSON/CSV files in trade-secrets-private/ and in 09-new-ideas/full-run-/sealed/.

Results:
- Phrase overlap with any trade-secret or sealed file: **0 hits**.
- Terms absent from the patent text: Syldrun, guard/observer internals (#302), Möbius maps, sealed lists, sim figures (tokens/min, bystander-identity odds, deepfake-learner accuracy), health, personal details, counsel.

Removed or kept out (by design):
1. Every Syldrun name and internal; the learning observer / guard (#302): replaced by "a control layer".
2. Möbius maps (trade secret): not mentioned.
3. All sim figures (30960/4644/1548 tokens per minute; 1e-2 to 1e-8 bystander odds; 0.529-0.706 deepfake accuracy): left out. No performance figure appears.
4. Compute-block and archive-room (#87) placements, tier labels, internal knob names (HAIVIS-*, PAIVISION1/HAIVISION1): left out. Removed the knob names from the spec header after the scan found them.
5. the discussion of government surveillance, and everything about health or the disability matter: left out.
6. The end-goal sentence names Syldrun, so it is NOT in the spec; the spec says it generically ([0009]). The verbatim sentence appears only in the cover note, for counsel.

Residual risk for counsel: the gates are described at the level of function, not the sealed implementation; whether that is enough to enable the claims is an open question (see cover note). "guard" appears only inside the word "safeguard".
