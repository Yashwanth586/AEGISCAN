"""AEGISCAN Week 11 - Integration Tests."""

import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from week11_integration import (
    load_battery_data,
    build_integrated_can_stream,
    run_detection,
)


def get_normal_stream():
    battery_data = load_battery_data()
    return build_integrated_can_stream(battery_data)


def test_integrated_stream_generates_expected_frames():
    can_data, _ = get_normal_stream()

    assert len(can_data) == 105
    assert set(can_data["can_id"]) == {
        "0x180", "0x200", "0x300", "0x400"
    }


def test_integrated_frames_have_valid_payload_length():
    can_data, _ = get_normal_stream()

    assert can_data["data"].str.len().eq(16).all()
    assert can_data["dlc"].eq(8).all()


def test_rolling_counter_increments():
    can_data, _ = get_normal_stream()

    frames = can_data[can_data["can_id"] == "0x180"]
    counters = [
        int(payload[8:10], 16)
        for payload in frames["data"]
    ]

    assert counters == list(range(len(counters)))


def test_normal_integrated_stream_has_no_alerts():
    can_data, duration = get_normal_stream()

    alerts = run_detection(can_data, duration)

    assert alerts.empty


def test_overvoltage_is_detected():
    can_data, duration = get_normal_stream()

    index = can_data.index[can_data["can_id"] == "0x180"][0]
    payload = bytearray.fromhex(can_data.at[index, "data"])
    payload[0:2] = (5000).to_bytes(2, "little")
    can_data.at[index, "data"] = payload.hex().upper()

    alerts = run_detection(can_data, duration)

    assert "SENSOR_RANGE" in alerts["anomaly"].values


def test_overtemperature_is_detected():
    can_data, duration = get_normal_stream()

    index = can_data.index[can_data["can_id"] == "0x300"][0]
    payload = bytearray.fromhex(can_data.at[index, "data"])
    payload[0:2] = (750).to_bytes(2, "little")
    can_data.at[index, "data"] = payload.hex().upper()

    alerts = run_detection(can_data, duration)

    assert "SENSOR_RANGE" in alerts["anomaly"].values


def test_missing_can_message_is_detected():
    can_data, duration = get_normal_stream()

    can_data = can_data[can_data["can_id"] != "0x300"].copy()

    alerts = run_detection(can_data, duration)

    assert (
        (alerts["can_id"] == "0x300")
        & (alerts["anomaly"] == "MISSING_MESSAGE")
    ).any()


def test_abnormal_frequency_is_detected():
    can_data, duration = get_normal_stream()

    index = can_data.index[can_data["can_id"] == "0x180"][0]
    can_data.at[index, "frequency_hz"] = 1000.0

    alerts = run_detection(can_data, duration)

    assert "RATE_ANOMALY" in alerts["anomaly"].values


def test_invalid_soc_is_detected():
    can_data, duration = get_normal_stream()

    index = can_data.index[can_data["can_id"] == "0x200"][0]
    payload = bytearray.fromhex(can_data.at[index, "data"])
    payload[0:2] = (1200).to_bytes(2, "little")
    can_data.at[index, "data"] = payload.hex().upper()

    alerts = run_detection(can_data, duration)

    assert "SENSOR_RANGE" in alerts["anomaly"].values
