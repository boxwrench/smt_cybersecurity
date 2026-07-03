#!/usr/bin/env python3
"""Repo integrity check. Runs locally (pre-push hook) and in CI.

Data-independent by design: inspects only git-tracked files, so it works
in CI where the SWaT data (excluded from git) does not exist. Checks that
need the data stay local (see the plan documents).

Exit 0 = clean; exit 1 = violations printed to stdout.
"""
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
import yaml

REPO = Path(
    subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], text=True
    ).strip()
)

FORBIDDEN = re.compile(
    r"^(archive/|SMT_Cybersecurity/(data|notebooks|archive)/)"
    r"|\.ipynb$"
    r"|^SMT_Cybersecurity/references/.*\.pdf$"
    r"|^SMT_Cybersecurity/docs/.*\.docx$"
)
MAX_BYTES = 5_000_000
STATUS_VOCAB = {"draft", "reviewed", "tested", "validated", "retired"}
MATRIX_STATUS_VOCAB = STATUS_VOCAB | {"not_tested"}

errors: list[str] = []

tracked = subprocess.check_output(
    ["git", "ls-files"], cwd=REPO, text=True
).splitlines()

for name in tracked:
    if FORBIDDEN.search(name):
        errors.append(f"FORBIDDEN path tracked: {name}")
    p = REPO / name
    if p.is_file() and p.stat().st_size > MAX_BYTES:
        errors.append(f"file exceeds 5 MB: {name} ({p.stat().st_size} bytes)")

dk = REPO / "SMT_Cybersecurity" / "domain_knowledge"

td = pd.read_csv(dk / "tag_dictionary.csv")
need_td = {"tag_id", "process_stage", "status", "reviewed_by", "source"}
if missing := need_td - set(td.columns):
    errors.append(f"tag_dictionary.csv missing columns: {sorted(missing)}")
elif bad := set(td["status"].dropna()) - STATUS_VOCAB:
    errors.append(f"tag_dictionary.csv invalid status values: {sorted(bad)}")

m = pd.read_csv(dk / "attack_rule_matrix.csv")
need_m = {"scenario_id", "dataset_attack_id", "validation_status"}
if missing := need_m - set(m.columns):
    errors.append(f"attack_rule_matrix.csv missing columns: {sorted(missing)}")
elif len(m):
    if bad := set(m["validation_status"].dropna()) - MATRIX_STATUS_VOCAB:
        errors.append(f"attack_rule_matrix.csv invalid statuses: {sorted(bad)}")
    if not m["scenario_id"].str.match(r"^P\d-ATK-\d+$").all():
        errors.append("attack_rule_matrix.csv malformed scenario_id values")
    if m["dataset_attack_id"].isna().any():
        errors.append("attack_rule_matrix.csv has empty dataset_attack_id")

inv = yaml.safe_load((dk / "invariants.yaml").read_text())
if "schema_version" not in inv:
    errors.append("invariants.yaml missing schema_version")
for rule in inv.get("rules") or []:
    rid = rule.get("id", "<missing id>")
    for key in ("id", "status", "statement", "provenance", "applicability"):
        if key not in rule:
            errors.append(f"rule {rid}: missing required key '{key}'")
    if rule.get("status") not in STATUS_VOCAB:
        errors.append(f"rule {rid}: invalid status {rule.get('status')!r}")
    sources = (rule.get("provenance") or {}).get("sources") or []
    if sources and all(
        "Cyber Threat Rule Development" in str(s) for s in sources
    ):
        errors.append(
            f"rule {rid}: the AI-generated rule report may not be the sole "
            "provenance source (source-quality policy, DATA_PROVENANCE.md)"
        )

if errors:
    print(f"INTEGRITY CHECK FAILED — {len(errors)} problem(s):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(
    f"OK: {len(tracked)} tracked files clean; tag dictionary, attack matrix, "
    f"and {len(inv.get('rules') or [])} invariant rule(s) pass schema checks"
)
