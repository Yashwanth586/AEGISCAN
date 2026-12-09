
"""
AEGISCAN - Week 10
Isolation Forest CAN Anomaly Detection

Trains on normal CAN traffic and evaluates
normal and anomalous CAN messages.
"""

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "week10_engineered_features.csv"

SOURCE_FILE = BASE_DIR / "data" / "security_dataset.csv"

RESULT_FILE = BASE_DIR / "data" / "week10_ml_results.csv"

CONFUSION_GRAPH = BASE_DIR / "data" / "week10_ml_confusion_matrix.png"


# --------------------------------------------------
# FEATURES USED BY THE ML MODEL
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
# MAIN ML EXPERIMENT
# --------------------------------------------------

def run_ml_experiment():

    print("\nAEGISCAN WEEK 10")
    print("==============================")
    print("Isolation Forest ML Experiment")
    print("==============================")

    # Load datasets
    df = pd.read_csv(INPUT_FILE)
    source_df = pd.read_csv(SOURCE_FILE)

    # Validate dataset alignment
    if len(df) != len(source_df):
        raise ValueError(
            "Engineered and original datasets have different lengths."
        )

    if not df.index.equals(source_df.index):
        raise ValueError("Dataset indices do not match.")

    # Validate required features
    missing = set(FEATURES + ["target", "label"]) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    # Separate normal and anomalous records
    normal = df[df["target"] == 0].copy()

    anomalous = df[df["target"] == 1].copy()

    print("\nDATASET INFORMATION")
    print("------------------------------")

    print("Total records:", len(df))
    print("Normal records:", len(normal))
    print("Anomalous records:", len(anomalous))

    # Split normal traffic
    X_train, X_normal_test = train_test_split(
        normal[FEATURES],
        test_size=0.25,
        random_state=42
    )

    # Combine held-out normal records and anomalies
    test_data = pd.concat(
        [
            normal.loc[X_normal_test.index],
            anomalous
        ]
    ).sort_index()

    X_test = test_data[FEATURES]

    y_test = test_data["target"]

    print("\nTRAINING INFORMATION")
    print("------------------------------")

    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))

    # Create Isolation Forest model
    model = IsolationForest(
        n_estimators=200,
        contamination="auto",
        random_state=42
    )

    print("\nTraining Isolation Forest...")

    model.fit(X_train)

    # Predict test traffic
    predictions = model.predict(X_test)

    # Convert:
    # 1  = NORMAL
    # -1 = ANOMALOUS

    predicted_labels = [
        0 if value == 1 else 1
        for value in predictions
    ]

    # --------------------------------------------------
    # MODEL EVALUATION
    # --------------------------------------------------

    accuracy = accuracy_score(
        y_test,
        predicted_labels
    )

    precision = precision_score(
        y_test,
        predicted_labels,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predicted_labels,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predicted_labels,
        zero_division=0
    )

    print("\nMODEL PERFORMANCE")
    print("==============================")

    print(f"Accuracy  : {accuracy:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print(f"F1 Score  : {f1:.4f}")

    print("\nCLASSIFICATION REPORT")
    print("------------------------------")

    print(
        classification_report(
            y_test,
            predicted_labels,
            labels=[0, 1],
            target_names=["NORMAL", "ANOMALOUS"],
            zero_division=0
        )
    )

    # --------------------------------------------------
    # CONFUSION MATRIX
    # --------------------------------------------------

    cm = confusion_matrix(
        y_test,
        predicted_labels,
        labels=[0, 1]
    )

    print("\nCONFUSION MATRIX")
    print("------------------------------")

    print(cm)

    # --------------------------------------------------
    # SAVE PREDICTION RESULTS
    # --------------------------------------------------

    results = test_data[
        ["label", "target"]
    ].copy()

    # Retrieve original CAN metadata
    results.insert(
        0,
        "timestamp",
        source_df.loc[test_data.index, "timestamp"].values
    )

    results.insert(
        1,
        "can_id",
        source_df.loc[test_data.index, "can_id"].values
    )

    results["ml_prediction"] = predicted_labels

    results["predicted_status"] = results[
        "ml_prediction"
    ].map({
        0: "NORMAL",
        1: "ANOMALOUS"
    })

    results["correct_prediction"] = (
        results["target"] == results["ml_prediction"]
    )

    results.to_csv(
        RESULT_FILE,
        index=False
    )

    # --------------------------------------------------
    # GENERATE CONFUSION MATRIX GRAPH
    # --------------------------------------------------

    plt.figure(figsize=(7, 5))

    plt.imshow(
        cm,
        interpolation="nearest",
        cmap="Blues"
    )

    plt.title("AEGISCAN - ML Confusion Matrix")

    plt.xlabel("Predicted Label")

    plt.ylabel("Actual Label")

    plt.xticks(
        [0, 1],
        ["NORMAL", "ANOMALOUS"]
    )

    plt.yticks(
        [0, 1],
        ["NORMAL", "ANOMALOUS"]
    )

    for i in range(2):

        for j in range(2):

            plt.text(
                j,
                i,
                str(cm[i, j]),
                ha="center",
                va="center",
                fontsize=14
            )

    plt.colorbar()

    plt.tight_layout()

    plt.savefig(
        CONFUSION_GRAPH,
        dpi=300
    )

    plt.close()

    # --------------------------------------------------
    # FINAL OUTPUT
    # --------------------------------------------------

    print("\nOUTPUT FILES GENERATED")
    print("------------------------------")

    print("ML Results:", RESULT_FILE)

    print("Confusion Matrix:", CONFUSION_GRAPH)

    print("\nML predictions saved successfully!")

    print("\nIsolation Forest experiment completed!")


# --------------------------------------------------
# EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    run_ml_experiment()
