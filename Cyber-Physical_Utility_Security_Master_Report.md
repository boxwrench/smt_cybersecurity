# Cyber-Physical Utility Security and Industrial Anomaly Detection

## Threats, Public Datasets, and Operational Evaluation

**Consolidated technical report**  
**Prepared:** June 28, 2026  
**Version:** 1.0

---

## Executive summary

Cyber activity has crossed into physical utility operations in a small but consequential set of documented incidents. The strongest public evidence shows that attackers, insiders, and authorized researchers have issued unauthorized control commands, changed process parameters, disabled alarms, opened electric breakers, manipulated safety controllers, and disrupted operator view or control. Maroochy Shire, the 2015 and 2016 Ukrainian power-grid attacks, the Kansas water-facility intrusion, the Unitronics campaign, and the 2025 Bremanger dam event demonstrate different versions of the same engineering problem: once an adversary can act through a trusted control path, the resulting command may look legitimate to the device that executes it.[1–8]

The incidents do not support a simple conclusion that sophisticated malware is the main utility threat. Several of the clearest recent cases involved internet-exposed human-machine interfaces (HMIs), default or shared credentials, retained remote access, or direct use of legitimate supervisory control and data acquisition (SCADA) functions. More capable campaigns—BlackEnergy, Industroyer, Triton, and FrostyGoop—show the other end of the spectrum: long-dwell access, industrial-protocol knowledge, direct controller interaction, safety-system targeting, and deliberate loss of view or control.[3–5,9]

Detection is therefore strongest when cyber and process evidence are evaluated together. A remote login is suspicious in context; a large setpoint change is suspicious in context; and a mass-balance violation is suspicious in context. A remote login followed by an unscheduled setpoint change and an impossible physical response is materially stronger evidence. Existing historian, alarm, identity, firewall, endpoint, switch, and controller-change records can support this correlation. Utilities do not need to wait for a perfect machine-learning platform before implementing it.

Public industrial datasets help develop these capabilities, but no single dataset represents the full problem. SWaT, WaDi, BATADAL, CISS/S3, HAI/HAIEnd, EPIC, Blaq_0, the University of Alabama datasets, and ICS-NAD contribute cyber or adversarial evidence. Tennessee Eastman, 3W, Volve, Open Industrial Data, ESMI, VSB, and the 2026 Industrial Energy Dataset contribute normal operations, faults, asset health, or data-quality evidence. These resources vary sharply in physical realism, attack coverage, modality, version stability, access restrictions, and label quality.[10–25]

The central benchmark finding is that record-level precision, recall, and F1 are not enough. An operator experiences an attack as an event with an initiating action, developing process effect, intervention deadline, and recovery period—not as thousands of independent rows. Evaluation should report event recall and precision, detection delay, response margin, false-alarm burden per operating period, alarm aggregation, root-cause ranking, cyber-versus-fault differentiation, and consequence reduction. Generalization across operating modes, facilities, missing sensors, maintenance periods, and dataset versions must be measured rather than assumed.

Five priorities follow:

1. **Remove direct internet exposure and control remote access.** Inventory externally reachable OT, eliminate default credentials, require multifactor authentication where technically feasible, and bind access to approved users, devices, and maintenance windows.[6,26–28]
2. **Make control changes observable.** Log setpoints, modes, alarm suppression, logic downloads, firmware changes, engineering-workstation activity, and command origin.
3. **Add process-aware checks.** Start with engineered limits, rate-of-change checks, equipment-state consistency, mass balance, hydraulic continuity, and independent measurement comparisons.
4. **Evaluate detectors as operational systems.** Score distinct events, timeliness, false-alarm workload, diagnosis, resilience, and physical outcome—not only record classification.
5. **Build a multi-dataset benchmark.** Combine paired process/network attack datasets with fault and normal-operation datasets, preserve exact version provenance, and keep a held-out facility or testbed for transfer evaluation.

---

# 1. Scope, method, and evidence standards

## 1.1 Purpose and audience

This report consolidates the supplied utility-incident analyses, industrial-dataset research, dataset profiles, threat-coverage audit, anomaly-detection evaluation, and research roadmap into one technical document. It is written for utility operators, control engineers, OT cybersecurity teams, researchers, emergency managers, and program leaders.

The report answers four linked questions:

- What cyber-physical actions have been credibly demonstrated against water, wastewater, electric, and adjacent industrial systems?
- What could defenders observe early enough to interrupt those actions?
- Which public datasets can support detection, diagnosis, and resilience research?
- How should an anomaly detector be evaluated before it is treated as operationally useful?

## 1.2 Definitions

**Operational technology (OT)** includes PLCs, remote terminal units (RTUs), distributed control systems, protective relays, safety-instrumented systems (SIS), HMIs, historians, engineering workstations, SCADA/EMS/DMS servers, and the communications that connect them.

**Cyber-physical manipulation** is a cyber-enabled command, parameter change, logic change, or configuration change that alters or attempts to alter a physical process or a protective function.

**Loss of view** means operators cannot reliably observe process state. **Loss of control** means they cannot reliably issue or enforce commands. Either can create physical risk without an attacker directly changing a process variable.

**Cyber-enabled operational disruption** covers incidents such as ransomware that force manual operation or shutdown but do not provide evidence of direct process manipulation. These cases are relevant context but are kept separate from confirmed manipulation.

## 1.3 Incident classes

| Class | Evidence threshold | Typical example |
|---|---|---|
| Confirmed physical manipulation | A cyber action is documented as changing a physical process | Maroochy sewage-pump manipulation; Ukrainian breaker operations |
| Attempted manipulation | An unauthorized command or change occurred, but intervention or safeguards prevented material effect | Kansas water-facility shutdown; reported Oldsmar setpoint change |
| Unauthorized OT access | Control infrastructure was accessed without evidence of executed process change | Bowman Avenue Dam reconnaissance; South Staffordshire SCADA access claim |
| Loss of view or control | Operator visibility or command capability was disrupted | Ukrainian grid workstation disruption |
| Cyber-enabled disruption | IT compromise affected operations without demonstrated direct OT manipulation | Ransomware-driven manual operations |
| Exercise or laboratory demonstration | Authorized manipulation on a range, testbed, or isolated asset | Aurora, SWaT, WaDi, CISS, GridEx, Liberty Eclipse |
| Credible engineering scenario | Physically plausible and supported by system knowledge but not publicly observed | Coordinated false-data injection concealing pump or breaker manipulation |
| Disputed or weakly supported | Public claims are contradictory, anonymous, or inadequately sourced | Oldsmar attribution; pseudonymous “Kemuri Water Company” details |

