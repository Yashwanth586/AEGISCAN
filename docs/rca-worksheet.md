# AEGISCAN Week 7 – Root Cause Analysis Worksheet



## 1. RCA Purpose



The purpose of this worksheet is to document the analysis of controlled faults introduced into the simulated AEGISCAN BMS/CAN system.



The analysis follows:



**Fault Injection → Observation → Diagnosis → Root Cause**



## 2. RCA Results



| Fault ID | Injected Condition | Observation | Diagnosis | Root Cause | Result |
|---|---|---|---|---|---|
| FI-01 | Pack voltage = 500 V | BMS reports OVER_VOLTAGE and contactor opens | Voltage exceeded 450 V limit | Controlled voltage injection exceeded BMS threshold | PASS |
| FI-02 | Temperature = 75 °C | BMS reports OVER_TEMPERATURE and contactor opens | Temperature exceeded 60 °C limit | Controlled temperature injection exceeded BMS threshold | PASS |
| FI-03 | SOC = 120% | CAN encoding raises ValueError | SOC outside valid range rejected | Injected SOC exceeded 0–100% range | PASS |
| FI-04 | Present CAN ID 0x300 removed (primary test scenario) | Required message is absent | Missing CAN message detected | Controlled removal of CAN ID 0x300 | PASS |
| FI-05 | CAN ID 0x180 = 1000 Hz | Frequency exceeds 500 Hz threshold | Abnormal CAN frequency detected | Controlled frequency injection exceeded configured threshold | PASS |



## 3. Evidence Logs



### FI-01 – Over-Voltage



- Injection value: 500 V

- Expected fault: `OVER_VOLTAGE`

- Observed fault: `OVER_VOLTAGE`

- Contactor: `OPEN`

- Status: PASS



### FI-02 – Over-Temperature



- Injection value: 75 °C

- Expected fault: `OVER_TEMPERATURE`

- Observed fault: `OVER_TEMPERATURE`

- Contactor: `OPEN`

- Status: PASS



### FI-03 – Invalid SOC



- Injection value: 120%

- Expected behaviour: Invalid SOC rejected

- Observed behaviour: `INVALID_SOC_REJECTED`

- Status: PASS



### FI-04 – Missing CAN Message



- Successful primary test scenario: required CAN ID `0x300` was present and removed.

- Expected fault: Missing CAN message

- Observed fault: `MISSING_CAN_MESSAGE`

- Status: PASS

For a present required CAN ID, the function removes that ID and reports
`MISSING_CAN_MESSAGE`. This FI-04 record is the successful primary test
scenario using present ID `0x300`. If the requested required ID was already
absent, the function reports `PREEXISTING_MISSING_CAN_MESSAGE`. An
unsupported ID is rejected with `ValueError`.



### FI-05 – Abnormal CAN Frequency



- CAN ID: `0x180`

- Injected frequency: 1000 Hz

- Threshold: 500 Hz

- Expected fault: Abnormal CAN frequency

- Observed fault: `ABNORMAL_CAN_FREQUENCY`

- Status: PASS



## 4. Overall RCA Conclusion



All five controlled fault scenarios were successfully injected and diagnosed.



The Week 7 implementation demonstrates that the simulated AEGISCAN system can:



- Inject controlled BMS faults.

- Detect abnormal operating conditions.

- Detect invalid CAN-related conditions.

- Identify missing CAN messages.

- Detect abnormal CAN message frequency.

- Report diagnostic information.

- Identify the root cause of each injected condition.



**Final Result: 5/5 fault scenarios passed.**


These results are from a simulated BMS/CAN environment and do not constitute physical vehicle validation.
