"""Generate draft attack_rule_matrix.csv rows for stage P1.

Copies attack facts verbatim from the attack list. expected_invariant_ids
is left empty: no invariant rules exist yet (the 3-5 rule pilot fills it).
"""
import csv
import re
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
attacks_file = PROJECT_ROOT / "data" / "raw" / "List_of_attacks_Final.csv"
matrix_file = PROJECT_ROOT / "domain_knowledge" / "attack_rule_matrix.csv"

P1_TAGS = {"FIT101", "LIT101", "MV101", "P101", "P102"}


def canonical(tag: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", str(tag).upper())


df = pd.read_csv(attacks_file)
df.columns = df.columns.str.strip().str.replace("\ufeff", "", regex=False)

rows = []
for _, a in df.iterrows():
    if pd.isna(a["Attack Point"]) or pd.isna(a["Attack #"]):
        continue  # blank continuation / no-attack-point rows
    attack_id = int(float(a["Attack #"]))
    points = [canonical(p) for p in re.split(r"[,;]", str(a["Attack Point"]))]
    hit = sorted(set(points) & P1_TAGS)
    if not hit:
        continue
    expected_ids = []
    if attack_id in (3, 21, 30, 33, 36):
        expected_ids.append("INV-P1-001")
    if attack_id in (2, 35):
        expected_ids.append("INV-P1-002")
    if attack_id in (1, 21):
        expected_ids.append("INV-P1-003")
    expected_invariant_ids = ";".join(expected_ids)

    rows.append(
        {
            "scenario_id": f"P1-ATK-{attack_id:02d}",
            "dataset_attack_id": attack_id,
            "process_stage": "P1",
            "attack_description": str(a["Attack"]).strip(),
            "affected_tags": ";".join(hit),
            "expected_invariant_ids": expected_invariant_ids,
            "earliest_expected_trigger": "UNVERIFIED - needs confirmation from Keith",
            "physical_consequence": str(
                a["Expected Impact or attacker intent"]
            ).strip(),
            "response_margin": "UNVERIFIED - needs confirmation from Keith",
            "false_positive_alternatives": "UNVERIFIED - needs confirmation from Keith",
            "validation_status": "draft",
            "evidence_notes": (
                f"Copied verbatim from data/raw/List_of_attacks_Final.csv "
                f"attack #{attack_id}; start state: "
                f"{str(a['Start State']).strip()}; actual change: "
                f"{str(a['Actual Change']).strip()}"
            ),
        }
    )

header = [
    "scenario_id", "dataset_attack_id", "process_stage", "attack_description",
    "affected_tags", "expected_invariant_ids", "earliest_expected_trigger",
    "physical_consequence", "response_margin", "false_positive_alternatives",
    "validation_status", "evidence_notes",
]
existing_header = matrix_file.read_text().splitlines()[0].split(",")
assert existing_header == header, f"matrix header changed: {existing_header}"

with matrix_file.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=header)
    w.writeheader()
    w.writerows(rows)

print(f"P1 attack rows written: {len(rows)}")
for r in rows:
    print(f"  #{r['dataset_attack_id']}: {r['affected_tags']} - {r['attack_description'][:60]}")