## 1.4 Evidence scale

Evidence is scored from 1 to 5:

- **5 — strong primary record:** court record, government technical analysis, regulator filing, official incident report, or multiple consistent primary sources.
- **4 — strong technical reporting:** named incident with detailed analysis from a national laboratory, established incident-response firm, or peer-reviewed study.
- **3 — credible but incomplete:** official acknowledgement or reputable reporting with limited technical evidence.
- **2 — plausible but weak:** secondary reporting, vendor claims, or anonymous victim with unresolved details.
- **1 — speculative:** unsupported scenario or claim.

The score rates public evidence, not incident severity. A severe incident may have a low score because little technical information was released.

## 1.5 Source reconciliation

The supplied reports overlap and occasionally conflict. This consolidation applies the following precedence:

1. Current primary or authoritative sources.
2. Official dataset documentation and original data papers.
3. Government or national-laboratory technical analysis.
4. Peer-reviewed research.
5. Named vendor incident analysis.
6. Reputable news reporting.
7. Unattributed or derivative summaries.

Nonportable internal citation artifacts were replaced with the normalized source list in Appendix B. Claims that could not be reconstructed were removed, qualified, or recorded as unresolved. Verification was current through June 28, 2026.

---

# 2. Cyber-physical utility threat landscape

## 2.1 Cross-case findings

### Trusted pathways are repeatedly abused

The recurring control path is not an exotic zero-day. It is a legitimate interface used by the wrong person: a radio master, remote desktop tool, VPN session, web HMI, engineering workstation, protocol client, or retained account. Devices execute the resulting commands because the commands arrive through an accepted path.

### The initiating action and physical consequence are separated in time

A command may be immediate, but the hazardous state develops according to process physics. Tank levels, chemical concentration, pressure, temperature, frequency, dissolved oxygen, and equipment thermal limits change over seconds, minutes, or hours. That interval is the defender’s response margin. Detection delay must therefore be measured against the earliest intervention deadline, not simply against the labeled start of an attack.

### Safety layers matter, but they are not universal

Operator attention, independent alarms, manual operation, mechanical limits, hardwired trips, and SIS logic have repeatedly limited consequences. Those layers should be treated as detection and response assets. They must also be monitored because advanced adversaries may suppress alarms, falsify HMI values, change firmware, or target the safety layer itself.

### Process context resolves ambiguity

Many cyber indicators are common during legitimate maintenance. Many process anomalies are ordinary faults. The combination is more discriminating. A logic download during an approved work order is normal; a logic download from an unexpected workstation followed by an alarm-limit change and a process deviation is not. Operational context—work orders, shift logs, mode, equipment availability, and maintenance windows—is part of the detection system.

## 2.2 Consolidated incident catalog

| Year | Incident or activity | Sector | Classification | Publicly supported effect | Evidence |
|---|---|---|---|---|---:|
| 2000 | Maroochy Shire, Australia | Wastewater | Confirmed manipulation | Rogue radio commands changed pump behavior, suppressed alarms, and contributed to roughly 800,000 L of sewage releases | 5 [1,2] |
| 2007 | Aurora Generator Test, United States | Electric | Laboratory demonstration | Out-of-phase breaker operation physically damaged a generator | 5 [29] |
| 2013 | Bowman Avenue Dam, New York | Dam/water control | Unauthorized OT access | SCADA status was accessed; the sluice gate was disconnected for maintenance, preventing manipulation | 5 [30] |
| 2013 | Metcalf substation, California | Electric | Physical attack with cyber/communications relevance | Communications were cut and transformer radiators were shot; no cyber manipulation was demonstrated | 4 [31] |
| 2015 | Ukrainian distribution grid | Electric | Confirmed manipulation and loss of view/control | Operators’ workstations were used to open breakers; destructive and denial actions complicated restoration | 5 [3,32] |
| 2016 | “Kemuri Water Company” | Water | Reported manipulation; victim pseudonymous | A Verizon case report described changes to flow and chemical settings after compromise of a shared IT/OT platform | 2 [33] |
| 2016 | Industroyer/CrashOverride, Ukraine | Electric | Confirmed manipulation | Protocol-aware malware disrupted a distribution substation and power service | 5 [4] |
| 2017 | Triton/Trisis | Petrochemical/SIS | Confirmed safety-system manipulation | Malware targeted Triconex safety controllers; a safety trip exposed the intrusion | 5 [5] |
| 2019 | Post Rock Rural Water District, Kansas | Drinking water | Attempted manipulation/insider misuse | A former employee used remote access to shut down the plant and disable a filter | 5 [7] |
| 2020 | Israeli water-system campaign | Water/wastewater | Attempted or unauthorized access | Authorities reported attempted attacks on water controls; public technical detail remains limited | 3 |
| 2021 | Oldsmar, Florida | Drinking water | Disputed attempted manipulation | A setpoint increase was publicly reported and reversed; later federal investigative reporting raised doubt about external-hacker attribution | 3 [34,35] |
| 2022 | Industroyer2 campaign, Ukraine | Electric | Attempted manipulation | Ukraine reported disruption of an attempted protocol-aware attack on an energy provider | 5 [36] |
| 2022 | South Staffordshire Water | Drinking water | IT compromise with alleged OT visibility | Attackers exfiltrated data and published HMI imagery; no confirmed process manipulation | 3 |
| 2023–24 | Unitronics/CyberAv3ngers campaign | Water and other sectors | Unauthorized OT access; local operational impact | Internet-facing PLC/HMIs using default or no passwords were accessed and defaced; affected facilities used manual operations | 5 [6,8] |
| 2024 | Pro-Russia hacktivist HMI activity | Water/wastewater and other OT | Reported nuisance manipulation | CISA and partners described manipulation of insecure OT systems and potentially physical effects | 5 [26,27] |
| 2024 | FrostyGoop, Ukraine | District heating | Confirmed operational manipulation | Modbus-capable malware was used against heating controllers; hundreds of buildings lost heat | 4 [9] |
| 2025 | Risevatnet/Bremanger dam, Norway | Dam/fish-farm water control | Confirmed manipulation | Attackers opened a remotely controlled valve for about four hours; authorities linked the activity to pro-Russian actors | 4 [37,38] |
| 2026 | Mexican municipal water utility intrusion | Water | IT compromise and attempted OT-adjacent access | Congressional testimony described AI-assisted discovery and password attempts against an industrial gateway; no control-system access or physical effect was reported | 4 [39] |

