# Domain-expert workstream

## Purpose

This workstream converts process knowledge into explicit, testable constraints for SWaT analysis. Its primary product is a reviewed invariant-rule library that researchers can use as a deterministic baseline, a source of candidate features or weak labels, a model sanity check, and an explanation layer for alerts.

The workstream does not assume that every rule violation is a cyberattack. A useful rule must distinguish, as far as the available evidence allows, malicious activity from faults, maintenance, mode changes, sensor problems, and other legitimate operating conditions.

## Division of responsibility

The domain-expert contribution is to define:

- What the process and important tags physically mean.
- Which equipment states and transitions are possible, safe, or suspicious.
- Which physical relationships should hold and under what assumptions.
- Which operating modes or data-quality conditions suspend a rule.
- What consequence could develop, how quickly, and what an operator could verify.
- Whether an ML alert is physically meaningful, timely, and actionable.

ML researchers remain responsible for model selection, training, tuning, data splits, leakage control, statistical evaluation, and reproducible model execution. Rule thresholds that are learned from data should be identified as empirical rather than presented as fixed engineering limits.

## Canonical artifacts

| Artifact | Purpose |
|---|---|
| `process_map.md` | Process stages, boundaries, assets, flows, controls, safeguards, and unresolved questions. |
| `tag_dictionary.csv` | Shared meaning, units, role, range, and quality notes for each relevant signal. |
| `operating_modes.md` | Conditions in which rules apply, change, or must be suspended. |
| `invariants.yaml` | Reviewed rule records used by analysis or implementation. |
| `invariant_template.yaml` | Required fields for drafting a new rule. |
| `attack_rule_matrix.csv` | Expected mapping between attack scenarios, rule violations, timing, and consequences. |
| `validation_cases/` | Evidence from normal, transitional, faulty, or attacked periods. |
| `assumptions_and_gaps.md` | Unknowns, disputed interpretations, missing documentation, and decisions needed. |

## Rule families

Candidate rules should be organized into six families:

1. **Hard limits:** engineered operating and safety boundaries.
2. **Conservation relationships:** mass, volume, flow, pressure, or energy consistency.
3. **State and interlock rules:** valid actuator combinations, prerequisites, and prohibited states.
4. **Temporal behavior:** rate of change, response delay, minimum run time, cycling, and transition order.
5. **Redundancy and cross-sensor consistency:** agreement between related or independent measurements.
6. **Cyber-process correlation:** control or configuration changes that should agree with process state, command origin, work authorization, and mode.

## Initial milestone

Select one SWaT process stage and produce 10–15 high-confidence draft rules. For that stage:

1. Describe the process boundary and operating objective.
2. Complete the relevant portion of the tag dictionary.
3. Identify normal, startup, shutdown, manual, maintenance, and degraded-data modes.
4. Draft rules using `invariant_template.yaml`.
5. Test each rule against normal operation, known attacks, and legitimate transitions.
6. Record false-positive alternatives, detection timing, and physical consequence.
7. Review results with the ML researchers before promoting a rule to `validated`.

## Rule status

Use one of these values:

- `draft` — the relationship is plausible but not yet reviewed.
- `reviewed` — the process interpretation and assumptions have been checked.
- `tested` — the rule has been exercised against named validation cases.
- `validated` — evidence, limitations, threshold basis, and expected behavior are documented well enough for project use.
- `retired` — retained for history but no longer recommended.

### Promotion mechanics

Status promotions happen through pull requests, never direct pushes:

- A rule enters `invariants.yaml` as `draft` on a branch.
- Promotion `draft` → `reviewed` requires a PR approved by at least one ML
  researcher and Keith. In the PR's final revision, set `status: reviewed`,
  fill `reviewed_by` (approver names) and `reviewed_date`, and record the PR
  number in `provenance.notes`. Merge is the promotion event.
- `tested` and `validated` additionally require the named validation-case
  evidence from the definition of done, reviewed the same way.

## Definition of done for a rule

A rule is not `validated` until it has:

- A clear physical or operational rationale.
- Named input tags with units and data-quality requirements.
- Explicit applicable and excluded operating modes.
- A threshold or decision method with a defensible basis.
- A time window, persistence condition, and reset behavior.
- Known fault and legitimate-operation alternatives.
- Expected attack relevance without claiming attack attribution from physics alone.
- At least one normal or legitimate-transition test and one relevant attack or abnormal test, where data exists.
- Measured detection timing and observed false alerts.
- A source or reviewer supporting the interpretation.

## Working principles

- Start with deterministic engineering meaning before fitting statistical tolerances.
- Preserve uncertainty; use `null`, `unknown`, or an open gap instead of inventing precision.
- Avoid hindsight rules that use the dataset attack label or future information as an input.
- Separate unsafe behavior, anomalous behavior, equipment failure, and malicious attribution.
- Prefer a smaller reviewed rule set over a large untested catalog.
- Treat intervention time and operator workload as part of rule quality.

## Tag state representation

The raw SWaT dataset logs discrete states for motorized valves and pumps using the PLC's internal numerical codes. Academic papers and models often pre-process these into simplified binary variables (`0` or `1`). For rules defined in this workspace, we refer directly to the **raw values**:

| Equipment Type | Raw Value | Meaning |
|---|---|---|
| **Motorized Valves (MV)** | `1` | CLOSED |
| | `2` | OPEN |
| | `0` | TRANSITIONING (between states) |
| **Pumps (P)** | `1` | OFF |
| | `2` | ON |
