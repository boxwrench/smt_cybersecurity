# Tennessee Eastman Process (TEP) Dataset

- **Domain**: Chemical process control (simulated).
- **Description**: The **Tennessee Eastman Process** is a widely used benchmark for process control and fault diagnosis.  It models a complex chemical reaction system with eight components (four reactants, two products, one by‑product and one inert) and five main units—reactor, condenser, gas–liquid separator, compressor and stripper【826433167115583†L36-L67】.  The dataset includes a **fault‑free dataset** (25 hours of normal operation sampled every three minutes) and a **faulty dataset** (48 hours) containing 20 simulated faults【826433167115583†L36-L67】.
- **Key features**:
  * Multivariate time series with more than 50 process variables (flows, pressures, temperatures)【826433167115583†L36-L67】.
  * 10 manipulated variables for control inputs.
  * Fault‑free and 20 fault scenarios for benchmarking anomaly detection algorithms【826433167115583†L36-L67】.
  * Widely used in process control and data‑driven fault diagnosis research.
- **Access**: Publicly available from multiple sources; often distributed as MATLAB or CSV files.  Researchers should ensure consistent sampling and pre‑processing across studies.