This catalog deliberately excludes ordinary data theft and business-system ransomware unless the event created an operational consequence or credible OT pathway. It also separates physical attack, exercises, and laboratory demonstrations from hostile cyber incidents.

## 2.3 Instructive case studies

The catalog supports four representative defensive patterns:

| Case pattern | Why it matters | Highest-value detection and control |
|---|---|---|
| Maroochy Shire | A knowledgeable insider impersonated trusted radio stations, changed pump behavior and suppressed alarms; operators initially treated persistent anomalies as defects.[1,2] | Authenticate control messages; inventory engineering assets; detect address conflicts, unapproved configuration changes and alarm suppression |
| Ukrainian grid attacks | Enterprise access enabled accepted breaker commands while destructive actions reduced operator view and slowed recovery; later malware automated industrial protocols.[3,4,32] | Detect coordinated switching, unauthorized command origins, gateway changes and simultaneous communications loss; retain manual operation and out-of-band communications |
| Triton | Specialized malware targeted the safety layer, and a controller trip exposed the intrusion.[5] | Isolate SIS engineering paths; baseline logic; record program-mode transitions; require dual authorization; correlate trips with workstation and network evidence |
| Remote access and exposed interfaces | Kansas, disputed Oldsmar, Unitronics, Bremanger and the 2026 Mexican campaign span retained access, default credentials, direct exposure, real valve movement and AI-accelerated discovery.[6,7,34,35,37–39] | Remove exposure and shared/default credentials; enforce named access and approved windows; alert on dormant accounts and authentication bursts; validate actuator commands; preserve local control |

## 2.4 Local and regional applicability

The source material discusses facilities associated with the San Francisco Public Utilities Commission, Alameda County Water District, and nearby electric infrastructure. The verification pass did not establish a public cyber-physical incident at those named local facilities. They should therefore be treated as **architectural contexts**, not incident victims.

For large regional water systems, the applicable issues are remote stations, chemical feed, pumping and storage, distributed telemetry, vendor access, and dependencies on electric service and communications. The recommended method is to map the generic detection behaviors in this report to actual local assets, tags, command paths, protection layers, and operator procedures without publishing sensitive configuration detail.

---

# 3. Detection by observable behavior

## 3.1 Detection matrix

| Observable behavior | Required evidence | Process interpretation | Practical response |
|---|---|---|---|
| Remote access outside an approved window | VPN/RDP/vendor-gateway logs, identity, work schedule | Possible misuse of valid credentials | Confirm with operator/vendor; terminate or isolate unapproved session |
| Dormant or terminated account becomes active | Identity and remote-access logs | Retained or stolen access | Disable account; inspect actions and connected hosts |
| Direct Internet traffic reaches PLC/HMI | Firewall, router, passive OT inventory | Exposed control surface | Block exposure; preserve evidence; review device configuration |
| Extreme setpoint jump | Historian, HMI audit, alarm/event log | Command outside engineered envelope | Revert safely; verify independent measurement; identify command source |
| Rapid command reversal or unsafe cycling | Controller/HMI event log | Equipment stress or unauthorized sequence | Place asset in safe mode; inspect origin and interlocks |
| Same command issued across many sites | Protocol-aware network monitoring | Coordinated manipulation | Block command source; move to manual/local control as designed |
| Command from a non-approved master | Network flow/DPI, asset allowlist | Rogue master or lateral movement | Isolate source; validate device state and pending commands |
| PLC/SIS logic or firmware change | Controller audit, checksum, engineering workstation | Potential persistence or safety modification | Stop unapproved change; compare with signed baseline; invoke change control |
| Controller enters program/stop mode | Controller status and event logs | Control interruption or logic modification | Verify work order; restore only after integrity check |
| Critical alarm is suppressed or limit changed | Alarm-management audit | Concealment or unsafe maintenance | Restore approved alarm state; inspect associated process and account |
| Pump “on” without expected flow/pressure | Command/state, flow, pressure, timing model | Mechanical fault, false state, or spoofed sensor | Field-verify equipment; compare independent measurements |
| Tank level violates mass balance | Level, inflow, outflow, valve/pump states | Leak, sensor fault, or concealed manipulation | Validate sensor; inspect valve/pump state; apply safe operating procedure |
| HMI disagrees with independent instrument | HMI/historian plus local gauge/analyzer | Loss of view or data falsification | Trust validated independent channel; isolate suspect data path |
| Communications fail before unexplained state change | SCADA health, telecom, historian gaps, field state | Concealed action during loss of view | Dispatch verification; restrict automatic recovery commands |
| New MAC/IP or unexpected protocol appears | Switch, DHCP, passive inventory | Unauthorized asset or changed path | Quarantine where safe; identify owner and purpose |
| Repeated HMI/gateway authentication failures | Application/identity logs | Password spray or automated reconnaissance | Rate-limit/lock; block source; review successful logins |

## 3.2 Detection engineering principles

