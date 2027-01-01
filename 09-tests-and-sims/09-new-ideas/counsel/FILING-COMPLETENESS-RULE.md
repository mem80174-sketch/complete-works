# FILING-COMPLETENESS-RULE (standing rule, the words ; template check)
Logged Sat Nov 28, 2026 (PT). Content only. Nothing filed, sent, paid, contacted or unsealed.

## the words (verbatim)
: " parts "
: 
: "."

## The rule
EVERY filing (any new provisional, any nonprovisional, any continuation or update that adds a design) must carry ALL of:
1. A FULL PARTS LIST for every apparatus it describes: one row per part, with a reference numeral that matches the drawings.
2. SUB-ASSEMBLIES named as their own parts (what they contain, where they sit).
3. ASSEMBLY STEPS IN ORDER (numbered, which step first, which parts each step uses), plus a note of which steps may be reordered.
4. DRAWINGS OF THE ASSEMBLY (assembled view, exploded view or step-sequence view) whose numerals match the parts list.
5. Tier labels / embodiments, dimensions and materials as examples, not limits (the PPA-20 convention).
Checked before anything is handed to counsel: run `FILING-COMPLETENESS-CHECK` (below). A filing that fails any of 1-4 is marked INCOMPLETE and is not called ready.
Every new run that registers an invention must add its parts, sub-assemblies and assembly order to the "build detail" row for that invention (today: see FILING-UPDATE candidates). Optional never decides to skip this; project may waive it only in the words.

## Template: PPA-20 (PPA-20A and PPA-20B drafts, unfiled) DOES have it. Use its structure.
Checked by reading both draft specs (20A: 25 pp; 20B: 10 pp; "NOT FILED" per their READMEs). Structure to copy, per invention:
- Title line: "N. <invention> (application 64/xxx,xxx)" so each section ties to one filing.
- Section 1 "Conventions": five-column parts table = Ref. (numeral used in the related drawings) / Part / Where it goes / What it does / Made of or kind (examples, not limits). Ranges inclusive; "about" = plus or minus 10 percent; figures marked as design estimates, not test results; non-safety steps may be reordered.
- One intro sentence for the whole assembly (what the thing is and which FIGs show it).
- Parts table(s), grouped by sub-assembly (e.g. 20A sec 8 has 12 tables, about 170 rows; sec 2 about 48 rows).
- "Assembly order" paragraph or numbered steps (1)...(n) or S1...Sn, naming parts by numeral (e.g. 20B: "Mount cone 842 behind opening 840; fit door 844 ...").
- Materials line, then tier labels (C / M / P embodiments).
- "9./8. Combinations" section and optional claims (build-method claims).
Gaps in the PPA-20 template itself (fix before it is used as the model; content only): (a) neither draft has NEW drawings (v0.1 says "no drawings"); the rule needs assembly/exploded drawings. (b) 20B parts lists are thin (13 to 30 rows; FS-F control layer about 9 rows, no table) vs 20A sec 8 (about 170). (c) 20B numerals (842, 844 ...) are only in 20B text because the filed FS-A..G specs carry almost no numerals (1 to 37 numeral-word hits each): counsel should confirm the numerals are supported by drawings. (d) PPA-20 covers 13 of the 18; PPA-14, 15, 16, 17, 18 have no section.

## FILING-COMPLETENESS-CHECK (what to run on any draft)
For each apparatus: (1) parts table present with five columns; (2) every numeral in drawings is in the table and vice versa; (3) sub-assemblies listed; (4) assembly steps numbered, each naming parts; (5) at least one assembly drawing or exploded or step-sequence figure; (6) embodiments/tier labels; (7) software items (PPA-14/15 type): module list = parts list, load/start order = assembly order, block diagram = assembly drawing.
