
"""
AEGISCAN Week 9 - Detection Engine Tests

Tests:
1. Normal CAN traffic
2. Unknown CAN ID
3. Invalid payload length
4. CAN rate anomaly
5. CAN timing anomaly
6. Sensor range anomaly
7. Sudden sensor change
8. Replay detection
9. Missing and stale messages
"""

import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from aegiscan_detection_engine import AegisCANDetectionEngine


def make_frame(timestamp, can_id="0x180",
               data="A0 0F F4 01 01 00 00 00",
               frequency=100.0):
    return {
        "timestamp": timestamp,
        "can_id": can_id,
        "data": data,
        "frequency_hz": frequency,
    }


def run_detection(rows, observation_end=None):
    dataframe = pd.DataFrame(rows)
    engine = AegisCANDetectionEngine()
    return engine.detect(dataframe, observation_end=observation_end)


def test_normal_can_traffic():
    """Valid sequential messages should not generate alerts."""

    rows = [
        make_frame(0.01, data="A0 0F F4 01 01 00 00 00"),
        make_frame(0.02, data="A0 0F F4 01 02 00 00 00"),
        make_frame(0.03, data="A0 0F F4 01 03 00 00 00"),
    ]

    # No observation_end: test only the supplied frames,
    # without checking for other CAN IDs at the end.
    results = run_detection(rows)

    assert results.empty


def test_unknown_can_id():
    rows = [
        make_frame(
            0.01,
            can_id="0x555",
            data="AA BB CC DD EE FF 11 22",
            frequency=20.0,
        )
    ]

    results = run_detection(rows)
    assert "UNKNOWN_ID" in results["anomaly"].values


def test_invalid_payload_length():
    rows = [
        make_frame(0.01, data="A0 0F F4 01")
    ]

    results = run_detection(rows)
    assert "PAYLOAD_ANOMALY" in results["anomaly"].values


def test_rate_anomaly():
    rows = [
        make_frame(0.01, frequency=1000.0)
    ]

    results = run_detection(rows)
    assert "RATE_ANOMALY" in results["anomaly"].values


def test_timing_anomaly():
    rows = [
        make_frame(0.01, data="A0 0F F4 01 01 00 00 00"),
        make_frame(0.03, data="A0 0F F4 01 02 00 00 00"),
    ]

    results = run_detection(rows)
    assert "TIMING_ANOMALY" in results["anomaly"].values


def test_sensor_range_anomaly():
    rows = [
        make_frame(0.01, data="FF FF FF FF FF FF FF FF")
    ]

    results = run_detection(rows)
    assert "SENSOR_RANGE" in results["anomaly"].values


def test_sudden_change():
    rows = [
        make_frame(0.01, data="A0 0F F4 01 01 00 00 00"),
        make_frame(0.02, data="CC 10 F4 01 02 00 00 00"),
    ]

    results = run_detection(rows)
    assert "SUDDEN_CHANGE" in results["anomaly"].values


def test_replay_detection():
    replay_payload = "A0 0F F4 01 01 00 00 00"

    rows = [
        make_frame(0.01, data=replay_payload),
        make_frame(0.02, data="A0 0F F4 01 02 00 00 00"),
        make_frame(0.03, data=replay_payload),
    ]

    results = run_detection(rows)
    assert "REPLAY" in results["anomaly"].values


def test_missing_and_stale_messages():
    rows = [
        make_frame(0.01)
    ]

    results = run_detection(rows, observation_end=0.10)

    detected = set(results["anomaly"].values)

    assert "STALE_MESSAGE" in detected
    assert "MISSING_MESSAGE" in detected