1. **Use engineered limits before statistical limits.** Physical capacity, safe cycling time, chemical-feed constraints, and tank geometry are interpretable and testable.
2. **Model state and sequence.** A valve transition may be normal; a valve transition in local mode or without an upstream prerequisite is not.
3. **Correlate weak signals.** Prioritize alerts that combine identity, command, configuration, and process evidence.
4. **Include operational context.** Maintenance, startup, backwash, cleaning, calibration, weather, demand, and equipment-outage states reduce false conclusions.
5. **Preserve independent evidence.** Local gauges, laboratory samples, relay records, mechanical indicators, and out-of-band communications can detect a compromised HMI.
6. **Design for safe failure.** A detector should not directly issue hazardous control actions. Automated responses should be bounded, reviewed, and tested against loss-of-view conditions.

## 3.3 Capability roadmap

This utility capability roadmap is distinct from the research-program phases in Section 6: it describes deployable operational maturity rather than benchmark development.

| Level | Objective | Minimum actions |
|---|---|---|
| 1 — Foundational visibility | Control access and make high-risk changes visible | Inventory assets, exposure, remote tools and accounts; remove direct exposure and defaults; centralize essential logs; alert on remote-access misuse, communication loss, extreme setpoints and controller modes; document manual verification |
| 2 — Integrated detection | Connect cyber evidence to process state | Add passive OT monitoring and approved-master allowlists; baseline PLC/SIS logic; implement mass-balance, continuity, cycling and command/state rules; correlate with work orders; exercise joint response |
| 3 — Process-aware defense | Prioritize multi-source anomalies by consequence and response time | Correlate identity, endpoint, network, controller, historian and safety data; apply validated engineering models; hunt for integrity changes; test drift, missing data, adversarial manipulation and cross-facility transfer |

---

# 4. Public OT and industrial dataset landscape

## 4.1 What “public” means

The dataset landscape is fragmented. “Public” may mean openly downloadable, free after institutional request, available through a competition platform, or accessible through a commercial API under specific terms. Access conditions must be recorded alongside technical metadata.

The resources divide into four functional groups:

- **Cyber-physical attack benchmarks:** labeled process manipulation, sometimes paired with network traffic.
- **Network-security datasets:** PCAP/flow/features with limited physical-process context.
- **Fault and operations datasets:** normal, abnormal, maintenance, quality, or equipment-failure data without adversarial labels.
- **Energy, environmental, and digital-twin resources:** valuable for modeling and analytics but not direct security benchmarks.

## 4.2 Consolidated inventory

| Dataset | Domain and realism | Principal content | Cyber labels | Access and main limitation |
|---|---|---|---|---|
| SWaT | Physical six-stage water-treatment testbed | 11-day A1 run: 7 normal, 4 attack; 51 sensors/actuators; network and historian; later releases | Yes; 41 A1 attacks | Free by iTrust request; redistribution restricted; version drift must be controlled [10,40] |
| WaDi | Physical water-distribution testbed | 16-day A1 run: 14 normal, 2 attack; 123 sensors/actuators; later corrected and crossover releases | Yes; 15 A1 attacks | Free by iTrust request; unstable periods and revision history complicate comparison [11,40] |
| BATADAL | Simulated C-Town water network | Hourly SCADA; 1-year normal training, ~6-month partially labeled development, 3-month test | Yes | Open challenge downloads; simulated process and approximate labels [12] |
| EPIC | Physical electric-power/microgrid testbed | Generation, transmission, microgrid, smart-home stages; scenario process data and PCAP | Scenario/attack-oriented releases | iTrust request; relatively short scenario runs and thinner public schema [13,40] |
| CISS/S3 | Live red/blue exercises on iTrust infrastructure | S317 PCAP/historian; 2019 process data; 2020 rich attack metadata | Yes | iTrust request; schemas vary substantially by year [14] |
| Blaq_0 | EPIC hackathon | Three days of attack-team PCAP | Network attacks; public label detail limited | iTrust request; process context and documentation are limited [40] |
| HAI/HAIEnd | Physical boiler, turbine, water process plus hardware-in-the-loop | One-second multivariate process data, attack targets, controller-internal tags in HAIEnd | Yes | Open Git/LFS, CC license; version-specific labels and fields [15] |
| iTrust IoT honeypot | Real Internet traffic to physical IoT devices | 1.5 years, 40 public IPs forwarding to 11 devices | Network threat activity | iTrust request; not an OT process dataset [16,40] |
| ICS-NAD | Real industrial network scenarios using three ICS brands | 245.96 GB PCAP and CSV; 60 features; 20 attack types | Yes | Public; network-centric with limited synchronized process consequence [17] |
| University of Alabama family | Laboratory gas, water, and electric testbeds | Modbus/process records; power synchrophasor, Snort, and control data | Yes | Public; known unintended correlations can inflate results [18] |
| Tennessee Eastman Process | Simulated chemical process | More than 50 variables; normal and fault scenarios; many variants | Faults, not cyber | Open from several sources; variant and preprocessing inconsistency [19] |
| 3W Oil-Well | Real, simulated, and expert-drawn well-event time series | Version 2.0 expands rare undesirable-event examples and variables | Operational events, not cyber | Open; excellent fault/event benchmark but not network/attack data [20] |
| Volve | Real decommissioned North Sea field | ~40,000 subsurface and operating files from 2008–2016 | No | Open under Equinor terms; heterogeneous, very large, not benchmark-ready [21] |
| Open Industrial Data | Real Valhall compressor data | Time series, maintenance history, and P&IDs | No | Open/API-oriented; single asset context and changing service model [22] |
| ESMI | Real consumer voltage monitoring in India | Minute-wise voltage; zero indicates outage while missing means unavailable | No | Harvard Dataverse DOI; supply-quality rather than OT data [23] |
| VSB Power Line Fault Detection | Real medium-voltage waveform measurements | 20 ms snapshots at 40 MHz; partial-discharge labels | Fault labels | Kaggle; asset-health task, no control/network context [24] |
| Industrial Energy Dataset 2026 | Real manufacturing energy monitoring | 43 assets; 15-minute aggregates; one year; coverage/reliability fields | No | Open; energy/data-quality use, not attacks [25] |

### Corrections made during consolidation

