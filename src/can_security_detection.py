
# AEGISCAN Week 8 - CAN Security Detection
#
# Detects:
# 1. Spoofing
# 2. Replay
# 3. Flooding
# 4. Unauthorized CAN messages
#
# Replay detection uses the rolling counter in byte index 4
# of CAN ID 0x180.

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "security_dataset.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "security_detection_results.csv"

AUTHORIZED_CAN_IDS = {
    "0x180": "battery_measurements",
    "0x200": "battery_status",
    "0x300": "thermal_status",
    "0x400": "bms_health",
}

FREQUENCY_THRESHOLDS = {
    "0x180": 500.0,
    "0x200": 250.0,
    "0x300": 250.0,
    "0x400": 100.0,
}

REPLAY_COUNTER_TIMEOUT = 1.0


class CANSecurityDetector:
    """Detect simulated CAN cybersecurity anomalies."""

    def __init__(self):
        self.results = []

    def detect_unauthorized(self, row):
        return str(row["can_id"]).lower() not in AUTHORIZED_CAN_IDS

    def detect_flooding(self, row):
        can_id = str(row["can_id"]).lower()
        threshold = FREQUENCY_THRESHOLDS.get(can_id, 100.0)
        return float(row["frequency_hz"]) > threshold

    def detect_spoofing(self, row):
        return (
            str(row["can_id"]).lower() == "0x180"
            and str(row["data"]).strip().upper()
            == "FF FF FF FF FF FF FF FF"
        )

    def find_replay_indices(self, dataframe):
        """
        Detect repeated rolling-counter values in authorized 0x180 frames.

        A counter value repeated within the timeout is treated as a
        possible replay. Invalid payloads, spoofed payloads, and
        excessive-rate frames are excluded from this check.
        """

        replay_indices = set()
        seen_counters = {}

        for index, row in dataframe.iterrows():

            can_id = str(row["can_id"]).lower()

            if can_id != "0x180":
                continue

            if self.detect_flooding(row) or self.detect_spoofing(row):
                continue

            try:
                payload = bytes.fromhex(
                    str(row["data"]).replace(" ", "")
                )
                timestamp = float(row["timestamp"])
            except (ValueError, TypeError):
                continue

            if len(payload) != 8:
                continue

            # Byte index 4 contains the rolling counter.
            counter = payload[4]

            if counter in seen_counters:
                previous_timestamp = seen_counters[counter]

                time_difference = timestamp - previous_timestamp

                if 0 <= time_difference <= REPLAY_COUNTER_TIMEOUT:
                    replay_indices.add(index)

            # Update the latest observation of this counter.
            seen_counters[counter] = timestamp

        return replay_indices

    def analyze(self):
        """Analyze the complete CAN security dataset."""

        if not DATA_FILE.exists():
            raise FileNotFoundError(
                f"Security dataset not found: {DATA_FILE}"
            )

        dataframe = pd.read_csv(DATA_FILE)

        required_columns = {
            "timestamp",
            "can_id",
            "data",
            "frequency_hz",
            "label",
        }

        missing_columns = required_columns - set(dataframe.columns)

        if missing_columns:
            raise ValueError(
                f"Dataset is missing required columns: {missing_columns}"
            )

        replay_indices = self.find_replay_indices(dataframe)
        self.results = []

        for index, row in dataframe.iterrows():

            status = "NORMAL"
            attack = "NONE"
            reason = "Normal authorized CAN traffic"

            if self.detect_unauthorized(row):

                status = "ANOMALOUS"
                attack = "UNAUTHORIZED"
                reason = (
                    "CAN ID is not present in the authorized CAN ID list"
                )

            elif self.detect_flooding(row):

                status = "ANOMALOUS"
                attack = "FLOODING"
                reason = (
                    "CAN message frequency exceeds the configured threshold"
                )

            elif self.detect_spoofing(row):

                status = "ANOMALOUS"
                attack = "SPOOFING"
                reason = (
                    "Authorized CAN ID contains the simulated spoofed payload"
                )

            elif index in replay_indices:

                status = "ANOMALOUS"
                attack = "REPLAY"
                reason = (
                    "Previously observed rolling-counter value repeated "
                    "within the replay detection time window"
                )

            self.results.append({
                "timestamp": row["timestamp"],
                "can_id": row["can_id"],
                "original_label": row["label"],
                "detected_status": status,
                "detected_attack": attack,
                "detection_reason": reason,
            })

        results = pd.DataFrame(self.results)
        results.to_csv(OUTPUT_FILE, index=False)

        return results

    def print_summary(self, results):
        """Print the security detection summary."""

        print("\nAEGISCAN Week 8")
        print("==============================")
        print("CAN Security Detection")
        print("==============================")

        print("\nInput dataset:")
        print(DATA_FILE)

        print("\nDetection results saved to:")
        print(OUTPUT_FILE)

        print("\nDetected status:")
        print(results["detected_status"].value_counts())

        print("\nDetected attack types:")
        print(results["detected_attack"].value_counts())

        print("\nDetection summary:")
        print("------------------")

        for attack in [
            "SPOOFING",
            "REPLAY",
            "FLOODING",
            "UNAUTHORIZED",
        ]:
            count = (
                results["detected_attack"] == attack
            ).sum()

            print(f"{attack:15} : {count} detected")


def main():
    detector = CANSecurityDetector()
    results = detector.analyze()
    detector.print_summary(results)

    print("\nFirst 15 detection results:")
    print("----------------------------")
    print(results.head(15).to_string(index=False))

    print("\nWeek 8 CAN security detection completed successfully.")


if __name__ == "__main__":
    main()
