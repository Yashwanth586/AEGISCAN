
"""
AEGISCAN - WEEK 10
Rule-Based vs Machine Learning Detection Comparison

Compares:
1. Week 9 Rule-Based Detection
2. Week 10 Isolation Forest ML Detection

Both detectors are evaluated on the same test records.
"""

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

FEATURE_FILE = DATA_DIR / "week10_engineered_features.csv"

SOURCE_FILE = DATA_DIR / "security_dataset.csv"

RULE_FILE = DATA_DIR / "security_detection_results.csv"

ML_FILE = DATA_DIR / "week10_ml_results.csv"

COMPARISON_FILE = DATA_DIR / "week10_detection_comparison.csv"

GRAPH_FILE = DATA_DIR / "week10_detection_comparison.png"

CONFUSION_FILE = DATA_DIR / "week10_comparison_confusion_matrix.png"


# --------------------------------------------------
# FEATURE CONFIGURATION
# --------------------------------------------------

FEATURES = [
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


# --------------------------------------------------
# EVALUATION FUNCTION
# --------------------------------------------------

def evaluate_detector(actual, predicted, name):

    return {
        "Detector": name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision": precision_score(
            actual, predicted, zero_division=0
        ),
        "Recall": recall_score(
            actual, predicted, zero_division=0
        ),
        "F1 Score": f1_score(
            actual, predicted, zero_division=0
        )
    }


# --------------------------------------------------
# MAIN COMPARISON
# --------------------------------------------------