- BATADAL’s released SCADA data are **hourly**, not one-minute.[12]
- ICS-NAD’s data paper describes **three well-known ICS brands**, not ten; it reports two traffic-sampling patterns and 20 attack types.[17]
- The current 3W version is 2.0.0, extending the original 1,984-file release; studies must identify which version they use.[20]
- SWaT and WaDi counts refer to named releases. Later clean, malware, and crossover runs are not interchangeable with the original attack datasets.[10,11]
- HAI labels, tag counts, and internal-logic availability vary by version; “HAI” is not one fixed schema.[15]

## 4.3 Selection guidance and unique caveats

- **Use SWaT, WaDi, BATADAL, CISS/S3 or HAI for process-aware attack research.** SWaT and WaDi provide physical water processes but require exact release provenance; BATADAL is open, hourly and simulated; CISS adds live adversarial behavior and rich metadata with unstable cross-year schemas; HAIEnd uniquely adds internal controller tags.[10–12,14,15,40]
- **Use EPIC and Blaq_0 when power-domain behavior matters.** EPIC supplies realistic power stages, IEC 61850-oriented communications, process state and PCAP; Blaq_0 is a network supplement whose public labels and process context are limited.[13]
- **Use ICS-NAD, the iTrust IoT honeypot and UAH data for network diversity—not as substitutes for physical consequence.** ICS-NAD provides scale and 20 attack types; the honeypot provides long hostile-Internet exposure; UAH supports classic SCADA experiments but contains known shortcut-learning risks.[16–18]
- **Use Tennessee Eastman, 3W, VSB, Industrial Energy 2026 and ESMI for fault, event, drift and data-quality tests.** They do not natively establish cyberattack detection. Report the exact TEP variant, 3W version, VSB waveform assumptions, and the distinction between ESMI outages and missing observations.[19,20,23–25]
- **Use Volve and Open Industrial Data for realistic operational context and asset modeling.** Their breadth and evolving formats require substantial curation before controlled benchmarking.[21,22]

## 4.4 Threat, telemetry, and dataset crosswalk

| Threat or evaluation need | Minimum telemetry | Strongest dataset contributions | Principal gap |
|---|---|---|---|
| Unauthorized actuation | HMI/PLC events, protocol flow, process state | SWaT, WaDi, BATADAL, HAI, CISS | Command provenance is often absent from historian-only releases |
| Sensor falsification or replay | Raw sensor values, redundant measurement, packets | SWaT/WaDi variants, CISS, UAH, ICS-NAD | Few long-duration stealth campaigns with verified physical effect |
| Reconnaissance and authentication abuse | Identity, gateway, firewall and network records | CISS, Blaq_0, ICS-NAD, IoT honeypot | Public datasets rarely pair named sessions with process consequences |
| DoS or loss of view/control | SCADA health, communications, local measurement | CISS, ICS-NAD, UAH, exercises | Recovery and manual-operation data are rarely released |
| Logic, firmware or SIS modification | Controller audit, checksum, engineering endpoint | HAIEnd; selected SWaT/CISS experiments | Firmware persistence and safety-system compromise remain sparse |
| Cyber-versus-fault differentiation | Process, maintenance, command and network context | HAI plus TEP, 3W and VSB | Paired cyber/fault cases with the same physical symptom are scarce |
| Drift and degraded data | Longitudinal process data, quality flags, maintenance | Industrial Energy 2026, ESMI, Volve, Open Industrial Data | Most attack datasets have short normal periods and weak maintenance context |
| Cross-facility transfer | Common schema, topology and version metadata | SWaT, WaDi, HAI, EPIC, UAH | Tags, protocols, modes and labels differ substantially across facilities |

No public dataset provides strong native coverage across the full crosswalk. Radio/serial manipulation, adaptive multi-stage adversaries, recovery operations, maintenance context and paired cyber/process evidence remain particularly weak.

---

# 5. Operational evaluation of anomaly detection

## 5.1 Unit of evaluation: the operational event

At one-second sampling, a 20-minute attack creates 1,200 labeled rows. A detector that alarms once early, one that alarms continuously, and one that alarms only during the final seconds can receive misleadingly similar record-level scores. The evaluation unit should therefore be a bounded event with:

- an initiating action or earliest observable precursor;
- an attack/fault interval;
- a developing process effect;
- an intervention deadline or consequence time;
- a recovery interval; and
- one or more acceptable alarm windows.

Record-level metrics remain useful for comparability and threshold tuning, but they are subordinate to event behavior.

## 5.2 Required detection metrics

### Event recall

**Event recall = true events with at least one valid alarm ÷ total true events.**

Report by attack/fault family, affected asset, consequence class, and operating mode. A single overall value can hide entire classes with zero detection.

### Event precision

**Event precision = alarm episodes matched to true events ÷ all alarm episodes.**

This requires converting adjacent row alarms into alarm episodes with a declared aggregation rule. The rule must be fixed before scoring.

### Detection delay

**Detection delay for event _i_ = time of first valid alarm − event start time.**

Report median, percentile distribution, worst case, and undetected events. If the first detectable precursor occurs after the nominal attack start, report both label-relative and observable-relative delay.

### Response margin

**Response margin for event _i_ = intervention deadline − time of first valid alarm.**

A positive margin means time remained to intervene; a negative margin means the alarm arrived after the modeled deadline. This is more operationally meaningful than “early” in the abstract.

### False-alarm burden

At minimum report:

- false alarm episodes per hour, shift, and day;
- percentage of normal operating time in alarm;
- false alarm minutes;
- distribution across operating modes;
- alarm bursts and maximum concurrent alarms; and
- number requiring operator acknowledgement or investigation.

### Alarm aggregation quality

Measure whether thousands of row anomalies collapse into one intelligible incident or fragment into many alerts. Report alerts per true event, duplicate-alert rate, split events, and merged unrelated events.

## 5.3 Required diagnosis metrics

Detection answers “is something wrong?” Diagnosis must address:

- initiating asset or tag;
- manipulated command, sensor, logic, or account;
- affected subsystem and downstream propagation;
- cyberattack versus physical fault versus legitimate operation; and
- recommended verification action.

