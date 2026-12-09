
# AegisCAN Week 8 - CAN Cybersecurity Simulation
# Simulation-only CAN traffic generation.

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_FILE = DATA_DIR / "security_dataset.csv"


AUTHORIZED_CAN_IDS = {
    "0x180": "battery_measurements",
    "0x200": "battery_status",
    "0x300": "thermal_status",
    "0x400": "bms_health",
}


class CANSecuritySimulation:

    def __init__(self):
        self.rows = []

    def add_message(
        self, timestamp, can_id, data, frequency_hz,
        label, attack_type, description
    ):
        self.rows.append({
            "timestamp": round(timestamp, 3),
            "can_id": can_id,
            "data": data,
            "frequency_hz": frequency_hz,
            "message_type": AUTHORIZED_CAN_IDS.get(can_id, "unknown"),
            "label": label,
            "attack_type": attack_type,
            "description": description,
        })

    def generate_normal_traffic(self):
        """Generate authorized traffic with realistic timing."""

        normal_messages = [
            ("0x200", "EE 02 D4 03 00 00 00 00", 50.0, 0.02),
            ("0x300", "40 01 00 00 00 00 00 00", 50.0, 0.02),
            ("0x400", "01 00 00 00 00 00 00 00", 10.0, 0.10),
        ]

        # Generate 0x180 separately to include a rolling counter.
        timestamp = 0.01

        while timestamp <= 1.20 + 1e-9:
            counter = int(round(timestamp * 100)) % 256

            payload = (
                f"A0 0F F4 01 {counter:02X} 00 00 00"
            )

            self.add_message(
                timestamp, "0x180", payload, 100.0,
                "NORMAL", "NONE",
                "Normal battery measurement with rolling counter"
            )

            timestamp += 0.01

        for can_id, data, frequency, period in normal_messages:
            timestamp = period

            while timestamp <= 1.20 + 1e-9:
                self.add_message(
                    timestamp, can_id, data, frequency,
                    "NORMAL", "NONE",
                    "Expected authorized CAN message"
                )

                timestamp += period

    def simulate_spoofing(self):
        """Simulate abnormal battery payloads."""

        for i in range(5):
            self.add_message(
                1.01 + i * 0.01,
                "0x180",
                "FF FF FF FF FF FF FF FF",
                100.0,
                "ANOMALOUS",
                "SPOOFING",
                "Authorized CAN ID with abnormal battery payload"
            )

    def simulate_replay(self):
        """Replay an older, previously valid battery message."""

        # At timestamp 1.00, the normal rolling counter is 100 (0x64).
        replayed_data = "A0 0F F4 01 64 00 00 00"

        for i in range(5):
            self.add_message(
                1.06 + i * 0.01,
                "0x180",
                replayed_data,
                100.0,
                "ANOMALOUS",
                "REPLAY",
                "Previously observed counter value transmitted again"
            )

    def simulate_flooding(self):
        """Simulate excessive CAN message transmission."""

        for i in range(5):
            self.add_message(
                1.111 + i * 0.001,
                "0x180",
                "A0 0F F4 01 70 00 00 00",
                1000.0,
                "ANOMALOUS",
                "FLOODING",
                "CAN message transmission exceeds normal rate"
            )

    def simulate_unauthorized_message(self):
        """Simulate an unauthorized CAN identifier."""

        for i in range(5):
            self.add_message(
                1.12 + i * 0.01,
                "0x555",
                "AA BB CC DD EE FF 11 22",
                20.0,
                "ANOMALOUS",
                "UNAUTHORIZED",
                "CAN ID is not authorized for the BMS network"
            )

    def generate_dataset(self):
        self.rows = []

        self.generate_normal_traffic()
        self.simulate_spoofing()
        self.simulate_replay()
        self.simulate_flooding()
        self.simulate_unauthorized_message()

        dataframe = pd.DataFrame(self.rows)
        dataframe = dataframe.sort_values(
            "timestamp", kind="stable"
        ).reset_index(drop=True)

        DATA_DIR.mkdir(parents=True, exist_ok=True)
        dataframe.to_csv(OUTPUT_FILE, index=False)

        return dataframe

    def print_summary(self, dataframe):
        print("\nAegisCAN Week 8")
        print("==============================")
        print("CAN Cybersecurity Simulation")
        print("==============================")
        print("\nDataset saved to:")
        print(OUTPUT_FILE)
        print("\nTotal messages:", len(dataframe))

        print("\nTraffic classification:")
        print(dataframe["label"].value_counts())

        print("\nAttack type distribution:")
        print(dataframe["attack_type"].value_counts())

        print("\nCAN ID distribution:")
        print(dataframe["can_id"].value_counts())

        print("\nSecurity scenario summary:")
        for attack_type in [
            "SPOOFING", "REPLAY", "FLOODING", "UNAUTHORIZED"
        ]:
            count = len(
                dataframe[dataframe["attack_type"] == attack_type]
            )
            print(f"{attack_type:15} : {count} messages")


def main():
    simulation = CANSecuritySimulation()
    dataframe = simulation.generate_dataset()
    simulation.print_summary(dataframe)

    print("\nFirst 10 dataset records:")
    print(dataframe.head(10).to_string(index=False))

    print("\nWeek 8 security dataset generation completed successfully.")


if __name__ == "__main__":
    main()
