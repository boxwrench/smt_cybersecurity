# Operating modes and rule applicability

These are draft classification categories, not verified SWaT operating states. Confirm their meaning and observable indicators before referencing them from a validated rule.

| Mode | Working definition | Observable indicators | Typical rule effect | Status |
|---|---|---|---|---|
| Steady operation | Process is running within an established production regime. | To be documented | Most balance, range, and state rules may apply. | Draft category |
| Startup | Equipment or a process stage is transitioning from stopped to operating. | To be documented | Wider limits, ordered transitions, and temporary imbalance may be legitimate. | Draft category |
| Shutdown | Equipment or a process stage is moving toward a safe stopped state. | To be documented | Flow and state expectations differ from steady operation. | Draft category |
| Manual operation | An operator directly controls some equipment or setpoints. | To be documented | Automation-state rules may change; physical safety rules remain relevant. | Draft category |
| Maintenance or calibration | Equipment, instruments, or logic are under authorized work. | To be documented | Selected rules may require suppression with documented authorization. | Draft category |
| Degraded sensing | Required measurements are missing, stale, implausible, or known unreliable. | To be documented | Rule output should become indeterminate or lower confidence, not silently normal. | Draft category |
| Communications loss | Supervisory or field communications are unavailable or intermittent. | To be documented | Command-origin and cross-system rules may be unavailable; local physics may remain observable. | Draft category |

## Mode-transition questions

- Which tag or combination of tags establishes each mode?
- Who or what is allowed to change the mode?
- Which transitions are expected, prohibited, or time constrained?
- How long may transitional behavior persist?
- Which rules remain safety-critical regardless of mode?

## P1 empirical observations (draft)

- Steady operation (P1): during the bulk of Normal_v0, LIT101 stays within the observed band 120.6–1000.0 mm and FIT101 within 0.000–2.745 (units UNVERIFIED — needs confirmation from Keith); empirical values, not engineering limits. [derived: scripts/p1_tag_facts.py]
- Startup (P1): LIT101 spans its full observed range (120.6–1000.0 mm) within the first hour of Normal_v0; FIT101 does not (first-hour max 2.680 vs full-file max 2.745). [derived: first-N-hours analysis of data/raw/SWaT_Dataset_Normal_v0.csv; reproduce with the Task 8 snippet from the prior plan] Whether this constitutes a plant startup period: UNVERIFIED — needs confirmation from Keith.
- Manual operation, maintenance, communications loss: not identifiable from the process data columns available; recorded as GAP-005 in `assumptions_and_gaps.md` (candidate accepted limitation).

_Status: draft. Reviewed by: (pending Keith)._