Use top-k root-cause accuracy, mean reciprocal rank, asset-level precision/recall, hierarchical accuracy, and time-to-correct-diagnosis. A model should not receive full credit for identifying a downstream symptom while missing the initiating cause.

## 5.4 Cyber-versus-fault differentiation

A realistic test set must include sensor drift, stuck valves, pump wear, communication loss, calibration, maintenance, startup, shutdown, cleaning, demand changes, and operator overrides. For paired scenarios, compare:

- physical fault without cyber activity;
- cyber manipulation producing a similar process trace;
- fault plus concurrent cyber activity; and
- legitimate maintenance resembling both.

Report a confusion matrix at the event level and identify which evidence—process, network, identity, controller, or maintenance context—resolved the ambiguity.

## 5.5 Generalization and drift

Random row splits are unacceptable for temporally correlated industrial data. Required tracks should include:

1. **Chronological holdout:** train earlier, test later.
2. **Operating-mode holdout:** exclude a mode or transition from training.
3. **Asset holdout:** exclude an equipment train, station, or subsystem.
4. **Facility/testbed holdout:** evaluate transfer to a different plant or dataset.
5. **Version holdout:** train on one dataset release and test on another.
6. **Maintenance/drift track:** include sensor replacement, recalibration, control tuning, and seasonal/demand change.
7. **Missing/degraded-data track:** remove, delay, freeze, bias, or desynchronize channels.
8. **Adversarial track:** test replay, slow manipulation, alert suppression, and attacks designed against the detector.

All preprocessing, threshold selection, topology assumptions, and label corrections must be fit using training/development data only.

## 5.6 Physical outcome and human factors

Where a simulator, digital twin, or safe testbed is available, report whether the detector and response reduce:

- spill volume;
- unsafe concentration exposure;
- tank overflow or loss of supply;
- duration of outage or loss of heat;
- equipment thermal/mechanical stress;
- time in an unsafe state; or
- recovery time.

Human evaluation should measure acknowledgement time, investigation time, correct action, workload, trust calibration, and performance during alarm floods. The user interface should show why the alarm fired, which evidence agrees, what remains uncertain, and what safe verification is recommended.

## 5.7 Minimum reporting standard and scorecard

The first three rows establish provenance; the remaining rows form the operational scorecard. Programs should set targets before examining test results.

| Category | Minimum requirement or target | Result | Evidence/notes |
|---|---|---:|---|
| Dataset | Exact name, release/version, access date, license and permitted checksums |  |  |
| Split | Time ranges, facilities/assets/modes and leakage controls |  |  |
| Labels | Event table, corrections, tolerance windows and uncertainty |  |  |
| Record detection | Precision, recall, F1 or PR-AUC with threshold policy |  |  |
| Event recall | Overall, high-consequence and per-family results |  |  |
| Event precision | Matched alarm episodes ÷ all episodes |  |  |
| Timeliness | Delay distribution and percentage detected before deadline |  |  |
| Alarm burden | Episodes and false-alarm minutes per shift; time in alarm |  |  |
| Aggregation | Alerts per event, duplicates, split and merged incidents |  |  |
| Diagnosis | Root cause in top-k and affected-asset accuracy |  |  |
| Differentiation | Cyber/fault/maintenance event-level confusion matrix |  |  |
| Robustness | Drift, missing data, desynchronization and adversarial degradation |  |  |
| Generalization | Chronological plus asset, facility or version holdout |  |  |
| Operator response | Acknowledgement, investigation and correct-action time |  |  |
| Physical value | Consequence avoided or reduced where safely measurable |  |  |
| Reproducibility | Code, configuration, seeds, environment and runtime |  |  |

---

# 6. Integrated research and implementation roadmap

## 6.1 Benchmark design

The benchmark should be a versioned suite rather than a single merged file.

### Core tracks

- **Process attack detection:** SWaT, WaDi, BATADAL, and HAI.
- **Network/process fusion:** releases that provide aligned PCAP and historian data, plus CISS.
- **Power-domain analysis:** EPIC, Blaq_0, and UAH power data.
- **Network diversity:** ICS-NAD and the iTrust IoT honeypot as a non-process contrast.
- **Fault differentiation:** Tennessee Eastman, 3W, VSB, and selected normal/fault segments from security testbeds.
- **Drift and data quality:** Industrial Energy 2026, ESMI, Volve, and Open Industrial Data.
- **Transfer:** hold out an entire facility/testbed; never claim transfer based only on a random split within one dataset.

### Canonical event schema

Each event record should contain:

| Field | Meaning |
|---|---|
| `dataset_id` / `version` | Exact source and release |
| `event_id` | Stable unique identifier |
| `event_class` | Cyber, fault, maintenance, operating transition, or unknown |
| `start_time` / `end_time` | Labeled action/effect interval |
| `first_observable_time` | Earliest evidence available to the detector |
| `intervention_deadline` | Last modeled time for a defined mitigating action |
| `initiating_asset` | Root asset/tag/account when known |
| `affected_assets` | Propagation and consequence set |
| `attack_or_fault_type` | Controlled taxonomy plus original label |
| `evidence_modalities` | Process, network, endpoint, identity, controller, maintenance |
| `label_confidence` | Confirmed, approximate, inferred, disputed |
| `physical_consequence` | Observed or simulated effect and units |
| `recovery_end` | Return to stable/approved operation |

Do not redistribute restricted iTrust data. Store adapters, metadata, checksums, and user-side preparation scripts so authorized users can build the benchmark from their own copies.[40]

## 6.2 Phased program

| Phase | Work | Exit criterion |
|---|---|---|
| 1 — Inventory and baseline | Freeze versions and terms; build event tables; document label corrections; run simple baselines with fixed alarm aggregation | Runs are reproducible and every event maps to source timestamps and labels |
| 2 — Operational scoring | Add response margin, workload, diagnosis and fault differentiation; include maintenance/mode context; compare process, network and fused evidence | Scorecards expose missed, late and operationally costly event families |
| 3 — Generalization and resilience | Hold out times, assets, modes, versions and facilities; test sensor loss, frozen values, delay, clock skew, noise, replay and detector-aware attacks | Performance degradation and recovery are quantified |
| 4 — Operator and consequence validation | Run safe tabletop, simulator, range or testbed trials; measure comprehension, action, response time and consequence; define deployment governance | The detector provides positive response margin at acceptable workload |

