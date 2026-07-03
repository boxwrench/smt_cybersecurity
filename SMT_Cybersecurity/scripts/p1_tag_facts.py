"""Print empirical facts about P1 tags for the tag dictionary.

Values printed here are OBSERVED in the normal dataset; they are
empirical operating ranges, not engineering limits.
"""
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
normal_file = PROJECT_ROOT / "data" / "raw" / "SWaT_Dataset_Normal_v0.csv"

# The v0 exports sometimes carry an extra banner row above the header.
probe = pd.read_csv(normal_file, nrows=2, header=None)
first_cell = str(probe.iloc[0, 0]).strip().lower()
skiprows = 0 if "timestamp" in first_cell else 1

df = pd.read_csv(normal_file, skiprows=skiprows, low_memory=False)
df.columns = df.columns.str.strip()

p1_tags = ["FIT101", "LIT101", "MV101", "P101", "P102"]
missing = [t for t in p1_tags if t not in df.columns]
assert not missing, f"P1 tags missing from normal data: {missing}"

print(f"rows={len(df)} skiprows={skiprows}")
for tag in p1_tags:
    col = pd.to_numeric(df[tag], errors="coerce")
    uniques = col.dropna().unique()
    if len(uniques) <= 5:
        counts = col.value_counts(dropna=False).to_dict()
        print(f"{tag}: DISCRETE observed_values={sorted(uniques.tolist())} counts={counts}")
    else:
        print(
            f"{tag}: CONTINUOUS min={col.min():.4f} max={col.max():.4f} "
            f"mean={col.mean():.4f} nan={int(col.isna().sum())}"
        )
