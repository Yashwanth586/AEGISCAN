\# AEGISCAN – Week 9 Security Test Results



\## 1. Introduction



Week 9 of the AEGISCAN project focuses on developing and validating an intelligent CAN (Controller Area Network) cybersecurity detection engine for Electric Vehicles (EVs).



The objective is to monitor CAN communication, identify abnormal message behaviour, detect potential cyberattacks, and generate security alerts.



The detection engine uses predefined security rules, CAN message timing, payload validation, sensor limits, and rolling-counter analysis to identify suspicious activity.



\## 2. Objectives



\- Identify unauthorized CAN IDs.

\- Detect abnormal CAN message transmission rates.

\- Identify timing anomalies.

\- Validate CAN payload length and format.

\- Detect abnormal battery sensor values.

\- Identify sudden changes in battery measurements.

\- Detect replay attacks using rolling counters.

\- Identify missing and stale CAN messages.

\- Generate alerts with appropriate severity levels.



\## 3. Detection Engine Architecture



The Week 9 detection process follows these stages:



1\. \*\*CAN Data Input:\*\* Receives simulated CAN messages.

2\. \*\*Message Validation:\*\* Checks CAN IDs and payload length.

3\. \*\*Frequency Monitoring:\*\* Checks whether message transmission rates exceed permitted limits.

4\. \*\*Timing Analysis:\*\* Evaluates message intervals and identifies timing deviations.

5\. \*\*Payload Analysis:\*\* Decodes battery measurements and checks sensor limits.

6\. \*\*Replay Detection:\*\* Checks the rolling counter in the battery measurement message.

7\. \*\*Alert Generation:\*\* Generates alerts containing anomaly type, severity, timestamp, and details.



\## 4. Authorized CAN IDs and Expected Frequencies



| CAN ID | Message type | Expected frequency |

|---|---|---:|

| 0x180 | Battery measurements | 100 Hz |

| 0x200 | Battery status | 50 Hz |

| 0x300 | Thermal status | 50 Hz |

| 0x400 | BMS health | 10 Hz |



The detection engine uses these authorized CAN IDs and their expected frequencies as its communication baseline.



\## 5. Detection Rules



The following security checks were implemented:



| Detection rule | Purpose |

|---|---|

| UNKNOWN\_ID | Identifies unauthorized CAN identifiers. |

| RATE\_ANOMALY | Detects excessive message transmission rates. |

| TIMING\_ANOMALY | Identifies unexpected message intervals. |

| PAYLOAD\_ANOMALY | Detects invalid CAN payload formats or lengths. |

| SENSOR\_RANGE | Identifies battery measurements outside configured limits. |

| SUDDEN\_CHANGE | Detects unexpected changes in sensor measurements. |

| REPLAY | Identifies repeated rolling-counter values

