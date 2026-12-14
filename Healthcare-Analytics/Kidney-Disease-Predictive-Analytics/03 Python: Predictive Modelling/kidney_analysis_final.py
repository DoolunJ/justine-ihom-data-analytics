"""
Kidney Disease Predictive Analytics
===================================

Combined CKD classification and dialysis-need classification workflow.

Input:
    kidney_disease_dataset.csv

Outputs (CSV):
    ckd_model_performance.csv
    ckd_all_model_performance.csv
    ckd_test_predictions.csv
    ckd_all_model_predictions.csv
    ckd_feature_importance_comparison.csv
    dialysis_confusion_matrices.csv
    dialysis_model_performance.csv
    dialysis_test_predictions.csv
    dialysis_logistic_regression_feature_importance.csv

The dataset used for this project is synthetic. Model results are an
analytical demonstration and are not clinical diagnoses or evidence of
performance in a live hospital environment.
"""

from pathlib import Path

import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier


# ---------------------------------------------------------------------
# 1. CONFIGURATION AND DATA LOADING
# ---------------------------------------------------------------------

DATA_FILE = Path("../01 Data: Kidney Disease Dataset/kidney_disease_dataset.csv")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TEST_SIZE = 0.20

FEATURES = [
    "Age",
    "Creatinine_Level",
    "BUN",
    "Diabetes",
    "Hypertension",
    "GFR",
    "Urine_Output",
]

REQUIRED_COLUMNS = FEATURES + ["CKD_Status", "Dialysis_Needed"]

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Could not find {DATA_FILE}. Place the dataset in the same "
        "directory as this script, or update DATA_FILE."
    )

kidney_dataset = pd.read_csv(DATA_FILE)

missing_columns = [column for column in REQUIRED_COLUMNS if column not in kidney_dataset.columns]
if missing_columns:
    raise ValueError(f"Dataset is missing required columns: {missing_columns}")

if kidney_dataset[REQUIRED_COLUMNS].isna().any().any():
    raise ValueError(
        "Missing values were found in model features or targets. "
        "Resolve them explicitly before modelling."
    )

# Add a reproducible row identifier for joining exported predictions in Power BI.
# This is an analytical row ID, not a real patient identifier.
if "Record_ID" in kidney_dataset.columns:
    kidney_dataset = kidney_dataset.drop(columns=["Record_ID"])
kidney_dataset.insert(0, "Record_ID", range(1, len(kidney_dataset) + 1))

print("DATASET OVERVIEW")
print(f"Records: {len(kidney_dataset):,}")
print(f"Columns: {len(kidney_dataset.columns):,}")
print("Duplicate rows:", int(kidney_dataset.duplicated().sum()))
print("\nCKD target distribution:")
print(kidney_dataset["CKD_Status"].value_counts().sort_index())
print("\nDialysis target distribution:")
print(kidney_dataset["Dialysis_Needed"].value_counts().sort_index())


# ---------------------------------------------------------------------
# 2. SHARED TRAIN-TEST SPLIT FOR CKD CLASSIFICATION
# ---------------------------------------------------------------------

X = kidney_dataset[FEATURES]
y = kidney_dataset["CKD_Status"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y,
)

print("\nCKD split sizes:")
print(f"Training: {len(X_train):,}")
print(f"Test:     {len(X_test):,}")


# ---------------------------------------------------------------------
# 3. CKD MODEL TRAINING
# ---------------------------------------------------------------------

ckd_models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=RANDOM_STATE),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=RANDOM_STATE,
    ),
}

for model in ckd_models.values():
    model.fit(X_train, y_train)


# ---------------------------------------------------------------------
# 4. CKD PERFORMANCE: TRAINING AND TEST DATASETS
# ---------------------------------------------------------------------

ckd_performance_rows = []
ckd_prediction_rows = []

for model_name, model in ckd_models.items():
    for dataset_name, X_part, y_actual in [
        ("Training", X_train, y_train),
        ("Test", X_test, y_test),
    ]:
        predicted = model.predict(X_part)
        cm = confusion_matrix(y_actual, predicted, labels=[0, 1])
        tn, fp, fn, tp = cm.ravel()

        positive_class_index = list(model.classes_).index(1)
        probabilities = model.predict_proba(X_part)[:, positive_class_index]

        metrics = {
            "Model": model_name,
            "Dataset": dataset_name,
            "Accuracy": accuracy_score(y_actual, predicted),
            "Sensitivity": recall_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
            "Specificity": tn / (tn + fp) if (tn + fp) else 0.0,
            "Precision": precision_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
            "F1_Score": f1_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
            "TN": tn,
            "FP": fp,
            "FN": fn,
            "TP": tp,
        }
        ckd_performance_rows.append(metrics)

        ckd_prediction_rows.append(
            pd.DataFrame(
                {
                    "Model": model_name,
                    "Dataset": dataset_name,
                    "Record_ID": kidney_dataset.loc[X_part.index, "Record_ID"].to_numpy(),
                    "Actual_CKD": y_actual.to_numpy(),
                    "Predicted_CKD": predicted,
                    "CKD_Probability": probabilities,
                }
            )
        )

        print(f"\nCKD {model_name} - {dataset_name}")
        print(cm)
        if dataset_name == "Test":
            print(classification_report(y_actual, predicted, zero_division=0))

