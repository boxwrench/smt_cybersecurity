# Validation cases

Each case should identify a bounded time period and the expected behavior of one or more rules. Cases may represent normal operation, startup or shutdown, maintenance, sensor or equipment failure, degraded data, or a documented attack.

Record at least:

- Case ID and case type.
- Dataset, version, and exact time interval.
- Applicable process stage and operating mode.
- Ground truth and its source.
- Rules under test and expected behavior.
- Actual trigger time, duration, and reset behavior.
- False or redundant alerts.
- Earliest useful warning and estimated response margin.
- Alternative explanations and unresolved ambiguity.
- Reviewer and review date.

Do not derive expected behavior solely from an attack label. The case must state the physical or operational reason a rule should or should not trigger.
