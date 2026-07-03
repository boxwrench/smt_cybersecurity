# HAI and HAIEnd Datasets

- **Domain**: Hybrid industrial process testbed combining a boiler, turbine, water‑treatment unit and hardware‑in‑the‑loop simulation.
- **Description**: The **HAI** testbed consists of four interconnected processes controlled by Emerson Ovation DCS, GE Mark VIe, Siemens S7‑300 PLCs and a dSPACE SCALEXIO system【484131758292116†L315-L339】.  The datasets (versions 20.07, 21.03, 22.04 and 23.05) provide multivariate time‑series CSV files in which each row contains a timestamp, process variable measurements and attack labels.  Later versions replaced process‑specific labels with a column identifying the attack target asset【484131758292116†L323-L341】.  **HAIEnd** extends the dataset by recording internal control‑logic tags (e.g., Ovation and Mark VIe rungs) and provides a NetworkX graph describing controller topology【484131758292116†L404-L423】.
- **Key features**:
  * Multiple releases with continuous normal operation and labelled attack segments.
  * Data sampled at 1‑second resolution across hundreds of sensor and actuator tags.
  * Additional graphs and control‑logic data in the HAIEnd dataset【484131758292116†L404-L423】.
  * Git LFS repository; each dataset version is versioned in Git.
- **Access**: Publicly available via GitHub (`icsdataset/hai`).  Large files are stored using Git LFS; cloning requires `git lfs install` and may consume significant storage.