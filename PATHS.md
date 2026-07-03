# Workspace paths

## Folder map

```text
cybersecurity/
├── README.md
├── PATHS.md
├── Cyber-Physical_Utility_Security_Master_Report.md
├── Cyber-Physical_Utility_Security_Master_Report_Formatted.docx
├── Cyber Threat Rule Development.docx
├── Cyber Threat Rule Development.pdf
├── Public_Industrial_Dataset_Inventory_and_Threat_Coverage_Audit.docx
├── industrial_datasets/
│   ├── README.md
│   └── <dataset profile>.md
├── tools/                # repo-level integrity tooling (CI + pre-push)
├── SMT_Cybersecurity/
│   ├── README.md
│   ├── requirements.txt
│   ├── DATA_PROVENANCE.md
│   ├── data/{raw,processed,samples}/
│   ├── domain_knowledge/
│   ├── docs/
│   ├── notebooks/{local,colab,archive}/
│   ├── references/
│   ├── scripts/
│   └── archive/working_copies/
└── archive/
    ├── README.md
    ├── research/
    ├── prior_exports/
    └── generated/
```

## Path roles

| Path | Role | Canonical? |
|---|---|---|
| Root report files | Current cross-project deliverables | Yes |
| `industrial_datasets/` | Reusable public-dataset profiles | Yes |
| `SMT_Cybersecurity/data/raw/` | Original SWaT inputs | Yes; do not edit in place |
| `SMT_Cybersecurity/data/processed/` | Reproducible or derived outputs | Yes for current derived data |
| `SMT_Cybersecurity/domain_knowledge/` | Domain definitions, invariant specifications, and validation evidence | Yes |
| `SMT_Cybersecurity/notebooks/local/` | Main local analysis notebooks | Yes |
| `SMT_Cybersecurity/notebooks/colab/` | Google Colab variants | Yes for Colab use |
| Any `archive/` path | Historical, superseded, generated, or duplicate material | No |

## Previous paths

| Previous path | Current path |
|---|---|
| `archived research/` | `archive/research/` |
| `Cyber-Physical_Utility_Security_Master_Report.docx` | `archive/prior_exports/Cyber-Physical_Utility_Security_Master_Report.docx` |
| `SMT_Cybersecurity/References/` | `SMT_Cybersecurity/references/` |
| `SMT_Cybersecurity/Hyunwook_Kim_Google_Colab/` | `SMT_Cybersecurity/notebooks/colab/` |
| `SMT_Cybersecurity/Hyunwook_Kim_Python_Code/*.py` | `SMT_Cybersecurity/scripts/` |
| `SMT_Cybersecurity/Hyunwook_Kim_Python_Code/*.ipynb` | `SMT_Cybersecurity/notebooks/local/` |
| SWaT source data at project root or in `Hyunwook_Kim_Python_Code/` | `SMT_Cybersecurity/data/raw/` |
| SWaT generated data in `Hyunwook_Kim_Python_Code/` | `SMT_Cybersecurity/data/processed/` |

The full SWaT mapping and execution guidance are in `SMT_Cybersecurity/README.md`.
