
# AEGISCAN Week 8 - CAN Security Tests
#
# Validates the Week 8 security detector against the
# updated 272-message simulation dataset.

from pathlib import Path

from src.can_security_detection import CANSecurityDetector


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_ROOT / "data" / "security_dataset.csv"
RESULTS_FILE = PROJECT_ROOT / "data" / "security_detection_results.csv"


def get_results():
    detector = CANSecurityDetector()
    return detector.analyze()


def test_security_dataset_exists():
    assert DATA_FILE.exists()


def test_detection_results_exist():
    results = get_results()
    assert RESULTS_FILE.exists()
    assert not results.empty


def test_detection_result_columns():
    results = get_results()

    expected_columns = {
        "timestamp",
        "can_id",
        "original_label",
        "detected_status",
        "detected_attack",
        "detection_reason",
    }

    assert expected_columns.issubset(set(results.columns))


def test_normal_traffic_detection():
    results = get_results()

    normal_count = (
        results["detected_attack"] == "NONE"
    ).sum()

    assert normal_count == 252


def test_spoofing_detection():
    results = get_results()

    spoofing_count = (
        results["detected_attack"] == "SPOOFING"
    ).sum()

    assert spoofing_count == 5


def test_replay_detection():
    results = get_results()

    replay_count = (
        results["detected_attack"] == "REPLAY"
    ).sum()

    assert replay_count == 5


def test_flooding_detection():
    results = get_results()

    flooding_count = (
        results["detected_attack"] == "FLOODING"
    ).sum()

    assert flooding_count == 5


def test_unauthorized_detection():
    results = get_results()

    unauthorized_count = (
        results["detected_attack"] == "UNAUTHORIZED"
    ).sum()

    assert unauthorized_count == 5


def test_total_anomalies_detected():
    results = get_results()

    anomalous_count = (
        results["detected_status"] == "ANOMALOUS"
    ).sum()

    assert anomalous_count == 20


def test_total_message_count():
    results = get_results()

    assert len(results) == 272
