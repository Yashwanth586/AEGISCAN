# AEGISCAN – Week 12 Final Test Plan

## 1. Purpose

The purpose of this document is to define the final software verification and testing approach for the AEGISCAN simulated Battery Management System (BMS) and CAN cybersecurity system.

This plan consolidates the original BMS and CAN functional tests with the additional security, detection-engine, fault-injection, and system-integration tests developed during subsequent project weeks.

## 2. Test Objectives

The final testing objectives are:

- Verify normal BMS operation and battery protection logic.
- Verify voltage, current, and temperature fault detection.
- Verify contactor and cell-balancing behaviour.
- Verify CAN message identifiers, payloads, encoding, and decoding.
- Verify rejection of invalid CAN identifiers and payloads.
- Verify CAN security classification and anomaly detection.
- Verify detection of replay, flooding, spoofing, timing, and other abnormal conditions covered by the implemented tests.
- Verify fault-injection scenarios.
- Verify the Week 11 integrated BMS-to-CAN processing pipeline.
- Confirm repeatable automated regression test execution.

## 3. Test Scope

### 3.1 In Scope

- BMS functional and protection testing.
- Battery voltage, current, and temperature monitoring.
- Contactor and cell-balancing logic.
- CAN message generation and validation.
- CAN encoding and decoding.
- CAN security dataset classification.
- Week 9 cybersecurity detection engine.
- Fault-injection test cases.
- Week 11 integrated processing and alert generation.
- Automated regression testing using pytest.

### 3.2 Out of Scope

- Physical EV battery-pack testing.
- Testing on a production vehicle CAN network.
- Real ECU hardware validation.
- Physical CAN bus penetration testing.
- Real-world electromagnetic interference testing.
- Automotive production certification.

## 4. Test Environment

| Item | Configuration |
|---|---|
| Operating System | Windows |
| Programming Language | Python |
| Python Version | 3.14.8 |
| Test Framework | pytest |
| Data Processing | Pandas |
| Dashboard | Streamlit |
| Project | AEGISCAN |
| Test Environment | Python virtual environment |
| Source Control | Git and GitHub |

## 5. Test Methodology

The project uses automated software testing with pytest.

The general test procedure is:

1. Prepare the required input data or test condition.
2. Execute the relevant BMS, CAN, security, or integration function.
3. Compare the actual output with the expected result.
4. Verify the expected detection, validation, or exception behaviour.
5. Record the test result as PASS or FAIL.

## 6. Test Categories

### 6.1 Functional Testing

Validates normal BMS operation, fault detection, contactor control, cell balancing, CAN message generation, and data decoding.

### 6.2 Boundary Testing

Validates configured voltage, current, and temperature limits, together with signed and unsigned 16-bit data boundaries.

### 6.3 Negative Testing

Checks fault conditions and invalid inputs, including invalid CAN identifiers and incorrect payload lengths.

### 6.4 Cybersecurity Testing

Checks the implemented CAN security classification and detection logic, including unauthorized identifiers, abnormal message rates, timing anomalies, replay, stale messages, and missing messages.

### 6.5 Fault-Injection Testing

Checks the implemented simulated fault scenarios, including voltage, temperature, invalid SOC, missing CAN messages, and abnormal CAN frequency.

### 6.6 Integration Testing

Checks the Week 11 integrated processing pipeline, including CAN frame generation, decoding, rolling-counter behaviour, and cybersecurity alert generation.

## 7. Pass/Fail Criteria

A test is marked PASS when the actual system behaviour matches the expected result.

A test is marked FAIL when the actual behaviour differs from the expected result or when an expected exception or detection is not produced.

The final regression run is considered successful when all collected automated tests pass.


## 8. Final Regression Test Summary

The final automated regression test suite was executed using:

`python -m pytest -v`

| Test Module | Passed |
|---|---:|
| BMS Model | 13 |
| CAN Security | 10 |
| CAN Validation | 15 |
| Fault Injection | 5 |
| Week 11 Integration | 9 |
| Week 9 Detection Engine | 9 |
| **Total** | **61** |

Final Result:
- Total Tests: 61
- Passed: 61
- Failed: 0
- Execution Time: 0.74 seconds

The results demonstrate successful execution of the implemented software regression tests under the configured simulation environment.
