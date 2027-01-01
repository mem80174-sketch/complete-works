# HoldGate and TwinPath retest, written before running
HoldGate: a stored cell is rewritten only when its own bit changes. Compare the same cell across successive tokens, not neighboring bits of one word.
Baselines: rewrite every bit; data-comparison write (known); Flip-N-Write (known).
TwinPath: if two unequal paths already exist, compare frequency assignment with random assignment and with sending everything on the short path.
Pass: at least 10 percent fewer writes than the best known write scheme, or 10 percent lower mean delay than the best routing on the same paths.
Validation: identical successive values give zero writes.
