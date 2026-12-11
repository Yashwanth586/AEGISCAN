# AEGISCAN – Final Project Report

## 1. Abstract

AegisCAN is a software-based prototype focused on CAN bus cybersecurity in Electric Vehicle (EV) battery systems. The project combines Battery Management System (BMS) simulation, CAN message generation and decoding, security analysis, rule-based intrusion detection, machine-learning-based anomaly detection, automated testing and dashboard visualization.

The system uses simulated battery measurements and CAN traffic to examine normal and anomalous communication. It supports the study of spoofing, replay, flooding and unauthorized CAN messages. An Isolation Forest model was also evaluated using engineered CAN traffic features.

The final integrated demonstration generated 105 CAN frames from five battery samples, decoded all 105 records and produced zero alerts during normal-operation simulation. The latest regression test execution completed with 61 passed tests and zero failures.

The project is a research and learning prototype. It has not been validated on a physical EV, real CAN hardware or a production vehicle network.

## 2. Introduction

Modern Electric Vehicles use Electronic Control Units (ECUs) to exchange information through communication networks. The Controller Area Network (CAN) is widely used for communication between vehicle systems, including Battery Management Systems.

Traditional CAN communication has limited built-in security mechanisms. Consequently, malicious or abnormal messages may affect the reliability and trustworthiness of vehicle communication.

AegisCAN was developed to study these cybersecurity concerns through a controlled software simulation. The project focuses on battery-related CAN communication, traffic analysis, anomaly detection, security testing and monitoring.

## 3. Problem Statement

Traditional CAN communication does not provide comprehensive built-in protection against threats such as message injection, spoofing, replay and Denial-of-Service (DoS).

Manually identifying suspicious communication can be difficult when many messages are transmitted across a vehicle network.

AegisCAN addresses this problem by providing a prototype that processes simulated CAN traffic, analyzes message characteristics, identifies suspicious communication and displays monitoring results.

## 4. Project Objectives

The main objectives are:

1. Understand EV, battery, BMS and CAN communication fundamentals.
2. Develop a simulated battery and BMS environment.
3. Generate and decode BMS-related CAN messages.
4. Analyze CAN message identifiers, payloads, frequencies and timing.
5. Simulate selected CAN cybersecurity threats.
6. Implement rule-based anomaly detection.
7. Explore feature engineering and machine-learning-based detection.
8. Validate functionality through automated testing.
9. Integrate the system and visualize results through a dashboard.
10. Document system architecture, requirements, testing and limitations.

## 5. Project Scope

The project covers:

- Electric Vehicle battery-system fundamentals.
- Battery Management System modelling.
- Battery voltage, current, temperature, SOC and SOH.
- CAN message generation, logging and decoding.
- CAN security simulation and traffic classification.
- Rule-based anomaly detection.
- Feature engineering and Isolation Forest evaluation.
- Fault injection and validation.
- System integration and dashboard visualization.
- Automated regression testing.

The implementation uses simulated battery and CAN data. Real vehicle deployment and physical ECU integration are outside the current scope.

## 6. System Architecture

The final integrated software flow is:

Battery Simulation Data
        |
        v
Battery Management System
        |
        v
CAN Message Generation
        |
        v
CAN Message Stream
        |
        v
CAN Decoding
        |
        v
Week 9 Detection Engine
        |
        v
Generated CSV Outputs
        |
        v
Streamlit Monitoring Dashboard

### 6.1 Battery Simulation

Battery measurements are loaded from:

`data/battery_data.csv`

The dataset contains the following measurement fields:

- Voltage_V
- Current_A
- Temperature_C
- SOC_percent
- SOH_percent

### 6.2 Battery Management System

The BMS model processes battery measurements and evaluates system conditions. It includes battery-state monitoring, contactor status and cell-balancing logic.

### 6.3 CAN Message Generation

The system generates four BMS-related CAN message types:

| CAN ID | Function | Configured frequency |
|---|---|---:|
| 0x180 | Battery measurements | 100 Hz |
| 0x200 | Battery status | 50 Hz |
| 0x300 | Thermal status | 50 Hz |
| 0x400 | BMS health | 10 Hz |

The generated messages use an 8-byte payload. The integration module also maintains a rolling counter in byte 4 of CAN ID 0x180 for replay-related detection.

### 6.4 CAN Decoding

The CAN decoder converts generated CAN payloads into engineering measurements and status information for analysis.

### 6.5 Detection Engine

The Week 9 detection engine evaluates CAN traffic using detection rules. Its anomaly categories include:

- UNKNOWN_ID
- RATE_ANOMALY
- TIMING_ANOMALY
- PAYLOAD_ANOMALY
- SENSOR_RANGE
- SUDDEN_CHANGE
- REPLAY
- MISSING_MESSAGE
- STALE_MESSAGE