ckd_all_model_performance = pd.DataFrame(ckd_performance_rows)
ckd_all_model_predictions = pd.concat(ckd_prediction_rows, ignore_index=True)

# Retain the original Logistic Regression test-metrics file for compatibility.
ckd_logistic_test_performance = ckd_all_model_performance[
    (ckd_all_model_performance["Model"] == "Logistic Regression")
    & (ckd_all_model_performance["Dataset"] == "Test")
][["Model", "Dataset", "Accuracy", "Sensitivity", "Specificity", "Precision", "F1_Score"]].copy()

ckd_all_model_performance.to_csv(
    OUTPUT_DIR / "ckd_all_model_performance.csv", index=False
)
ckd_logistic_test_performance.to_csv(
    OUTPUT_DIR / "ckd_model_performance.csv", index=False
)
ckd_all_model_predictions.to_csv(
    OUTPUT_DIR / "ckd_all_model_predictions.csv", index=False
)

# Retain a dedicated Logistic Regression test-predictions file.
logistic_test_predictions = ckd_all_model_predictions[
    (ckd_all_model_predictions["Model"] == "Logistic Regression")
    & (ckd_all_model_predictions["Dataset"] == "Test")
].copy()
logistic_test_predictions.to_csv(
    OUTPUT_DIR / "ckd_test_predictions.csv", index=False
)


# ---------------------------------------------------------------------
# 5. CKD FEATURE IMPORTANCE
# ---------------------------------------------------------------------

ckd_importance_rows = []

for model_name, model in ckd_models.items():
    importance = permutation_importance(
        model,
        X_test,
        y_test,
        n_repeats=10,
        random_state=RANDOM_STATE,
        scoring="accuracy",
    )

    ckd_importance_rows.append(
        pd.DataFrame(
            {
                "Model": model_name,
                "Feature": X_test.columns,
                "Importance": importance.importances_mean,
                "Importance_Std": importance.importances_std,
            }
        )
    )

ckd_feature_importance_comparison = pd.concat(
    ckd_importance_rows, ignore_index=True
)
ckd_feature_importance_comparison.to_csv(
    OUTPUT_DIR / "ckd_feature_importance_comparison.csv", index=False
)


# ---------------------------------------------------------------------
# 6. CKD CROSS-VALIDATION ON TRAINING DATA ONLY
# ---------------------------------------------------------------------
# The held-out test set is not used in cross-validation. This keeps the
# final test evaluation independent of the model-selection exercise.

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=RANDOM_STATE,
)

cv_rows = []
for model_name, model in ckd_models.items():
    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring="accuracy",
    )
    cv_rows.append(
        {
            "Model": model_name,
            "CV_Mean_Accuracy": scores.mean(),
            "CV_Std_Accuracy": scores.std(),
            "Fold_1": scores[0],
            "Fold_2": scores[1],
            "Fold_3": scores[2],
            "Fold_4": scores[3],
            "Fold_5": scores[4],
        }
    )
    print(f"\n{model_name} training-set 5-fold CV scores: {scores}")
    print(f"Mean CV accuracy: {scores.mean():.4f}")

pd.DataFrame(cv_rows).to_csv(
    OUTPUT_DIR / "ckd_training_cross_validation.csv", index=False
)


# ---------------------------------------------------------------------
# 7. DIALYSIS TRAIN-TEST SPLIT AND LOGISTIC REGRESSION
# ---------------------------------------------------------------------

X_dialysis = kidney_dataset[FEATURES]
y_dialysis = kidney_dataset["Dialysis_Needed"]

X_dialysis_train, X_dialysis_test, y_dialysis_train, y_dialysis_test = train_test_split(
    X_dialysis,
    y_dialysis,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y_dialysis,
)

print("\nDialysis target distribution:")
print("Training:")
print(y_dialysis_train.value_counts().sort_index())
print("Test:")
print(y_dialysis_test.value_counts().sort_index())

dialysis_model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
)
dialysis_model.fit(X_dialysis_train, y_dialysis_train)


# ---------------------------------------------------------------------
# 8. DIALYSIS CONFUSION MATRICES AND PERFORMANCE
# ---------------------------------------------------------------------

dialysis_datasets = [
    ("Training", X_dialysis_train, y_dialysis_train),
    ("Test", X_dialysis_test, y_dialysis_test),
]

