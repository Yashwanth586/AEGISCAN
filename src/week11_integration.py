"""AEGISCAN Week 11: End-to-end system integration."""

from pathlib import Path

import pandas as pd

from bms_model import BMS
from can_bms_generator import encode_bms_messages
from can_decoder import decode_frame
from aegiscan_detection_engine import AegisCANDetectionEngine
from detection_rules import EXPECTED_FREQUENCY_HZ


PROJECT_ROOT = Path(__file__).resolve().parent.parent

BATTERY_FILE = PROJECT_ROOT / "data" / "battery_data.csv"
CAN_OUTPUT = PROJECT_ROOT / "data" / "week11_integrated_can.csv"
DECODED_OUTPUT = PROJECT_ROOT / "data" / "week11_decoded_data.csv"
ALERT_OUTPUT = PROJECT_ROOT / "data" / "week11_alerts.csv"

SAMPLE_INTERVAL_S = 0.1

REQUIRED_COLUMNS = {
    "Voltage_V",
    "Current_A",
    "Temperature_C",
    "SOC_percent",
    "SOH_percent",
}


def load_battery_data():
    """Load and validate the battery simulation dataset."""

    if not BATTERY_FILE.exists():
        raise FileNotFoundError(
            f"Battery dataset not found: {BATTERY_FILE}"
        )

    dataframe = pd.read_csv(BATTERY_FILE)

    missing = REQUIRED_COLUMNS - set(dataframe.columns)

    if missing:
        raise ValueError(
            f"Battery dataset is missing columns: {sorted(missing)}"
        )

    if dataframe.empty:
        raise ValueError("Battery dataset contains no records.")

    if dataframe[list(REQUIRED_COLUMNS)].isnull().any().any():
        raise ValueError("Battery dataset contains missing measurements.")

    return dataframe


def create_bms_frames(battery_row):
    """Convert one battery sample into the four existing CAN messages."""

    bms = BMS()

    bms.pack_voltage = float(battery_row["Voltage_V"])
    bms.current = float(battery_row["Current_A"])
    bms.temperature = float(battery_row["Temperature_C"])
    bms.soc = float(battery_row["SOC_percent"])
    bms.soh = float(battery_row["SOH_percent"])

    bms.check_cell_balance()

    frames = encode_bms_messages(bms)

    return {
        frame["CAN_ID"]: frame
        for frame in frames
    }


def build_integrated_can_stream(battery_data):
    """Generate a deterministic CAN stream at configured per-ID rates."""

    sample_frames = [
        create_bms_frames(row)
        for _, row in battery_data.iterrows()
    ]

    duration = len(sample_frames) * SAMPLE_INTERVAL_S

    records = []
    rolling_counter = 0

    for can_id, frequency in EXPECTED_FREQUENCY_HZ.items():
        period = 1.0 / frequency
        timestamp = 0.0

        while timestamp < duration - 1e-9:
            sample_index = min(
                int(timestamp / SAMPLE_INTERVAL_S),
                len(sample_frames) - 1,
            )

            frame = sample_frames[sample_index][can_id]
            payload = bytearray.fromhex(frame["Data"])

            # Byte 4 of 0x180 is reserved for the Week 9
            # rolling-counter replay detection.
            if can_id == "0x180":
                payload[4] = rolling_counter % 256
                rolling_counter += 1

            records.append({
                "timestamp": round(timestamp, 6),
                "can_id": can_id,
                "dlc": frame["DLC"],
                "data": payload.hex().upper(),
                "frequency_hz": float(frequency),
            })

            timestamp += period

    can_data = pd.DataFrame(records)

    can_data = can_data.sort_values(
        "timestamp",
        kind="stable",
    ).reset_index(drop=True)

    return can_data, duration


def decode_can_stream(can_data):
    """Decode all integrated CAN frames into engineering values."""

    decoded_records = []

    for _, row in can_data.iterrows():
        decoded = decode_frame(
            row["can_id"],
            row["data"],
        )

        decoded["timestamp"] = row["timestamp"]
        decoded["can_id"] = row["can_id"]

        decoded_records.append(decoded)

    return pd.DataFrame(decoded_records)


def run_detection(can_data, observation_end):
    """Run the existing Week 9 detection engine."""

    engine_input = can_data[
        ["timestamp", "can_id", "data", "frequency_hz"]
    ].copy()

    engine = AegisCANDetectionEngine()

    return engine.detect(
        engine_input,
        observation_end=observation_end,
    )


def main():
    print("\nAEGISCAN WEEK 11 - SYSTEM INTEGRATION")
    print("=" * 48)

    battery_data = load_battery_data()

    print(f"Battery samples loaded : {len(battery_data)}")

    can_data, observation_end = build_integrated_can_stream(
        battery_data
    )

    decoded_data = decode_can_stream(can_data)

    alerts = run_detection(
        can_data,
        observation_end,
    )

    CAN_OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    can_data.to_csv(CAN_OUTPUT, index=False)
    decoded_data.to_csv(DECODED_OUTPUT, index=False)
    alerts.to_csv(ALERT_OUTPUT, index=False)

    print(f"CAN frames generated   : {len(can_data)}")
    print(f"Decoded records        : {len(decoded_data)}")
    print(f"Detection alerts       : {len(alerts)}")
    print(f"Simulation duration    : {observation_end:.2f} seconds")

    print("\nCAN frequency distribution:")
    print(
        can_data.groupby("can_id")["frequency_hz"]
        .first()
        .to_string()
    )

    print("\nOutput files:")
    print(CAN_OUTPUT)
    print(DECODED_OUTPUT)
    print(ALERT_OUTPUT)

    if alerts.empty:
        print("\nIntegration result: No anomalies detected.")
    else:
        print("\nDetected anomalies:")
        print(alerts["anomaly"].value_counts().to_string())
        print("\nAlert details:")
        print(alerts.to_string(index=False))


if __name__ == "__main__":
    main()