### 6.6 Dashboard

The Streamlit dashboard presents generated system data through five main sections:

1. System Overview
2. CAN Bus Monitoring
3. Decoded BMS Measurements
4. Cybersecurity Monitoring
5. System Health and QA

The dashboard reads generated CSV files. It does not receive live traffic from a physical vehicle CAN network.

## 7. Threat Model and Security Requirements

The Week 8 threat model focuses on the BMS and CAN communication in the simulated EV environment.

### 7.1 Protected Assets

- Battery voltage
- Battery current
- Battery temperature
- State of Charge
- State of Health
- Contactor status
- Cell-balancing status
- Battery fault status
- CAN communication

### 7.2 Authorized CAN Identifiers

The simulated BMS communication uses:

- 0x180 – Battery measurements
- 0x200 – Battery status
- 0x300 – Thermal status
- 0x400 – BMS health

### 7.3 Simulated Threat Categories

The Week 8 security implementation covers:

1. Spoofing – fabricated CAN payloads.
2. Replay – repeated previously observed CAN messages.
3. Flooding – excessive CAN message transmission.
4. Unauthorized messages – messages using an unapproved CAN identifier.

The security requirements also cover normal and anomalous traffic classification, attack identification, detection results and automated validation.

### 7.4 Security Dataset

The later 272-record security dataset documented in the Week 10 report contains:

| Traffic category | Records |
|---|---:|
| Normal | 252 |
| Spoofing | 5 |
| Replay | 5 |
| Flooding | 5 |
| Unauthorized | 5 |
| Total | 272 |

The original Week 8 requirements document specified an initial expectation of 60 records, comprising 40 normal and 20 anomalous records. The later dataset contains the same 20 anomalous records alongside an expanded normal-traffic set.

## 8. Feature Engineering and Machine Learning

Week 10 introduced feature engineering and an Isolation Forest model for CAN anomaly detection.

### 8.1 Engineered Features

Ten features were generated:

1. can_id_numeric
2. frequency_hz
3. payload_length
4. byte_mean
5. byte_std
6. byte_min
7. byte_max
8. zero_bytes
9. nonzero_bytes
10. inter_arrival_s

The engineered dataset was saved as:

`data/week10_engineered_features.csv`

### 8.2 Dataset Split

| Dataset | Records |
|---|---:|
| Training | 189 |
| Testing | 83 |
| Total | 272 |

### 8.3 Isolation Forest Results

| Metric | Result |
|---|---:|
| Accuracy | 96.39% |
| Precision | 86.96% |
| Recall | 100% |
| F1 score | 93.02% |

### 8.4 Confusion Matrix

| Actual / Predicted | Normal | Anomalous |
|---|---:|---:|
| Normal | 60 | 3 |
| Anomalous | 0 | 20 |

The model correctly classified all 20 anomalous test records. Three normal records were incorrectly classified as anomalous.

### 8.5 Detection Comparison

The Week 10 report records the following comparison:

| Metric | Week 9 Rule-Based | Week 10 Isolation Forest |
|---|---:|---:|
| Accuracy | 100% | 96.39% |
| Precision | 100% | 86.96% |
| Recall | 100% | 100% |
| F1 score | 100% | 93.02% |

On the evaluated dataset, the rule-based system performed better overall. The machine-learning experiment provided an additional method for identifying unusual traffic patterns.

These results describe the documented evaluation dataset and should not be interpreted as guaranteed performance on real vehicle networks.

## 9. Fault Injection and Validation

AegisCAN includes a separate fault-injection module and automated tests covering simulated fault scenarios.

The fault-injection test module is validated independently. It is not directly invoked by the Week 11 integration entry point.

This distinction is maintained between the separately tested fault-injection functionality and the final normal-operation integration demonstration.

## 10. System Integration

The Week 11 integration module is:

`src/week11_integration.py`

It performs the following operations:

1. Loads and validates battery simulation data.
2. Creates BMS frames from battery measurements.
3. Generates CAN messages at configured frequencies.
4. Maintains the rolling counter.
5. Decodes generated CAN messages.
6. Executes the Week 9 detection engine.
7. Saves CAN, decoded-data and alert CSV files.

### 10.1 Integration Output Files

- `data/week11_integrated_can.csv`
- `data/week11_decoded_data.csv`
- `data/week11_alerts.csv`

### 10.2 Verified Integration Results

| Parameter | Week 12 demonstration |
|---|---:|
| Battery samples loaded | 5 |
| CAN frames generated | 105 |
| Decoded records | 105 |
| Detection alerts | 0 |
| Simulation duration | 0.50 seconds |
| Unique CAN IDs | 4 |

The normal-operation demonstration completed successfully and reported no anomalies.

## 11. Dashboard Verification