## 6.3 Deployment acceptance gates

A detector should not be described as operationally ready unless it:

- detects the defined high-consequence event set with stated confidence;
- alarms before the intervention deadline for an agreed proportion of events;
- remains within a utility-approved false-alarm workload;
- identifies an actionable asset or evidence path;
- degrades safely under missing or bad data;
- separates common faults and maintenance from attacks at an acceptable rate;
- has tested rollback, fail-open/fail-safe behavior, and model/version governance; and
- has an owner who monitors drift and reviews post-deployment misses.

---

# 7. Defensive tabletop and simulation scenarios

Each exercise should define initial plant state, authorized changes, observable evidence by role, decision points, safe injects, intervention deadline, expected protection layers, and after-action questions. Exercises should not require live exploitation of production systems.

## 7.1 Chemical-feed manipulation

An unauthorized remote session changes a chemical setpoint. The HMI value, metering-pump capability, downstream analyzer, laboratory sample, and remote-access log provide different views. Test whether staff validate the physical condition, stop unsafe dosing, preserve evidence, and distinguish extreme display value from actual delivered concentration.

## 7.2 Pump or valve manipulation affecting storage and pressure

A distribution valve closes while upstream pumps continue to run. Test pressure and flow alarms, command/state consistency, safe cycling limits, field verification, and coordination across stations.

## 7.3 Wastewater aeration or lift-station manipulation

Blowers or pumps are stopped while one process measurement is falsified. Test independent dissolved-oxygen or level evidence, downstream consequences, manual operation, and environmental notification thresholds.

## 7.4 Manipulation concealed by falsified HMI values

The control action and displayed value are both altered. Operators must use independent instruments, local indicators, redundant sensors, and material-balance calculations.

## 7.5 Unauthorized PLC or SIS logic change

An engineering account downloads unapproved logic during an apparent maintenance window. Test checksum monitoring, mode-change alarms, dual authorization, comparison to the approved baseline, and safe restoration.

## 7.6 Electric breaker or relay manipulation

Multiple substations receive unusual switching commands. Test protocol-aware monitoring, command-origin allowlists, coordination with dispatch and field crews, and avoidance of unsafe automatic reclose behavior.

## 7.7 Coordinated loss of view and control

SCADA communications fail while remote physical state changes. Test manual verification, out-of-band communications, local control, restoration sequencing, and treatment of recovered but untrusted data.

## 7.8 Compromised vendor remote access

A contractor account logs in outside its schedule and accesses an engineering workstation. Test identity verification, session recording, least privilege, rapid revocation, and review of executed changes.

## 7.9 Insider or former-employee misuse

Valid credentials are used after a role change or termination. Test account lifecycle, shared-account elimination, dormant-account alerts, command attribution, and human-resources/security coordination.

---

# 8. Conclusions

Unauthorized digital control of physical infrastructure is established fact even though catastrophic utility events remain uncommon. The attack surface ranges from exposed HMIs and retained credentials to purpose-built industrial malware. Effective defense combines access control, controller and HMI auditing, process-aware checks, independent safeguards, and operators able to recognize when a technically valid command is operationally invalid.

Public datasets are sufficient for progress but too fragmented to justify readiness claims from one benchmark or one F1 score. Credible evaluation must preserve provenance, score distinct events and response time, measure workload and diagnosis, include faults and maintenance, and test transfer beyond the training facility. The objective is evidence that detection creates useful intervention time without overwhelming plant personnel.

---

# Appendix A. Source reconciliation notes

1. **Oldsmar:** retained as a disputed attempted-manipulation scenario. The report does not assert settled external attribution.
2. **Kemuri:** retained with low confidence because the victim is pseudonymous and the technical account is not independently reproducible.
3. **Metcalf:** retained only as a physical/cyber-convergence case; it was not a cyberattack.
4. **Monterrey/Mexican utility:** retained as AI-assisted IT compromise and attempted OT-adjacent access; no physical manipulation is claimed.
5. **SFPUC/ACWD:** retained as applicability contexts, not as victims of a documented incident.
6. **BATADAL:** official documentation establishes hourly historical SCADA data.
7. **ICS-NAD:** corrected to three ICS brands and 20 attack types from the 2026 data paper.
8. **Dataset counts:** counts are release-specific; the name of a dataset alone is insufficient provenance.

# Appendix B. Verified sources

