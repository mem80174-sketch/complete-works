# FREE RELIGIOUS TEXTS AS A STEP-4b KNOB , 2026-11-20 11:14 (America/Los_Angeles)

The words : ""

**Framing.** Source material only; no claims about the texts. Only public-domain texts were used (no copyrighted or licensed translations): Bible (King James Version), Koran (tr. Rodwell, 1861), Bhagavad-Gita (tr. Edwin Arnold, 1885), Dhammapada (tr. Max Mueller, 1881), Tao Teh King (tr. James Legge, 1891), from the Project Gutenberg mirror gutenberg.pglaf.org (the main Gutenberg site was down for maintenance; other texts could not be fetched this run, so 'all' is 5 texts, not every religious text). Licence header/footer stripped; files kept in `lang/corpus/`. Measured on the real texts; tests 6/6 pass (`lang/s4b_religious.py`).

## 1. Compression (MEASURED; compressed / original)

| Text | Bytes | zlib | lzma |
|---|---|---|---|
| Bible (KJV) | 4,336,577 | 0.315 | 0.238 |
| Koran (Rodwell 1861) | 1,114,245 | 0.367 | 0.289 |
| Bhagavad-Gita (Arnold 1885) | 124,269 | 0.407 | 0.369 |
| Dhammapada (Mueller 1881) | 66,856 | 0.350 | 0.321 |
| Tao Teh King (Legge 1891) | 59,204 | 0.378 | 0.353 |
| the repo text | 351,662 | 0.306 | 0.256 |

## 2. Cross-mapping: preset-dictionary compression (MEASURED; lower = better)

| Target | Dictionary | Ratio |
|---|---|---|
| repo sample | dict none | 0.480 |
| repo sample | dict the repo | 0.377 |
| repo sample | dict all religious | 0.462 |
| repo sample | dict KJV | 0.468 |
| Dhammapada sample | dict none | 0.404 |
| Dhammapada sample | dict the repo | 0.394 |
| Dhammapada sample | dict all religious | 0.362 |
| Dhammapada sample | dict KJV | 0.384 |

Reading: a dictionary from the religious texts helps compress OTHER religious text (Dhammapada 0.404 -> 0.362) but barely helps the real system's own text (0.480 -> 0.462); the repo text as the dictionary does far better there (0.377). Cross-mapping helps only within the same kind of text.

## 3. Decoy / goal-chase realism (MEASURED with a simple trigram attacker)

| Case | Attacker training lines | AUC: religious lines vs the real system's text | Control: real vs real |
|---|---|---|---|
| worst | 2000 | 1.000 | 0.540 |
| mid | 500 | 1.000 | 0.513 |
| best | 100 | 0.999 | 0.550 |

Reading: even a 100-line trigram attacker separates these texts from the real system's text almost perfectly (AUC about 1.0 vs 0.51-0.55 for real-vs-real). So they must NOT be used inside mirror-houses / decoys that are meant to look like the real deployment. Where 'looking real' does not matter (puzzle text, riddles, goal-chase 'rainbow' content, maze labels), they add variety.

## 4. Puzzle / maze / goal-chase variety (stand-in)

Diversity (MEASURED): Bible (KJV): vocabulary 12,555 words, 5,190 distinct trigrams; Koran (Rodwell 1861): vocabulary 9,858 words, 8,355 distinct trigrams; Bhagavad-Gita (Arnold 1885): vocabulary 3,685 words, 5,767 distinct trigrams; Dhammapada (Mueller 1881): vocabulary 1,838 words, 4,728 distinct trigrams; Tao Teh King (Legge 1891): vocabulary 1,925 words, 4,334 distinct trigrams. Adding these 5 texts as content families on top of the 16 language families: attacker busy time x2.19 -> x2.30 / x2.81 -> x2.95 / x3.94 -> x4.13 (worst / mid / best, about +5%, stand-in formula). Small.

## 5. Verdict

| Use | Helped? |
|---|---|
| Compression of the real system's data | No (own-text dictionary is much better) |
| Cross-mapping / dictionary for religious or archaic text | Yes, modestly (about 10% smaller) |
| Mirror-house / deployment-like decoys | No: instantly recognisable (AUC about 1.0) |
| Puzzle / riddle / goal-chase content where realism is not needed | Small gain (about +5% busy time, stand-in) |
| Security / keys | No (same rule as scripts: 0 bits against an attacker who knows the scheme) |

Nuclear side: nothing transfers beyond the language note (private folder).
