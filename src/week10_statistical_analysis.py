
"""
AEGISCAN - Week 10
CAN Traffic Statistical Analysis

Compares normal and anomalous CAN traffic
and generates statistical reports and graphs.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "week10_engineered_features.csv"
OUTPUT_DIR = BASE_DIR / "data"


def perform_analysis():

    print("\nAEGISCAN WEEK 10")
    print("============================")
    print("CAN Statistical Analysis")
    print("============================")

    df = pd.read_csv(INPUT_FILE)

    features = [
        "frequency_hz",
        "payload_length",
        "byte_mean",
        "byte_std",
        "inter_arrival_s"
    ]

    # Statistical summary
    print("\n1. STATISTICAL SUMMARY")
    print("----------------------------")

    summary = df.groupby("label")[features].agg(
        ["mean", "std", "min", "max"]
    )

    print(summary.to_string())

    summary.to_csv(
        OUTPUT_DIR / "week10_statistical_summary.csv"
    )

    # Label distribution
    print("\n2. TRAFFIC DISTRIBUTION")
    print("----------------------------")

    print(df["label"].value_counts())

    plt.figure(figsize=(8, 5))

    df["label"].value_counts().plot(
        kind="bar",
        title="Normal vs Anomalous CAN Traffic"
    )

    plt.xlabel("Traffic Category")
    plt.ylabel("Number of Messages")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "week10_traffic_distribution.png"
    )
    plt.close()

    # Frequency comparison
    plt.figure(figsize=(8, 5))

    for label, group in df.groupby("label"):
        plt.hist(
            group["frequency_hz"],
            bins=15,
            alpha=0.6,
            label=label
        )

    plt.title("CAN Message Frequency Comparison")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Number of Messages")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "week10_frequency_comparison.png"
    )
    plt.close()

    # Inter-arrival comparison
    plt.figure(figsize=(8, 5))

    normal = df.loc[
        df["label"] == "NORMAL",
        "inter_arrival_s"
    ]

    anomalous = df.loc[
        df["label"] == "ANOMALOUS",
        "inter_arrival_s"
    ]

    plt.boxplot(
        [normal, anomalous],
        tick_labels=["NORMAL", "ANOMALOUS"]
    )

    plt.title("CAN Message Inter-arrival Time")
    plt.ylabel("Time Interval (seconds)")
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "week10_interarrival_comparison.png"
    )
    plt.close()

    # Attack type distribution
    attack_counts = df["attack_type"].value_counts()

    print("\n3. ATTACK TYPE DISTRIBUTION")
    print("----------------------------")
    print(attack_counts.to_string())

    plt.figure(figsize=(8, 5))

    attack_counts.plot(
        kind="bar",
        title="CAN Attack Type Distribution"
    )

    plt.xlabel("Attack Type")
    plt.ylabel("Number of Messages")
    plt.xticks(rotation=25)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "week10_attack_distribution.png"
    )
    plt.close()

    print("\n4. GENERATED REPORTS")
    print("----------------------------")

    print("week10_statistical_summary.csv")
    print("week10_traffic_distribution.png")
    print("week10_frequency_comparison.png")
    print("week10_interarrival_comparison.png")
    print("week10_attack_distribution.png")

    print("\nStatistical Analysis Completed Successfully!")


if __name__ == "__main__":
    perform_analysis()
