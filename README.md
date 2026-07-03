# Cybersecurity research workspace

This folder contains current utility-cybersecurity reports, reusable industrial-dataset research, and the SWaT analysis project. Start with the current deliverables below; older inputs and superseded exports are retained under `archive/`.

## Current deliverables

| Deliverable | Preferred file | Notes |
|---|---|---|
| Utility security master report | [Formatted Word report](Cyber-Physical_Utility_Security_Master_Report_Formatted.docx) | Current formatted Word export. |
| Master report source | [Markdown source](Cyber-Physical_Utility_Security_Master_Report.md) | Editable source and normalized citations. |
| Cyber threat rule development | [PDF](<Cyber Threat Rule Development.pdf>) | PDF for reading; the adjacent `.docx` is editable. |
| Dataset inventory and threat-coverage audit | [Word report](Public_Industrial_Dataset_Inventory_and_Threat_Coverage_Audit.docx) | Supporting dataset and ATT&CK-for-ICS audit. |

“Current” identifies the preferred workspace copy. It does not imply that time-sensitive claims have been reverified after the date stated inside each report.

## Active research areas

- [`industrial_datasets/`](industrial_datasets/) — concise profiles of public OT and industrial datasets.
- [`SMT_Cybersecurity/`](SMT_Cybersecurity/) — SWaT data, notebooks, scripts, references, and project documents.
- [`archive/`](archive/) — prior research, superseded exports, generated artifacts, and non-canonical working copies.

See [PATHS.md](PATHS.md) for the complete folder map and old-to-new path changes.

## What is not in this repository — and why

This is the public face of a workspace whose primary dataset cannot be
redistributed. Deliberately excluded from version control:

| Excluded | Reason |
|---|---|
| `SMT_Cybersecurity/data/` (raw, processed, samples) | SWaT is distributed by iTrust (SUTD) on a request-only basis under a usage licence. Request access at the iTrust dataset portal; provenance and checksums of our local copies are recorded in [`SMT_Cybersecurity/DATA_PROVENANCE.md`](SMT_Cybersecurity/DATA_PROVENANCE.md). |
| `SMT_Cybersecurity/notebooks/` | Saved notebook outputs embed SWaT data excerpts. |
| `SMT_Cybersecurity/references/*.pdf` | Published third-party papers (copyright). Citations appear inline in the domain-knowledge artifacts. |
| `SMT_Cybersecurity/docs/*.docx` | Unpublished team working documents. |
| `archive/`, `SMT_Cybersecurity/archive/` | Non-canonical historical copies, some containing data. |

Paths in project documentation may reference these local-only folders; that
is expected. To reproduce the data pipeline you need your own licensed SWaT
copy placed under `SMT_Cybersecurity/data/raw/` with matching checksums.

## Organization rules

1. Keep only navigation files and current cross-project deliverables at the root.
2. Put project-specific data, notebooks, scripts, references, and documents inside that project.
3. Treat `data/raw/` as immutable input. Write derived files to `data/processed/`.
4. Move superseded but potentially useful material to `archive/`; do not use archived copies as the source of truth.
5. Do not retain generated caches such as `__pycache__` in active folders.
6. When moving a canonical file, update `PATHS.md` and any executable path references in the same change.
7. After cloning, run `git config core.hooksPath .githooks` so the pre-push integrity check is active; CI runs the same check on every push and PR.

## License

Code is MIT-licensed ([LICENSE](LICENSE)); documentation and domain-knowledge
artifacts are CC BY 4.0 ([LICENSE-docs.md](LICENSE-docs.md)). The SWaT dataset
is not part of this repository and is governed solely by the iTrust usage
licence.
