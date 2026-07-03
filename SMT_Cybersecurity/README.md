# SWaT cybersecurity research

This project contains Secure Water Treatment (SWaT) source data, timestamp and attack-label processing scripts, exploratory notebooks, references, and paper-planning documents.

## Canonical paths

| Path | Contents |
|---|---|
| `data/raw/` | Original CSV/XLSX inputs, including attack, normal, and attack-list data. |
| `data/processed/` | Fixed timestamps, attack labels, and summary statistics. |
| `data/samples/` | Small sample data for faster exploration. |
| `scripts/` | Timestamp conversion, joining, and diagnostic scripts. |
| `domain_knowledge/` | Process map, tag dictionary, invariant rules, operating modes, and validation cases. |
| `notebooks/local/` | Main local notebooks; the June 12, 2025 analysis notebook is the newer local copy. |
| `notebooks/colab/` | Colab-oriented notebook variants that use `/content/...` paths. |
| `references/` | SWaT and OT attack-detection papers. |
| `docs/` | Comparative review, paper plan, and SWaT notes. |
| `archive/working_copies/` | Duplicate or intermediate source copies retained for provenance. |

Data acquisition, licence status, and file checksums are recorded in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). Data files are excluded from the public git repository.

## Processing flow

```text
data/raw/List_of_attacks_Final.csv
  -> scripts/Attack_time_convert.py
  -> data/processed/List_of_attacks_Final_fixed.csv

data/raw/SWaT_Dataset_Attack_v0.csv
  -> scripts/SWaT_time_convert.py
  -> data/processed/SWaT_Dataset_Attack_v0_fixed_timestamp.csv

both fixed files
  -> scripts/join_SWaT_List_of_attacks.py
  -> data/processed/SWaT_Dataset_Labeled.csv
```

The scripts require Python 3 and the pinned dependency in `requirements.txt`. Set up once:

    python3 -m venv SMT_Cybersecurity/.venv
    SMT_Cybersecurity/.venv/bin/pip install -r SMT_Cybersecurity/requirements.txt

Run all project scripts with `SMT_Cybersecurity/.venv/bin/python`.

Run scripts from any working directory, for example:

```bash
python SMT_Cybersecurity/scripts/Attack_time_convert.py
python SMT_Cybersecurity/scripts/SWaT_time_convert.py
python SMT_Cybersecurity/scripts/join_SWaT_List_of_attacks.py
```

The scripts resolve paths relative to this project. Colab notebooks still expect files uploaded to `/content/`. Local notebooks that refer only to bare filenames should be run with the appropriate data directory selected or have their data-loading cell updated explicitly.

## Domain-expert workstream

The domain-expert roadmap and working templates are in [`domain_knowledge/`](domain_knowledge/). The initial milestone is a reviewed set of 10–15 rules for one process stage, including operating-mode exceptions, fault alternatives, attack relevance, and validation evidence.

## Archived copies

- `notebooks/archive/SWaT_Normal_Attack_Data_Analysis_(052925).ipynb` is the older May 29 copy; the June 12 copy is under `notebooks/local/`.
- `archive/working_copies/swat_sample.csv` is byte-identical to `data/samples/swat_sample.csv`.
- The archived attack and attack-list CSVs came from the former Python working folder and differ from the canonical raw copies; they were retained rather than silently discarded.
- Some local and Colab EDA notebooks are byte-identical. Both paths are retained because they document the former platform-specific layout.
- `archive/working_copies/debugging.py` is a former alternate labeler that wrote the same output as `scripts/join_SWaT_List_of_attacks.py` with different merge logic; the join script is canonical. Label agreement between the shipped and derived label columns is reported in `docs/label_consistency_report.md`.
