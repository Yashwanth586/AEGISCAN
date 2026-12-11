# AEGISCAN – Week 12 Final System Architecture

## 1. Introduction

AEGISCAN (Automotive Embedded Guardian & Intelligent CAN Security Analytics) is a simulation-based automotive cybersecurity project designed to monitor Controller Area Network (CAN) communication in an Electric Vehicle (EV) Battery Management System (BMS).

The system combines battery simulation, BMS processing, CAN message generation, message decoding, cybersecurity detection, fault testing, and dashboard visualization.

## 2. Final System Architecture

The implemented processing pipeline is:

1. EV battery simulation
2. BMS processing
3. CAN message generation
4. CAN data stream creation
5. CAN message decoding
6. Cybersecurity detection
7. Alert generation
8. CSV output generation
9. Streamlit dashboard visualization

## 3. Main System Components

### 3.1 Battery Simulation

The system uses simulated battery measurements stored in `data/battery_data.csv`.

The dataset contains:
- Pack voltage (V)
- Current (A)
- Temperature (°C)
- State of Charge (SOC)
- State of Health (SOH)

### 3.2 Battery Management System

The BMS model processes battery measurements and supports:
- Battery condition monitoring.
- Overvoltage and undervoltage detection.
- Overcurrent detection.
- Overtemperature detection.
- Contactor status management.
- Cell balancing logic.

Implementation: `src/bms_model.py`.

### 3.3 CAN Message Generation

The CAN message generator converts BMS measurements into CAN frames.

The system uses four authorized CAN identifiers:

| CAN ID | Message Type | Expected Frequency |
|---|---|---:|
| 0x180 | Battery Measurements | 100 Hz |
| 0x200 | Battery Status | 50 Hz |
| 0x300 | Thermal Status | 50 Hz |
| 0x400 | BMS Health | 10 Hz |

Each generated CAN frame uses an 8-byte payload.

The integrated stream also uses a rolling counter in byte 4 of CAN ID 0x180 to support replay detection.

### 3.4 CAN Decoding and Validation

The CAN decoder reconstructs engineering measurements from generated CAN payloads.

The validation layer checks:
- Authorized CAN identifiers.
- CAN payload length.
- Measurement encoding and decoding.
- Signed and unsigned 16-bit boundary values.
- Battery fault and contactor status encoding.

### 3.5 Cybersecurity Detection

AEGISCAN contains two security-testing layers.

**Week 8 – CAN Security Classification**

The security testing evaluates simulated CAN traffic for:
- Spoofing
- Replay
- Flooding
- Unauthorized CAN messages
- Normal traffic

The security dataset contains 272 simulated messages.

**Week 9 – Detection Engine**

The detection engine evaluates CAN traffic using configured detection rules:

| Detection Rule | Purpose |
|---|---|
| UNKNOWN_ID | Identifies unauthorized CAN identifiers |
| RATE_ANOMALY | Detects excessive message rates |
| TIMING_ANOMALY | Detects unexpected message intervals |
| PAYLOAD_ANOMALY | Identifies invalid payload formats or lengths |
| SENSOR_RANGE | Detects measurements outside configured limits |
| SUDDEN_CHANGE | Detects unexpected sensor changes |
| REPLAY | Identifies repeated rolling-counter values |
| MISSING_MESSAGE | Identifies expected messages that are absent |
| STALE_MESSAGE | Identifies messages not received within the expected interval |

The detection engine generates alerts containing anomaly information and severity details.

### 3.6 Fault Injection and Testing

The project includes controlled fault-injection tests to evaluate abnormal operating conditions.

These tests cover:
- Voltage fault injection.
- Temperature fault injection.
- Invalid SOC injection.
- Missing CAN message injection.
- Abnormal CAN frequency injection.

Fault injection is maintained as a separate testing module rather than being directly invoked by the Week 11 integration script.

## 4. Week 11 System Integration

The integration module is implemented in `src/week11_integration.py`.

It performs the following operations:

1. Loads and validates battery simulation data.
2. Creates BMS frames from battery measurements.
3. Generates CAN messages at configured frequencies.
4. Adds the rolling counter to battery measurement messages.
5. Decodes generated CAN frames.
6. Executes the Week 9 detection engine.
7. Saves the integrated results as CSV files.

### 4.1 Integration Output Files

| Output File | Purpose |
|---|---|
| `data/week11_integrated_can.csv` | Generated CAN traffic |
| `data/week11_decoded_data.csv` | Decoded BMS measurements |
| `data/week11_alerts.csv` | Cybersecurity detection alerts |

## 5. Monitoring Dashboard

The Streamlit dashboard is implemented in `src/week11_dashboard.py`.

It reads the integration CSV files and presents five monitoring sections:

1. **System Overview** – Displays voltage, current, temperature, SOC and SOH.
2. **CAN Bus Monitoring** – Displays CAN frame counts, CAN IDs and traffic records.
3. **Decoded BMS Measurements** – Displays decoded measurements and charts.
4. **Cybersecurity Monitoring** – Displays detected anomalies and alert information.
5. **System Health and QA** – Displays integration and testing status.

The dashboard uses generated CSV files. It does not directly monitor a live vehicle CAN network.

## 6. Software Architecture and Technologies

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas |
| Automated Testing | Pytest |
| Visualization | Streamlit |
| Data Storage | CSV files |
| Development Environment | Python Virtual Environment |
| Version Control | Git and GitHub |

## 7. Verification and Testing

The final automated regression test execution was performed using:

`python -m pytest -v`

Verified test results:

| Test Module | Passed |
|---|---:|
| BMS Model | 13 |
| CAN Security | 10 |
| CAN Validation | 15 |
| Fault Injection | 5 |
| Week 11 Integration | 9 |
| Week 9 Detection Engine | 9 |
| **Total** | **61** |

Final recorded execution:
- Total tests: 61
- Passed: 61
- Failed: 0
- Execution time: 0.74 seconds

Test evidence is stored in `week12_final_test_results.txt`.

## 8. Project Scope and Limitations

AEGISCAN is a simulation-based engineering prototype.

The current implementation:
- Uses simulated battery measurements.
- Generates simulated CAN traffic.
- Uses configured cybersecurity detection rules.
- Stores integration outputs in CSV files.
- Displays generated data through a Streamlit dashboard.

The current project does not establish:
- Live communication with a physical EV CAN network.
- Validation on a physical battery pack or vehicle ECU.
- Real-world electromagnetic interference performance.
- Production-level automotive cybersecurity certification.

The test results demonstrate the software behaviour under the implemented simulation scenarios. They do not establish physical vehicle or production-system validation.

## 9. Future Improvements

Potential future development includes:
- Integration with physical CAN interfaces.
- Real-time CAN traffic monitoring.
- Hardware-in-the-loop testing.
- Additional cybersecurity detection algorithms.
- Advanced anomaly detection using machine learning.
- Improved alert logging and reporting.
- Validation in an actual EV BMS environment.

## 10. Conclusion

The final AEGISCAN architecture integrates battery simulation, BMS processing, CAN communication, message decoding, cybersecurity detection, fault testing and dashboard visualization.

The Week 11 integration module connects the major software components into a common processing pipeline.

The Week 12 regression test execution recorded 61 passing tests with no failures.

AEGISCAN demonstrates a functional simulation-based prototype for EV BMS and CAN cybersecurity monitoring within the limitations of its current software-only implementation.
