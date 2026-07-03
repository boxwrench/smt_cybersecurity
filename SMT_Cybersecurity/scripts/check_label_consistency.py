"""Cross-check the shipped SWaT label column against the derived Label.

Writes docs/label_consistency_report.md. Reports disagreements verbatim;
explaining them is a joint domain/ML review task, not this script's job.
"""
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
labeled_file = PROJECT_ROOT / "data" / "processed" / "SWaT_Dataset_Labeled.csv"
report_file = PROJECT_ROOT / "docs" / "label_consistency_report.md"

df = pd.read_csv(labeled_file, low_memory=False)
df.columns = df.columns.str.strip()

required = {"Timestamp", "Normal/Attack", "Label"}
missing = required - set(df.columns)
assert not missing, f"Missing required columns: {missing}"
assert len(df) > 400_000, f"Unexpectedly small dataset: {len(df)} rows"

df["shipped_raw"] = df["Normal/Attack"].astype(str)
df["shipped_norm"] = (
    df["shipped_raw"].str.replace(" ", "", regex=False).str.strip().str.lower()
)
df["derived_norm"] = df["Label"].astype(str).str.strip().str.lower()

unique_shipped = sorted(df["shipped_raw"].unique().tolist())
crosstab = pd.crosstab(df["shipped_raw"], df["Label"], dropna=False)
n_disagree = int((df["shipped_norm"] != df["derived_norm"]).sum())

disagree = df[df["shipped_norm"] != df["derived_norm"]]
by_attack = (
    disagree.groupby(disagree["Attack #"].fillna("(no attack window)"))
    .size()
    .sort_values(ascending=False)
)

lines = [
    "# Label consistency report",
    "",
    "Comparison of the shipped `Normal/Attack` column in the raw SWaT",
    "attack dataset against the `Label` column derived from",
    "`List_of_attacks_Final_fixed.csv` time windows by",
    "`scripts/join_SWaT_List_of_attacks.py`.",
    "",
    f"- Total rows: {len(df)}",
    f"- Unique shipped label values (verbatim): {unique_shipped}",
    f"- Rows where normalized labels disagree: {n_disagree}"
    f" ({n_disagree / len(df):.4%})",
    "",
    "## Cross-tabulation (shipped rows x derived columns)",
    "",
    "```",
    crosstab.to_string(),
    "```",
    "",
    "## Disagreements by attack window",
    "",
    "```",
    by_attack.to_string(),
    "```",
    "",
    "## Interpretation status",
    "",
    "Explanations for these disagreements are NOT asserted here. Each",
    "cluster needs joint domain/ML review (known candidates from the",
    "literature: attack effects persisting past labeled end times, and",
    "attacks with no physical impact). Tracked in",
    "`domain_knowledge/assumptions_and_gaps.md`.",
    "",
]
report_file.write_text("\n".join(lines))
print(f"Report written: {report_file}")
print(f"Disagreement rows: {n_disagree}")
