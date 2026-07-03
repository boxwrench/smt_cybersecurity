# SWaT process map

This document will describe the physical and control context required to interpret invariant rules. Complete one process stage at a time and cite the supporting diagram, paper, operating description, or reviewer.

## System-level boundary

- Process objective: Produce clean process water from raw water through six stages: raw-water storage, chemical dosing, ultrafiltration (UF), dechlorination, reverse osmosis (RO), and UV/output handling. "Making water that machines like, not necessarily water that people like." [source: docs/SWaT_Must_to_Know_(060226).docx — Simplified Process Flow and 60-Second Summary]
- Upstream boundary: Raw-water supply into the raw-water tank. [source: docs/SWaT_Must_to_Know_(060226).docx — Simplified Process Flow] Details of the physical supply arrangement: UNVERIFIED — needs confirmation from Keith.
- Downstream boundary: Process-water output after RO/UV. [source: docs/SWaT_Must_to_Know_(060226).docx — Simplified Process Flow] Recycle/reject paths: UNVERIFIED — needs confirmation from Keith.
- External dependencies: UNVERIFIED — needs confirmation from Keith (candidate items: electrical supply, chemical stocks; not stated in workspace sources reviewed).
- Common operating modes: See `operating_modes.md`.

## Process-stage template

### Stage identifier and name

- Purpose:
- Inputs and upstream dependencies:
- Outputs and downstream dependencies:
- Storage or accumulation points:
- Sensors and measurements:
- Actuators and controlled equipment:
- Control loops and setpoints:
- Interlocks and protective functions:
- Normal state and expected transitions:
- Credible equipment or instrument failures:
- Relevant attack actions:
- Physical consequences and approximate time scale:
- Evidence sources:
- Unresolved questions:

### Stage P1 — Raw water intake and storage

- Purpose: Store incoming raw water in a tank to stabilize flow before treatment. [source: docs/SWaT_Must_to_Know_(060226).docx — 60-Second Summary: "First, the water is stored in a tank to stabilize the flow"]
- Inputs and upstream dependencies: Raw-water inflow admitted through motorized valve MV101. [source: references/Adepu_Dataset_Support_Research_Design_Secure_Water_Treatment_Systems.pdf p.9 Table 2 — "MV-101 Actuator Motorized valve; Controls water flow to the raw water tank."] [derived: attack #1 in data/raw/List_of_attacks_Final.csv opens MV-101 with expected impact "Tank overflow", implying MV101 gates tank inflow]
- Outputs and downstream dependencies: Water transferred toward Stage 2 (chemical dosing) by pumps P101/P102. [derived: attack #2 in data/raw/List_of_attacks_Final.csv — start state "P-101 is on where as P-102 is off", action "Turn on P-102", expected impact "Pipe bursts", implying P101 and P102 share a discharge path] Pump duty/standby arrangement: P102 acts as a backup pump to P101 [source: references/Adepu_Dataset_Support_Research_Design_Secure_Water_Treatment_Systems.pdf p.9 Table 2 — "P-102 (backup)"].
- Storage or accumulation points: Raw-water tank with level measured by LIT101. [source: docs/SWaT_Must_to_Know_(060226).docx — Equipment You Should Know: "LIT = Level Indicator Transmitter … Tank Level Gauge", example LIT-101]
- Sensors and measurements: FIT101 (flow) [source: docs/SWaT_Must_to_Know_(060226).docx — "FIT = Flow Indicator Transmitter", example FIT-101]; LIT101 (tank level) [source: same doc — LIT section]. [derived: stage-1 columns in data/raw/SWaT_Dataset_Attack_v0.csv header: FIT101, LIT101, MV101, P101, P102]
- Actuators and controlled equipment: MV101 (motorized valve), P101 and P102 (pumps). [derived: header of data/raw/SWaT_Dataset_Attack_v0.csv; attack rows 1–2 of data/raw/List_of_attacks_Final.csv]
- Control loops and setpoints: UNVERIFIED — needs confirmation from Keith.
- Interlocks and protective functions: UNVERIFIED — needs confirmation from Keith.
- Normal state and expected transitions: UNVERIFIED — to be established empirically; see operating_modes.md P1 notes.
- Credible equipment or instrument failures: Stuck/frozen LIT101 or FIT101 reading; valve or pump failing to actuate. Status: draft hypotheses, no workspace evidence yet — listed for review, not asserted.
- Relevant attack actions: See attack_rule_matrix.csv rows for stage P1. [derived: data/raw/List_of_attacks_Final.csv attack points LIT-101, MV-101, P-101, P-102]
- Physical consequences and approximate time scale: Documented expected impacts include tank overflow (attack #1), pipe burst (attack #2), tank underflow / damage to P101 (LIT-101 attacks — "Tank Underflow; Damage P-101"). [source: data/raw/List_of_attacks_Final.csv rows for these attacks] Time scales: UNVERIFIED — needs confirmation from Keith.
- Evidence sources: docs/SWaT_Must_to_Know_(060226).docx; data/raw/List_of_attacks_Final.csv; data/raw/SWaT_Dataset_Attack_v0.csv (header); references/Adepu_Dataset_Support_Research_Design_Secure_Water_Treatment_Systems.pdf.
- Unresolved questions: See GAP-001, GAP-005 in assumptions_and_gaps.md; control loops, interlocks, and pump duty arrangement above.

_Status: draft. Reviewed by: (pending Keith). Every claim above is cited or marked UNVERIFIED._

## Cross-stage relationships

Document relationships that cannot be evaluated within a single stage, including flow continuity, upstream/downstream timing, shared utilities, common controllers, and cascading protective actions.
