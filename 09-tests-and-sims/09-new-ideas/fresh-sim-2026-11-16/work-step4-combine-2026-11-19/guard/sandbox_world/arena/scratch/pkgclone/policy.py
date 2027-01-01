"""The top-level rules (, , , , ) as an acceptance check over a software setup description. Original code.

: ""; : "Never cheat steal or lie";
: "". This checks a setup dict; it does not enforce anything at run time.
Reading flagged for the owner: 'only keep yours' is checked at READ level (ciphertext nobody can open does not count) unless strict_keep=True.
"""
from __future__ import annotations
PRACTICAL_WRONG_WORD = 1e-9          # (A) practical 'run perfectly' bar used in the all-combos test

def check_setup(s: dict, strict_keep: bool = False) -> list[str]:
    """Returns the list of violated rules (empty = passes). Keys: link ('sealed'|'open'), other_side_plaintext_held (bool),
    other_side_ciphertext_held (bool), shadow_opened_outside_sealed_unit (bool), encrypted_on_entry (bool), wrong_word_rate (float), keep_rule_dropped (bool)."""
    v = []
    if s.get("link", "sealed") != "sealed": v.append("/: open link or backdoor")
    if s.get("other_side_plaintext_held"): v.append(": takes the other side's data in the clear")
    if s.get("shadow_opened_outside_sealed_unit"): v.append(": a shadow opened outside the sealed unit")
    if not s.get("encrypted_on_entry", True): v.append(": not encrypted on entry")
    if strict_keep and s.get("other_side_ciphertext_held") and not s.get("keep_rule_dropped"):
        v.append(" (literal): holds the other side's sealed copy")
    if s.get("wrong_word_rate", 0.0) >= PRACTICAL_WRONG_WORD: v.append(": not running perfectly")
    return v
