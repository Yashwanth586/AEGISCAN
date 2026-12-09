
"""
AEGISCAN - Week 10
CAN Traffic Feature Engineering

Converts raw CAN messages into numerical
features suitable for statistical and ML analysis.
"""

import pandas as pd
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "security_dataset.csv"
OUTPUT_FILE = BASE_DIR / "data" / "week10_engineered_features.csv"


def extract_payload_features(payload):

    try:
        values = [
            int(byte, 16)
            for byte in str(payload).split()
        ]
    except ValueError:
        values = []

    if not values:
        return {
            "payload_length": 0,
            "byte_mean": 0,
            "byte_std": 0,
            "byte_min": 0,
            "byte_max": 0,
            "zero_bytes": 0,
            "nonzero_bytes": 0
        }

    return {
        "payload_length": len(values),
        "byte_mean": np.mean(values),
        "byte_std": np.std(values),
        "byte_min": min(values),
        "byte_max": max(values),
        "zero_bytes": values.count(0),
        "nonzero_bytes": sum(v != 0 for v in values)
    }


def engineer_features():

    print("\nAEGISCAN WEEK 10")
    print("============================")
    print("CAN Feature Engineering")
    print("============================")

    df = pd.read_csv(INPUT_FILE)

    required = {
        "timestamp", "can_id", "data",
        "frequency_hz", "label"
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    df["timestamp"] = pd.to_numeric(
        df["timestamp"], errors="raise"
    )

    df["frequency_hz"] = pd.to_numeric(
        df["frequency_hz"], errors="raise"
    )

    df = df.sort_values(
        "timestamp", kind="stable"
    ).reset_index(drop=True)

    # CAN identifier conversion
    df["can_id_numeric"] = df["can_id"].apply(
        lambda x: int(str(x), 16)
    )

    # Payload feature extraction
    payload_features = pd.DataFrame(
        df["data"].apply(
            extract_payload_features
        ).tolist()
    )

    df = pd.concat(
        [df, payload_features], axis=1
    )

    # Message arrival interval per CAN ID
    df["inter_arrival_s"] = (
        df.groupby("can_id")["timestamp"]
        .diff()
        .fillna(0)
    )

    # Preserve original labels for evaluation
    df["target"] = (
        df["label"]
        .map({
            "NORMAL": 0,
            "ANOMALOUS": 1
        })
    )

    if df["target"].isna().any():
        raise ValueError("Unknown target labels found.")

    # Select only numerical model features
    feature_columns = [
        "can_id_numeric",
        "frequency_hz",
        "payload_length",
        "byte_mean",
        "byte_std",
        "byte_min",
        "byte_max",
        "zero_bytes",
        "nonzero_bytes",
        "inter_arrival_s"
    ]

    output_columns = (
        feature_columns
        + ["target", "label", "attack_type"]
    )

    result = df[output_columns].copy()

    # Save engineered dataset
    result.to_csv(OUTPUT_FILE, index=False)

    print("\nFEATURES GENERATED:")
    for column in feature_columns:
        print("-", column)

    print("\nDATASET SUMMARY")
    print("----------------------------")
    print("Total records:", len(result))
    print("Total features:", len(feature_columns))

    print("\nTARGET DISTRIBUTION:")
    print(result["label"].value_counts())

    print("\nFIRST FIVE ENGINEERED RECORDS:")
    print(result.head().to_string(index=False))

    print("\nOUTPUT SAVED:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    engineer_features()
