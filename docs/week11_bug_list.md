# AEGISCAN Week 11 - Bug List

## 1. Testing Summary

- Total regression tests: 61
- Tests passed: 61
- Tests failed: 0
- Confirmed open defects: 0

## 2. Confirmed Defects

No confirmed defects were identified during the latest verified regression test run.

## 3. Issues Corrected During Week 11

| Issue | Correction | Status |
|---|---|---|
| Duplicate Decoded CAN Data table in dashboard | Removed the duplicate table section | Fixed |
| Dashboard chart presentation | Separated individual measurement charts | Improved |
| Dashboard title character rendering | Replaced unsupported decorative characters with plain text | Fixed |

## 4. Known Limitations

1. The current prototype uses simulated battery and CAN data, not live vehicle CAN traffic.
2. The integrated demonstration uses five battery samples and generates 105 CAN frames.
3. The dashboard displays generated CSV outputs rather than a live vehicle data stream.
4. Detection performance is limited to the implemented detection rules and test scenarios.

## 5. Conclusion

The Week 11 integration and dashboard passed the latest regression test run. No confirmed open defects were observed during this verification.