dialysis_confusion_rows = []
dialysis_performance_rows = []
dialysis_prediction_rows = []

for dataset_name, X_part, y_actual in dialysis_datasets:
    predicted = dialysis_model.predict(X_part)
    probabilities = dialysis_model.predict_proba(X_part)
    positive_class_index = list(dialysis_model.classes_).index(1)
    positive_probabilities = probabilities[:, positive_class_index]

    cm = confusion_matrix(y_actual, predicted, labels=[0, 1])
    tn, fp, fn, tp = cm.ravel()

    print(f"\nDIALYSIS {dataset_name.upper()} CONFUSION MATRIX")
    print(cm)

    dialysis_confusion_rows.append(
        {
            "Dataset": dataset_name,
            "TN": tn,
            "FP": fp,
            "FN": fn,
            "TP": tp,
        }
    )

    dialysis_performance_rows.append(
        {
            "Model": "Logistic Regression",
            "Dataset": dataset_name,
            "Accuracy": accuracy_score(y_actual, predicted),
            "Sensitivity": recall_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
            "Specificity": tn / (tn + fp) if (tn + fp) else 0.0,
            "Precision": precision_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
            "F1_Score": f1_score(
                y_actual, predicted, pos_label=1, zero_division=0
            ),
        }
    )

    dialysis_prediction_rows.append(
        pd.DataFrame(
            {
                "Dataset": dataset_name,
                "Record_ID": kidney_dataset.loc[X_part.index, "Record_ID"].to_numpy(),
                "Actual_Dialysis": y_actual.to_numpy(),
                "Predicted_Dialysis": predicted,
                "Dialysis_Probability": positive_probabilities,
            }
        )
    )

dialysis_confusion_export = pd.DataFrame(dialysis_confusion_rows)
dialysis_train_test_performance = pd.DataFrame(dialysis_performance_rows)
dialysis_all_predictions = pd.concat(dialysis_prediction_rows, ignore_index=True)

dialysis_confusion_export.to_csv(
    OUTPUT_DIR / "dialysis_confusion_matrices.csv", index=False
)
dialysis_train_test_performance.to_csv(
    OUTPUT_DIR / "dialysis_model_performance.csv", index=False
)
dialysis_all_predictions.to_csv(
    OUTPUT_DIR / "dialysis_test_predictions.csv", index=False
)


# ---------------------------------------------------------------------
# 9. DIALYSIS PERMUTATION FEATURE IMPORTANCE
# ---------------------------------------------------------------------

dialysis_importance_result = permutation_importance(
    dialysis_model,
    X_dialysis_test,
    y_dialysis_test,
    n_repeats=10,
    random_state=RANDOM_STATE,
    scoring="balanced_accuracy",
)

dialysis_feature_importance = pd.DataFrame(
    {
        "Feature": X_dialysis_test.columns,
        "Importance_Mean": dialysis_importance_result.importances_mean,
        "Importance_Std": dialysis_importance_result.importances_std,
    }
).sort_values("Importance_Mean", ascending=False)

dialysis_feature_importance.insert(
    0, "Rank", range(1, len(dialysis_feature_importance) + 1)
)
dialysis_feature_importance.to_csv(
    OUTPUT_DIR / "dialysis_logistic_regression_feature_importance.csv",
    index=False,
)


# ---------------------------------------------------------------------
# 10. GFR RULE EXPLORATION (DESCRIPTIVE COMPARISONS)
# ---------------------------------------------------------------------
# These are exploratory threshold comparisons, not clinical diagnoses.

gfr_below_15 = kidney_dataset["GFR"] < 15
gfr_below_60 = kidney_dataset["GFR"] < 60

print("\nGFR < 15 versus dialysis requirement:")
print(
    pd.crosstab(
        gfr_below_15,
        kidney_dataset["Dialysis_Needed"],
        rownames=["GFR below 15"],
        colnames=["Dialysis_Needed"],
    )
)

print("\nGFR < 60 versus CKD status:")
print(
    pd.crosstab(
        gfr_below_60,
        kidney_dataset["CKD_Status"],
        rownames=["GFR below 60"],
        colnames=["CKD_Status"],
    )
)


# ---------------------------------------------------------------------
# 11. FINAL OUTPUT SUMMARY
# ---------------------------------------------------------------------

print("\nCKD MODEL PERFORMANCE")
print(
    ckd_all_model_performance[
        ["Model", "Dataset", "Accuracy", "Sensitivity", "Specificity", "Precision", "F1_Score"]
    ].to_string(index=False)
)

print("\nDIALYSIS MODEL PERFORMANCE")
print(dialysis_train_test_performance.to_string(index=False))

print(f"\nAll output files have been saved to: {OUTPUT_DIR.resolve()}")
