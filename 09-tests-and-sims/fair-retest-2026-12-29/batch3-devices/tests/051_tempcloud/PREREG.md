# Temp-cloud undo, written before running
System: every inbound action runs in a disposable sandbox, is checked, then committed or rolled back.
Baseline: a standard sandbox with transactional commit and rollback and the same checks.
Metric: damage prevented as a function of the checker's detection rate.
Pass: at least 10 percent less damage than the standard sandbox with the same checker.