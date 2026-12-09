
"""
AEGISCAN Week 9 - Detection Engine

Rule-based CAN cybersecurity and BMS anomaly detection.
Includes rolling-counter freshness validation for replay detection.
"""

import pandas as pd

from detection_rules import (
    AUTHORIZED_CAN_IDS,
    EXPECTED_FREQUENCY_HZ,
    MAX_FREQUENCY_HZ,
    EXPECTED_PAYLOAD_LENGTH,
    TIMING_TOLERANCE,
    MISSING_MESSAGE_TIMEOUT_MULTIPLIER,
    SENSOR_LIMITS,
    SUDDEN_CHANGE_LIMITS,
    SEVERITY_LEVELS,
)

from can_decoder import decode_frame


class AegisCANDetectionEngine:
    """Detect CAN traffic and BMS anomalies."""

    def __init__(self):
        self.previous_values = {}
        self.last_seen = {}
        self.seen_counters = {}

    @staticmethod
    def normalize_can_id(can_id):
        if isinstance(can_id, int):
            return f"0x{can_id:X}"

        value = str(can_id).strip().upper()

        if value.startswith("0X"):
            return "0x" + value[2:]

        return "0x" + value

    def create_alert(self, timestamp, can_id, anomaly, details):
        return {
            "timestamp": timestamp,
            "can_id": can_id,
            "anomaly": anomaly,
            "severity": SEVERITY_LEVELS.get(anomaly, "MEDIUM"),
            "details": details,
        }

    def check_frame(self, row):
        alerts = []

        timestamp = float(row["timestamp"])
        can_id = self.normalize_can_id(row["can_id"])
        payload = str(row["data"]).strip()
        frequency = float(row["frequency_hz"])

        # 1. Unknown CAN ID detection
        if can_id not in AUTHORIZED_CAN_IDS:
            alerts.append(self.create_alert(
                timestamp, can_id, "UNKNOWN_ID",
                "CAN ID is not authorized."
            ))
            return alerts

        # 2. Payload validation
        try:
            payload_bytes = bytes.fromhex(payload)
        except ValueError:
            payload_bytes = b""

        if len(payload_bytes) != EXPECTED_PAYLOAD_LENGTH:
            alerts.append(self.create_alert(
                timestamp, can_id, "PAYLOAD_ANOMALY",
                f"Expected {EXPECTED_PAYLOAD_LENGTH} bytes; "
                f"received {len(payload_bytes)}."
            ))
            return alerts

        # 3. Rate anomaly detection
        max_rate = MAX_FREQUENCY_HZ[can_id]

        if frequency > max_rate:
            alerts.append(self.create_alert(
                timestamp, can_id, "RATE_ANOMALY",
                f"Observed {frequency} Hz; "
                f"maximum allowed is {max_rate} Hz."
            ))

        # 4. Timing and missing-message detection
        expected_period = 1.0 / EXPECTED_FREQUENCY_HZ[can_id]

        if can_id in self.last_seen:
            interval = timestamp - self.last_seen[can_id]

            if interval > 0:
                deviation = abs(
                    interval - expected_period
                ) / expected_period

                if deviation > TIMING_TOLERANCE:
                    alerts.append(self.create_alert(
                        timestamp, can_id, "TIMING_ANOMALY",
                        f"Observed interval {interval:.4f}s; "
                        f"expected {expected_period:.4f}s."
                    ))

                timeout = (
                    expected_period *
                    MISSING_MESSAGE_TIMEOUT_MULTIPLIER
                )

                if interval > timeout:
                    alerts.append(self.create_alert(
                        timestamp, can_id, "MISSING_MESSAGE",
                        f"Message gap {interval:.4f}s exceeds "
                        f"timeout {timeout:.4f}s."
                    ))

        self.last_seen[can_id] = timestamp

        # 5. Decode BMS signals
        try:
            decoded = decode_frame(can_id, payload)
        except (ValueError, KeyError, TypeError):
            decoded = None

        if not isinstance(decoded, dict):
            return alerts

        # 6. Replay detection using the rolling counter.
        #
        # Byte index 4 is reserved for the 0x180 freshness counter.
        # Only check it when the decoded battery readings are valid.
        #
        # The one-second window avoids treating ordinary counter
        # wraparound as replay in this simulation.

        if can_id == "0x180" and len(payload_bytes) == 8:
            voltage = decoded.get("Voltage_V")
            current = decoded.get("Current_A")

            valid_measurements = True

            try:
                voltage = float(voltage)
                current = float(current)
            except (TypeError, ValueError):
                valid_measurements = False

            if valid_measurements:
                voltage_limits = SENSOR_LIMITS["Voltage_V"]
                current_limits = SENSOR_LIMITS["Current_A"]

                valid_measurements = (
                    voltage_limits[0] <= voltage <= voltage_limits[1]
                    and current_limits[0] <= current <= current_limits[1]
                )

            # Do not classify flooding frames as replay.
            if valid_measurements and frequency <= max_rate:
                counter = payload_bytes[4]
                previous_timestamp = self.seen_counters.get(counter)

                if (
                    previous_timestamp is not None
                    and 0 <= timestamp - previous_timestamp <= 1.0
                ):
                    alerts.append(self.create_alert(
                        timestamp, can_id, "REPLAY",
                        f"Rolling counter {counter} was already "
                        f"observed at {previous_timestamp:.3f}s."
                    ))

                self.seen_counters[counter] = timestamp

        # 7. Sensor range and sudden-change detection
        for signal, value in decoded.items():

            if signal not in SENSOR_LIMITS:
                continue

            try:
                value = float(value)
            except (TypeError, ValueError):
                continue

            lower, upper = SENSOR_LIMITS[signal]

            if not lower <= value <= upper:
                alerts.append(self.create_alert(
                    timestamp, can_id, "SENSOR_RANGE",
                    f"{signal}={value} is outside "
                    f"the configured range {lower} to {upper}."
                ))

            previous = self.previous_values.get(signal)

            if previous is not None:
                change = abs(value - previous)
                limit = SUDDEN_CHANGE_LIMITS[signal]

                if change > limit:
                    alerts.append(self.create_alert(
                        timestamp, can_id, "SUDDEN_CHANGE",
                        f"{signal} changed by {change:.2f}; "
                        f"configured limit is {limit}."
                    ))

            self.previous_values[signal] = value

        return alerts

    def detect(self, dataframe, observation_end=None):
        """Analyse CAN records and return detected alerts."""

        alerts = []

        self.previous_values.clear()
        self.last_seen.clear()
        self.seen_counters.clear()

        dataframe = dataframe.sort_values(
            "timestamp", kind="stable"
        )

        for _, row in dataframe.iterrows():
            alerts.extend(self.check_frame(row))

        # 8. Missing and stale message detection
        if observation_end is not None:
            end_time = float(observation_end)

            for can_id, expected_frequency in EXPECTED_FREQUENCY_HZ.items():
                expected_period = 1.0 / expected_frequency

                timeout = (
                    expected_period *
                    MISSING_MESSAGE_TIMEOUT_MULTIPLIER
                )

                last_time = self.last_seen.get(can_id)

                if last_time is None:
                    alerts.append(self.create_alert(
                        end_time, can_id, "MISSING_MESSAGE",
                        "No message received for this authorized CAN ID."
                    ))

                elif end_time - last_time > timeout:
                    alerts.append(self.create_alert(
                        end_time, can_id, "STALE_MESSAGE",
                        f"No recent message. "
                        f"Last received at {last_time:.4f}s."
                    ))

        return pd.DataFrame(
            alerts,
            columns=[
                "timestamp",
                "can_id",
                "anomaly",
                "severity",
                "details",
            ],
        )


if __name__ == "__main__":

    input_file = "data/security_dataset.csv"
    output_file = "data/week9_detection_alerts.csv"

    dataset = pd.read_csv(input_file)

    engine = AegisCANDetectionEngine()

    end_time = (
        float(dataset["timestamp"].max())
        if not dataset.empty
        else None
    )

    results = engine.detect(
        dataset,
        observation_end=end_time
    )

    results.to_csv(output_file, index=False)

    print("AEGISCAN Week 9 Detection Engine")
    print("=" * 40)
    print(f"Records analysed : {len(dataset)}")
    print(f"Alerts generated : {len(results)}")
    print(f"Results saved to : {output_file}")

    if not results.empty:
        print("\nDetected anomalies:")
        print(results["anomaly"].value_counts().to_string())

        print("\nAlert details:")
        print(results.to_string(index=False))
    else:
        print("\nNo anomalies detected.")