The dashboard is implemented in:

`src/week11_dashboard.py`

The dashboard was launched and visually inspected.

The reviewed dashboard showed:

- System overview and battery measurements.
- CAN bus monitoring.
- Decoded BMS measurements.
- Cybersecurity monitoring.
- System health and QA information.

Separate voltage, current and temperature charts were displayed. The duplicate decoded-data table identified during QA was removed.

The dashboard uses generated CSV data and is a monitoring interface for the simulation rather than a live vehicle monitoring system.

## 12. Testing and Verification

Automated tests were executed using pytest.

Command:

`python -m pytest -v`

### 12.1 Test Module Distribution

| Test module | Tests passed |
|---|---:|
| test_bms_model.py | 13 |
| test_can_security.py | 10 |
| test_can_validation.py | 15 |
| test_fault_injection.py | 5 |
| test_week11_integration.py | 9 |
| test_week9_detection_engine.py | 9 |
| Total | 61 |

### 12.2 Latest Regression Test Result

| Parameter | Result |
|---|---:|
| Tests collected | 61 |
| Tests passed | 61 |
| Tests failed | 0 |
| Execution time | 0.74 seconds |

The latest execution evidence is stored in:

`week12_final_test_results.txt`

The test suite covers BMS behaviour, CAN security classification, CAN validation, fault injection, Week 9 detection and Week 11 integration.

### 12.3 Requirements Traceability

The original requirements traceability work maps 28 BMS and CAN requirements to test cases TC-01 through TC-28.

The Week 12 final traceability document records all 28 original mappings as passed. The 61-test regression suite provides additional verification beyond those 28 original requirement mappings.

## 13. Technologies Used

The project uses the following tools and technologies:

- Python – application and simulation development.
- Pandas – tabular data processing.
- NumPy – numerical operations.
- Scikit-learn – Isolation Forest experiment.
- Matplotlib – statistical visualization.
- Streamlit – monitoring dashboard.
- Pytest – automated testing.
- Git – version control.
- GitHub – source-code repository.
- CSV – simulation data and generated results.

## 14. Project Limitations

The current AegisCAN implementation has the following limitations:

1. Battery and CAN traffic are simulated.
2. The final integration demonstration uses five battery samples.
3. The demonstration duration is 0.50 seconds.
4. Dashboard data is loaded from generated CSV files rather than live vehicle traffic.
5. No physical EV, BMS hardware or ECU integration has been performed.
6. No physical CAN bus validation has been performed.
7. The machine-learning evaluation is based on the documented dataset and split.
8. Production deployment and automotive certification are outside the project scope.

## 15. Future Enhancements

Possible future improvements include:

- Integrating physical CAN hardware for controlled laboratory testing.
- Evaluating additional real-world CAN datasets.
- Extending the detection engine with additional detection methods.
- Investigating machine-learning false positives.
- Exploring combined rule-based and machine-learning detection.
- Improving dashboard data acquisition for continuous monitoring.
- Evaluating hardware and real-time performance.
- Studying secure communication and automotive security mechanisms.

These are proposed enhancements and are not claimed as completed project features.

## 16. Conclusion

AegisCAN was developed as a simulation-based CAN cybersecurity prototype for EV battery-system communication.

The project combines BMS modelling, CAN message generation and decoding, simulated security threats, rule-based intrusion detection, feature engineering, Isolation Forest evaluation, fault-injection testing and dashboard visualization.

The final integration demonstration processed five battery samples, generated 105 CAN frames, decoded 105 records and reported zero detection alerts during normal operation.

The latest automated regression execution passed all 61 tests with zero failures. The original 28 BMS and CAN requirements are also mapped to their corresponding test cases in the final traceability documentation.

The project demonstrates a structured approach to studying CAN cybersecurity in an EV BMS context. Its results are limited to the controlled simulation and documented test environment. Further hardware-based testing and real-world dataset evaluation would be required before considering practical vehicle deployment.

## 17. Supporting Project Evidence

The following documents and files provide supporting evidence:

- `docs/project-charter.md`
- `docs/problem-statement.md`
- `docs/architecture.md`
- `docs/threat-model.md`
- `docs/security-requirements.md`
- `docs/requirements-traceability-matrix.md`
- `docs/week10-report.md`
- `docs/week11_qa_report.md`
- `docs/week12-final-architecture.md`
- `docs/week12-final-test-plan.md`
- `docs/week12-final-security-test-report.md`
- `docs/week12-final-traceability-matrix.md`
- `week12_final_test_results.txt`
- `week12_final_demo_results.txt`

---
**Project:** AegisCAN – CAN Bus Cybersecurity and Intrusion Detection System
**Final phase:** Week 12 – Industry Readiness and Final Engineering Review
**Implementation scope:** Simulation-based prototype
