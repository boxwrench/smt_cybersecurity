# Assumptions and gaps

Use this log for unresolved domain questions and assumptions that affect rule validity. Do not hide an unknown inside a threshold.

| ID | Process stage | Question or assumption | Why it matters | Evidence needed | Owner | Status | Resolution |
|---|---|---|---|---|---|---|---|
| GAP-001 | all | Which SWaT release (original vs A2–A9) do the raw v0 files correspond to, and what do the iTrust licence terms permit? | Every rule's provenance chain roots here; also governs what may ever be committed/shared. See `../DATA_PROVENANCE.md`. | iTrust request records / licence document | Keith | open | |
| GAP-002 | all | Shipped `Normal/Attack` labels vs time-window-derived `Label` disagree on 3859 rows (see `../docs/label_consistency_report.md`). Which source is authoritative per period? | Rule validation cases must not inherit label artifacts; risk of hindsight/leakage. | Joint domain/ML review of disagreement clusters | Keith + ML researchers | open | |
| GAP-003 | all | `data/processed/attack_stats.csv` and `normal_stats.csv` have no generating script in `scripts/`; presumed notebook outputs. | Derived files without recorded lineage cannot be cited as evidence. | Identify or rewrite the generating code | ML researchers | open | |
| GAP-004 | all | `archive/working_copies/List_of_attacks_Final.csv` differs in size from the canonical raw copy (acknowledged in `../README.md`, Archived copies). Which matches the official iTrust attack list? | Attack windows drive labels and the attack-rule matrix. | Comparison against the official iTrust attack list | Keith | open | |
| GAP-005 | P1 | Maintenance, communications-loss, and manual-operation modes may not be observable in the 11-day SWaT dataset. | Rules cannot be validated for unobservable modes; must be recorded as accepted limitations, not silently ignored. | Confirmation from SWaT documentation or iTrust | Keith | researching | |

## Status values

- `open`
- `researching`
- `awaiting_review`
- `resolved`
- `accepted_limitation`
