# AEGISCAN – Week 12 Final Security Test Report

## 1. Purpose

This report documents the cybersecurity testing performed on the AEGISCAN simulated BMS and CAN communication system.

It consolidates the Week 8 CAN security classification tests and Week 9 AegisCAN detection-engine tests.

## 2. Security Testing Scope

The implemented security tests cover:

- Normal CAN traffic classification.
- Spoofing detection.
- Replay detection.
- CAN flooding detection.
- Unauthorized CAN identifiers.
- Unknown CAN identifiers.
- Invalid CAN payload length.
- Abnormal CAN message rate.
- Abnormal message timing.
- Sensor range anomalies.
- Sudden sensor-value changes.
- Missing and stale CAN messages.

## 3. Week 8 – CAN Security Classification

### 3.1 Dataset

The Week 8 security detector analyzes the simulated dataset:

`data/security_dataset.csv`

Detection results are stored in:

`data/security_detection_results.csv`

### 3.2 Verified Dataset Classification

| Classification | Expected Messages | Test Result |
|---|---:|---|
| Normal traffic | 252 | PASS |
| Spoofing | 5 | PASS |
| Replay | 5 | PASS |
| Flooding | 5 | PASS |
| Unauthorized | 5 | PASS |
| Total anomalous messages | 20 | PASS |
| Total messages | 272 | PASS |

### 3.3 Additional Output Validation

The automated tests verify that the detection results contain:

- timestamp
- can_id
- original_label
- detected_status
- detected_attack
- detection_reason

The tests also verify that the security dataset and generated detection results exist.

### 3.4 Week 8 Test Result

Test module: `tests/test_can_security.py`

Tests executed: 10

Tests passed: 10

Tests failed: 0

## 4. Week 9 – AegisCAN Detection Engine

The Week 9 detection engine is tested independently using constructed CAN message records.

Test module: `tests/test_week9_detection_engine.py`

| Test Scenario | Expected Detection | Result |
|---|---|---|
| Normal CAN traffic | No alerts | PASS |
| Unknown CAN ID | UNKNOWN_ID | PASS |
| Invalid payload length | PAYLOAD_ANOMALY | PASS |
| Abnormal message rate | RATE_ANOMALY | PASS |
| Abnormal message timing | TIMING_ANOMALY | PASS |
| Sensor range anomaly | SENSOR_RANGE | PASS |
| Sudden sensor change | SUDDEN_CHANGE | PASS |
| Replay detection | REPLAY | PASS |
| Missing and stale messages | MISSING_MESSAGE / STALE_MESSAGE | PASS |

### 4.1 Week 9 Test Result

Tests executed: 9

Tests passed: 9

Tests failed: 0

## 5. Combined Security Test Summary

| Security Test Layer | Tests | Passed | Failed |
|---|---:|---:|---:|
| Week 8 CAN security classification | 10 | 10 | 0 |
| Week 9 detection engine | 9 | 9 | 0 |
| **Total** | **19** | **19** | **0** |

## 6. Evidence References

- Week 8 test implementation: `tests/test_can_security.py`
- Week 9 test implementation: `tests/test_week9_detection_engine.py`
- Security dataset: `data/security_dataset.csv`
- Security detection results: `data/security_detection_results.csv`
- Complete regression evidence: `week12_final_test_results.txt`

## 7. Security Testing Limitations

The security tests operate on simulated CAN message datasets and constructed test inputs.

They verify the implemented detection rules and classification behaviour. They do not establish resistance to real-world vehicle attacks or validate security on physical CAN hardware.

The project does not claim production automotive cybersecurity certification or complete protection against all possible CAN attacks.

## 8. Conclusion

The Week 8 and Week 9 security test modules completed with 19 passed tests and 0 failures.

The results demonstrate the implemented software-level CAN security classification and anomaly detection capabilities within the AEGISCAN simulation environment.
