# All-things map

Shared map of the inventions and recorded combinations, so later tests stop dropping them.

- ITEMS.csv: one row per item. kind = dossier, catalog item, sub-idea, candidate, knob, pick, material.
  parent / mapped_dossier tie catalog items, sub-ideas, knobs, picks and materials to a dossier.
  private = yes marks trade-secret or private-folder items; their detail is only in private/ITEMS-PRIVATE.csv.
  weapon_excluded = yes (178, N3) means names only; parts (186) means weapon-delivery parts stay names only.
  supplies / needs are keyword tags, a rough guide only.
- LINKS.csv: pairings stored both ways. link_type = works_with, dossier_names, his_message (message id cited),
  message_map_tag (optional tagging of the messages, weaker), contains, registry_knob/pick/material, standing_lever.
- lookup.py 16 | lookup.py LightGate [--all]: recorded partners both ways plus standing levers.
- lookup.py --check <batch dir or screen csv> [--for 16]: fails if a recorded partner is screened out
  (or, for markdown screens, not screened in) or one exclusion reason is pasted across 8 or more items.
- COMBOS-OWED.csv: recorded partners and standing levers in t01-review, t02, t03, t04, t06 that were dropped or only noted.
  Only Works with, the-message and standing-lever links were used, plus hand review (owed_review.py).

Rebuild: python3 build_items.py && python3 build_knobs.py && python3 write_items.py && python3 build_links.py && python3 owed_candidates.py && python3 build_owed.py
Limits: 193 registry knobs/picks/materials could not be mapped to a dossier. Message pairings rely on name aliases,
so pairings described without naming the inventions are only caught through MESSAGE-MAP tags.