1. MITRE, [Maroochy Water Breach, Campaign C0020](https://attack.mitre.org/campaigns/C0020/).
2. Marshall Abrams, MITRE, [Malicious Control System Cyber Security Attack Case Study—Maroochy Water Services](https://www.mitre.org/sites/default/files/pdf/08_1145.pdf).
3. MITRE ATT&CK, [2015 Ukraine Electric Power Attack, Campaign C0028](https://attack.mitre.org/campaigns/C0028/).
4. MITRE ATT&CK, [2016 Ukraine Electric Power Attack, Campaign C0025](https://attack.mitre.org/campaigns/C0025/).
5. MITRE ATT&CK, [Triton Safety Instrumented System Attack, Campaign C0030](https://attack.mitre.org/campaigns/C0030/).
6. CISA et al., [IRGC-Affiliated Cyber Actors Exploit PLCs in Multiple Sectors](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a).
7. U.S. Department of Justice, [Kansas Man Pleads Guilty to Water Facility Tampering](https://www.justice.gov/usao-ks/pr/kansas-man-pleads-guilty-water-facility-tampering).
8. MITRE ATT&CK, [Unitronics Defacement Campaign](https://attack.mitre.org/campaigns/C0031/).
9. SANS Institute, [What’s the Scoop on FrostyGoop](https://www.sans.org/blog/whats-the-scoop-on-frostygoop-the-latest-ics-malware-and-ics-controls-considerations/).
10. iTrust/SUTD, [SWaT dataset characteristics](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/swat/).
11. iTrust/SUTD, [WaDi dataset characteristics](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/wadi/).
12. BATADAL, [Datasets](https://www.batadal.net/data.html) and [Design Challenge](https://www.batadal.net/challenge.html).
13. iTrust/SUTD, [EPIC testbed](https://www.sutd.edu.sg/itrust/epic/) and [EPIC dataset paper](https://itrust.sutd.edu.sg/wp-content/uploads/2021/01/EPIC_Dataset_Paper_CPS4CIP_Submission.pdf).
14. iTrust/SUTD, [CISS 2019 Technical Report](https://itrust.sutd.edu.sg/wp-content/uploads/2023/03/CISS-Technical-Report-2019_final_website.pdf).
15. HAI Project, [HIL-based Augmented ICS Security Dataset](https://github.com/icsdataset/hai).
16. iTrust/SUTD, [IoT dataset characteristics](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/dataset-characteristics/iot/).
17. Zhou et al., [A dataset collected in real-world industrial control systems for network attack detection](https://doi.org/10.1038/s41597-026-06738-x), *Scientific Data* (2026).
18. University of Alabama in Huntsville, [ICS datasets project report](https://ece.uah.edu/~thm0009/icsdatasets/MSU_SCADA_Final_Report.pdf).
19. Reinartz, Kulahci, and Ravn, [An extended Tennessee Eastman simulation dataset](https://doi.org/10.1016/j.compchemeng.2021.107281).
20. Vargas et al., [3W Dataset 2.0.0](https://doi.org/10.1038/s41597-026-07225-z), *Scientific Data* (2026).
21. Equinor, [Volve field dataset](https://www.equinor.com/energy/volve-data-sharing).
22. Cognite, [Open Industrial Data](https://www.cognite.com/hubfs/cognite-resources/2023-white-paper-open-industrial-data.pdf).
23. Electricity Supply Monitoring Initiative, [ESMI voltage dataset](https://doi.org/10.7910/DVN/CLLZZM), Harvard Dataverse.
24. Michau et al., [Interpretable Detection of Partial Discharge in Power Lines](https://pmc.ncbi.nlm.nih.gov/articles/PMC8003486/).
25. Flynn et al., [An Open Industrial Energy Dataset](https://doi.org/10.3390/data11050101), *Data* (2026).
26. CISA et al., [Defending OT Operations Against Ongoing Pro-Russia Hacktivist Activity](https://www.cisa.gov/news-events/alerts/2024/05/01/cisa-and-partners-release-fact-sheet-defending-ot-operations-against-ongoing-pro-russia-hacktivist).
27. EPA and CISA, [Internet-Exposed HMIs Pose Cybersecurity Risks to Water and Wastewater Systems](https://www.cisa.gov/sites/default/files/2024-12/joint-factsheet-epa-cisa-internet-exposed-human-machine-interfaces-508c.pdf).
28. CISA, FBI, and EPA, [Top Cyber Actions for Securing Water Systems](https://www.cisa.gov/sites/default/files/2024-03/fact-sheet-top-cyber-actions-for-securing-water-systems.pdf).
29. INCIBE-CERT, [Aurora vulnerability: origin, explanation and solutions](https://www.incibe.es/en/incibe-cert/blog/aurora-vulnerability-origin-explanation-and-solutions).
30. U.S. Department of Justice, [Charges Against Seven Iranians, including Bowman Dam access](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-seven-iranians-conducting-coordinated).
31. Congressional Research Service, [Physical Security of the U.S. Power Grid](https://crsreports.congress.gov/product/pdf/R/R43604).
32. U.S. Department of Energy, [Assessment of Electricity Disruption Incident Response Capabilities](https://www.energy.gov/sites/prod/files/2018/05/f51/EO13800%20electricity%20subsector%20report.pdf).
33. Verizon, [2016 Data Breach Digest](https://www.verizon.com/business/resources/reports/2016-data-breach-digest.pdf).
34. Idaho National Laboratory CyOTE, [Remote Access Attack on Oldsmar Water Treatment Facility 2021](https://cyote.inl.gov/content/uploads/24/2025/12/CyOTE-Case-Study_Oldsmar.pdf).
35. WUSF, [Official says “hack” of Oldsmar water treatment plant did not happen](https://www.wusf.org/local-state/2023-04-13/official-hack-oldsmar-city-water-treatment-plant-2021-didnt-happen).
36. State Service of Special Communications and Information Protection of Ukraine, [Heavy cyberattack on Ukraine’s energy sector prevented](https://cip.gov.ua/en/news/poperedzhena-masshtabna-kiberataka-na-energetichnii-sektor-ukrayini).
37. CERT-EU, [Cyber Brief, August 2025](https://cert.europa.eu/publications/threat-intelligence/cb25-09/pdf).
38. Associated Press, [Norwegian police link pro-Russian hackers to dam sabotage](https://apnews.com/article/16673f35c17aacf5ed871918136bdf6f).
39. U.S. House Committee testimony of Virginia Wright, [May 21, 2026](https://docs.house.gov/meetings/SY/SY18/20260521/119285/HHRG-119-SY18-Wstate-WrightV-20260521.pdf).
40. iTrust/SUTD, [Dataset terms of usage](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/terms-of-usage/) and [request form](https://www.sutd.edu.sg/itrust/request-for-datasets/).

# Appendix C. Supplied source documents consolidated

- *Activate agent mode (1).pdf*
- *Cyber-Physical Attacks on Water, Wastewater, and Electric Utilities: Incidents, Detection, and Defensive Design.pdf*
- *Deep Research Analysis of the Attached Cyber-Physical Utility Prompt.pdf*
- *Utility Cyber-Physical Threat Analysis.pdf*
- *Deep Research on ICS Industrial Datasets Across Water, Power, Oil & Gas, Energy, and Emissions.md*
- *deep-research-report (3).md*
- *deep-research-report (4).md*
- *Public Industrial Dataset Inventory and Threat-Coverage Audit.docx*
- *Operational Evaluation of OT Anomaly Detection.pdf*
- *Proposed Report and Research Roadmap.pdf*
- Individual profiles in `industrial_datasets/`