def run_comparison():

    print("\nAEGISCAN WEEK 10")
    print("================================")
    print("RULE-BASED vs ML DETECTION")
    print("================================")

    # Load datasets
    features_df = pd.read_csv(FEATURE_FILE)

    source_df = pd.read_csv(SOURCE_FILE)

    rule_df = pd.read_csv(RULE_FILE)

    ml_results = pd.read_csv(ML_FILE)

    # --------------------------------------------------
    # VALIDATE DATASETS
    # --------------------------------------------------

    if not (
        len(features_df)
        == len(source_df)
        == len(rule_df)
    ):
        raise ValueError(
            "Dataset lengths do not match. "
            "Cannot safely align detection results."
        )

    if not (
        source_df["label"].values
        == rule_df["original_label"].values
    ).all():

        raise ValueError(
            "Original labels do not match between datasets."
        )

    if not set(FEATURES + ["target", "label"]).issubset(
        features_df.columns
    ):

        raise ValueError(
            "Required engineered features are missing."
        )

    print("\nDATASET VALIDATION")
    print("--------------------------------")

    print("Total records:", len(features_df))

    print("Rule-based records:", len(rule_df))

    print("ML prediction records:", len(ml_results))

    # --------------------------------------------------
    # RECREATE THE SAME ML TEST SPLIT
    # --------------------------------------------------

    normal = features_df[
        features_df["target"] == 0
    ]

    anomalous = features_df[
        features_df["target"] == 1
    ]

    X_train, X_normal_test = train_test_split(
        normal[FEATURES],
        test_size=0.25,
        random_state=42
    )

    test_data = pd.concat(
        [
            normal.loc[X_normal_test.index],
            anomalous
        ]
    ).sort_index()

    # --------------------------------------------------
    # TRAIN ISOLATION FOREST
    # --------------------------------------------------

    print("\nTRAINING ISOLATION FOREST")
    print("--------------------------------")

    model = IsolationForest(
        n_estimators=200,
        contamination="auto",
        random_state=42
    )

    model.fit(X_train)

    raw_predictions = model.predict(
        test_data[FEATURES]
    )

    ml_predictions = [
        0 if value == 1 else 1
        for value in raw_predictions
    ]

    # --------------------------------------------------
    # GET RULE-BASED PREDICTIONS
    # --------------------------------------------------

    rule_predictions = (
        rule_df.loc[test_data.index, "detected_status"]
        .astype(str)
        .str.upper()
        .map({
            "NORMAL": 0,
            "ANOMALOUS": 1
        })
    )

    if rule_predictions.isnull().any():

        raise ValueError(
            "Unexpected detection status in rule-based results."
        )

    # --------------------------------------------------
    # ACTUAL LABELS
    # --------------------------------------------------

    actual = test_data["target"].values

    rule_predictions = rule_predictions.values

    # Verify alignment with previously saved ML results
    if len(ml_results) != len(test_data):

        raise ValueError(
            "Saved ML result count does not match "
            "the reconstructed test set."
        )

    if not (
        ml_results["timestamp"].values
        == source_df.loc[test_data.index, "timestamp"].values
    ).all():

        raise ValueError(
            "Saved ML timestamps do not match the test records."
        )

    if not (
        ml_results["can_id"].values
        == source_df.loc[test_data.index, "can_id"].values
    ).all():

        raise ValueError(
            "Saved ML CAN IDs do not match the test records."
        )

    # --------------------------------------------------
    # EVALUATE BOTH DETECTORS
    # --------------------------------------------------

    rule_metrics = evaluate_detector(
        actual,
        rule_predictions,
        "Week 9 Rule-Based"
    )

    ml_metrics = evaluate_detector(
        actual,
        ml_predictions,
        "Week 10 Isolation Forest"
    )

    comparison = pd.DataFrame([
        rule_metrics,
        ml_metrics
    ])

    print("\nDETECTION PERFORMANCE")
    print("================================")

    print(
        comparison.to_string(
            index=False,
            formatters={
                "Accuracy": "{:.4f}".format,
                "Precision": "{:.4f}".format,
                "Recall": "{:.4f}".format,
                "F1 Score": "{:.4f}".format
            }
        )
    )

    # --------------------------------------------------
    # CLASSIFICATION REPORTS
    # --------------------------------------------------

    print("\nWEEK 9 RULE-BASED REPORT")
    print("--------------------------------")

    print(
        classification_report(
            actual,
            rule_predictions,
            labels=[0, 1],
            target_names=["NORMAL", "ANOMALOUS"],
            zero_division=0
        )
    )

    print("\nWEEK 10 ML REPORT")
    print("--------------------------------")

    print(
        classification_report(
            actual,
            ml_predictions,
            labels=[0, 1],
            target_names=["NORMAL", "ANOMALOUS"],
            zero_division=0
        )
    )

    # --------------------------------------------------
    # SAVE COMPARISON RESULTS
    # --------------------------------------------------

    comparison.to_csv(
        COMPARISON_FILE,
        index=False
    )

    detailed_results = pd.DataFrame({

        "timestamp":
            source_df.loc[test_data.index, "timestamp"].values,

        "can_id":
            source_df.loc[test_data.index, "can_id"].values,

        "actual_label":
            test_data["label"].values,

        "rule_prediction":
            rule_predictions,

        "ml_prediction":
            ml_predictions,

        "rule_correct":
            rule_predictions == actual,

        "ml_correct":
            ml_predictions == actual

    })

    detailed_results.to_csv(
        DATA_DIR / "week10_detection_comparison_details.csv",
        index=False
    )

    # --------------------------------------------------
    # GENERATE PERFORMANCE GRAPH
    # --------------------------------------------------

    metrics = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ]

    x = range(len(metrics))

    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [i - width / 2 for i in x],
        comparison.iloc[0][metrics].values,
        width,
        label="Week 9 Rule-Based"
    )

    plt.bar(
        [i + width / 2 for i in x],
        comparison.iloc[1][metrics].values,
        width,
        label="Week 10 Isolation Forest"
    )

    plt.xticks(
        list(x),
        metrics
    )

    plt.ylim(0, 1.15)

    plt.ylabel("Performance Score")

    plt.xlabel("Evaluation Metrics")

    plt.title(
        "AEGISCAN - Rule-Based vs ML Detection"
    )

    plt.legend()

    plt.grid(
        axis="y",
        linestyle="--",
        alpha=0.4
    )

    plt.tight_layout()

    plt.savefig(
        GRAPH_FILE,
        dpi=300
    )

    plt.close()

    # --------------------------------------------------
    # GENERATE CONFUSION MATRICES
    # --------------------------------------------------

    rule_cm = confusion_matrix(
        actual,
        rule_predictions,
        labels=[0, 1]
    )

    ml_cm = confusion_matrix(
        actual,
        ml_predictions,
        labels=[0, 1]
    )

    fig, axes = plt.subplots(
        1, 2,
        figsize=(11, 5)
    )

    matrices = [
        (rule_cm, "Week 9 Rule-Based"),
        (ml_cm, "Week 10 Isolation Forest")
    ]

    for ax, (matrix, title) in zip(axes, matrices):

        image = ax.imshow(
            matrix,
            cmap="Blues"
        )

        ax.set_title(title)

        ax.set_xlabel("Predicted Label")

        ax.set_ylabel("Actual Label")

        ax.set_xticks(
            [0, 1],
            ["NORMAL", "ANOMALOUS"]
        )

        ax.set_yticks(
            [0, 1],
            ["NORMAL", "ANOMALOUS"]
        )

        for i in range(2):

            for j in range(2):

                ax.text(
                    j,
                    i,
                    str(matrix[i, j]),
                    ha="center",
                    va="center",
                    fontsize=13
                )

    fig.colorbar(
        image,
        ax=axes.ravel().tolist()
    )

    fig.suptitle(
        "AEGISCAN - Detection Confusion Matrix Comparison"
    )

    plt.savefig(
        CONFUSION_FILE,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # --------------------------------------------------
    # FINAL SUMMARY
    # --------------------------------------------------

    print("\nGENERATED OUTPUT FILES")
    print("================================")

    print("1.", COMPARISON_FILE)

    print("2.", DATA_DIR / "week10_detection_comparison_details.csv")

    print("3.", GRAPH_FILE)

    print("4.", CONFUSION_FILE)

    print("\nWEEK 10 DETECTION COMPARISON COMPLETED!")


# --------------------------------------------------
# EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    run_comparison()
