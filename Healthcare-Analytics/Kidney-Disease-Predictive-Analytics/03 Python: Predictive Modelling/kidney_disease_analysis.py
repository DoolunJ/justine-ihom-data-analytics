import pandas as pd

Kidney_dataset = pd.read_csv("../01 Data: Kidney Disease Dataset/kidney_disease_dataset.csv")

# Create a unique analytical ID for every record
Kidney_dataset.insert(
    0,
    'Record_ID',
    range(1, len(Kidney_dataset) + 1)
)

# Display the first five records to verify the IDs

print(Kidney_dataset.head())
# Define predictor variables
X = Kidney_dataset[
    ['Age', 'Creatinine_Level', 'BUN',
     'Diabetes', 'Hypertension', 'GFR', 'Urine_Output']
]

# Define the target variable
y = Kidney_dataset['CKD_Status']
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
from sklearn.linear_model import LogisticRegression

# Create the model
ckd_model = LogisticRegression(max_iter=1000)
# Train the CKD model
ckd_model.fit(X_train, y_train)
# Generate CKD predictions
y_pred = ckd_model.predict(X_test)
from sklearn.metrics import accuracy_score

# Calculate prediction accuracy
accuracy = accuracy_score(y_test, y_pred)

print("CKD Model Accuracy:", accuracy)
from sklearn.metrics import confusion_matrix

# Generate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)
from sklearn.metrics import (
    recall_score,
    precision_score,
    f1_score
)


# Extract confusion matrix values
tn, fp, fn, tp = cm.ravel()

# Calculate performance metrics
sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0

specificity = tn / (tn + fp) if (tn + fp) > 0 else 0

precision = precision_score(
    y_test, y_pred, zero_division=0
)

f1 = f1_score(
    y_test, y_pred, zero_division=0
)

print("Sensitivity:", sensitivity)
print("Specificity:", specificity)
print("Precision:", precision)
print("F1-Score:", f1)
# Create a table of CKD model performance metrics
ckd_performance = pd.DataFrame({
    'Metric': [
        'Accuracy',
        'Sensitivity',
        'Specificity',
        'Precision',
        'F1_Score'
    ],
    'Value': [
        accuracy,
        sensitivity,
        specificity,
        precision,
        f1
    ]
})

# Export CKD performance metrics to CSV
ckd_performance.to_csv("../04 Model Outputs/ckd_model_performance.csv", index=False)

# Display the exported metrics
print("\nCKD model performance exported successfully.")
print(ckd_performance)
# Define predictors for dialysis prediction
X_dialysis = Kidney_dataset[
    ['Age', 'Creatinine_Level', 'BUN',
     'Diabetes', 'Hypertension', 'GFR', 'Urine_Output']
]

# Define dialysis target
y_dialysis = Kidney_dataset['Dialysis_Needed']
# Split dialysis data into training and testing sets
X_dialysis_train, X_dialysis_test, y_dialysis_train, y_dialysis_test = train_test_split(
    X_dialysis,
    y_dialysis,
    test_size=0.20,
    random_state=42,
    stratify=y_dialysis
)
# Check dialysis distribution in training data
print("Training set:")
print(y_dialysis_train.value_counts())

# Check dialysis distribution in testing data
print("Testing set:")
print(y_dialysis_test.value_counts())

# Create the dialysis prediction model
dialysis_model = LogisticRegression(
    max_iter=1000,
    class_weight='balanced'
)
print(dialysis_model)

# Train the dialysis model
dialysis_model.fit(X_dialysis_train, y_dialysis_train)

# Generate dialysis predictions
y_dialysis_pred = dialysis_model.predict(X_dialysis_test)
print(pd.Series(y_dialysis_pred).value_counts())
from sklearn.metrics import confusion_matrix

# Compare actual and predicted dialysis outcomes
cm_dialysis = confusion_matrix(
    y_dialysis_test,
    y_dialysis_pred
)

print("Dialysis Confusion Matrix:")
print(cm_dialysis)

print(pd.crosstab(
    Kidney_dataset['GFR'] < 15,
    Kidney_dataset['Dialysis_Needed'],
    rownames=['GFR below 15'],
    colnames=['Dialysis_Needed']
))
gfr_prediction = (Kidney_dataset['GFR'] < 15).astype(int)

print(pd.crosstab(
    Kidney_dataset['Dialysis_Needed'],
    gfr_prediction,
    rownames=['Actual'],
    colnames=['GFR Rule Prediction']
))

print(pd.crosstab(
    Kidney_dataset['GFR'] < 60,
    Kidney_dataset['CKD_Status'],
    rownames=['GFR below 60'],
    colnames=['CKD_Status']
))
ckd_errors = X_test.copy()

ckd_errors['Actual_CKD'] = y_test
ckd_errors['Predicted_CKD'] = y_pred

errors = ckd_errors[
    ckd_errors['Actual_CKD'] != ckd_errors['Predicted_CKD']
]

print(errors)
print("Total incorrect predictions:", len(errors))
false_positives = errors[
    (errors['Actual_CKD'] == 0) &
    (errors['Predicted_CKD'] == 1)
]

false_negatives = errors[
    (errors['Actual_CKD'] == 1) &
    (errors['Predicted_CKD'] == 0)
]

print("FALSE POSITIVES")
print(false_positives)

print("\nFALSE NEGATIVES")
print(false_negatives)
print()
print("FALSE POSITIVES: AVERAGE VALUES")
print(false_positives[
    ['Age', 'Creatinine_Level', 'BUN', 'GFR', 'Urine_Output']
].mean())

print("\nFALSE NEGATIVES: AVERAGE VALUES")
print(false_negatives[
    ['Age', 'Creatinine_Level', 'BUN', 'GFR', 'Urine_Output']
].mean())
print("FALSE POSITIVES")
print(false_positives[['Diabetes', 'Hypertension']].mean() * 100)

print("\nFALSE NEGATIVES")
print(false_negatives[['Diabetes', 'Hypertension']].mean() * 100)
ckd_probabilities = ckd_model.predict_proba(X_test)

# Create a table of CKD test predictions
ckd_predictions_output = pd.DataFrame({
    'Record_ID': Kidney_dataset.loc[X_test.index, 'Record_ID'],
    'Actual_CKD': y_test,
    'Predicted_CKD': y_pred,
    'CKD_Probability': ckd_probabilities[:, 1]
})
# Export the CKD predictions to a CSV file
ckd_predictions_output.to_csv("../04 Model Outputs/ckd_test_predictions.csv", index=False)


# Confirm that the file has been created
print("\nCKD predictions exported successfully.")

print(ckd_predictions_output.head())
print(ckd_probabilities[:10])
ckd_pred_040 = (ckd_probabilities[:, 1] >= 0.40).astype(int)

print(confusion_matrix(y_test, ckd_pred_040))
from sklearn.tree import DecisionTreeClassifier
ckd_tree = DecisionTreeClassifier(
    random_state=42
)
ckd_tree.fit(X_train, y_train) 
print()
y_tree_pred = ckd_tree.predict(X_test)
print(y_tree_pred[:20])

tree_accuracy = accuracy_score(y_test, y_tree_pred)

print("Decision Tree Accuracy:", tree_accuracy)


tree_cm = confusion_matrix(y_test, y_tree_pred)

print(tree_cm)
y_tree_train_pred = ckd_tree.predict(X_train)

print("Training Accuracy:",
      accuracy_score(y_train, y_tree_train_pred))
print("Tree Depth:", ckd_tree.get_depth())
print("Number of Leaves:", ckd_tree.get_n_leaves())
feature_importance = pd.DataFrame({
    'Feature': X_train.columns,
    'Importance': ckd_tree.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by='Importance',
    ascending=False
)

print(feature_importance)
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

plt.figure(figsize=(18, 10))

plot_tree(
    ckd_tree,
    feature_names=X_train.columns,
    class_names=['No CKD', 'CKD'],
    filled=True,
    rounded=True
)

plt.show()
from sklearn.tree import export_text

tree_rules = export_text(
    ckd_tree,
    feature_names=list(X_train.columns)
)

print(tree_rules)

# Train the model using the training dataset
ckd_tree_2 = DecisionTreeClassifier(random_state=42)

ckd_tree_2.fit(X_train, y_train)
# Display the maximum depth of the new Decision Tree
print("New Tree Depth:", ckd_tree_2.get_depth())

# Display the number of terminal leaves
print("New Tree Leaves:", ckd_tree_2.get_n_leaves())

# Display the accuracy of the new model on test data
y_tree_2_pred = ckd_tree_2.predict(X_test)

print("New Tree Accuracy:",
      accuracy_score(y_test, y_tree_2_pred))
# Import the Random Forest classification algorithm
from sklearn.ensemble import RandomForestClassifier
# Create a Random Forest model with 100 decision trees
ckd_forest = RandomForestClassifier(
    n_estimators=100,  # Number of trees in the forest
    random_state=42    # Ensure reproducible results
)
# Train the Random Forest using the training dataset
ckd_forest.fit(X_train, y_train)
# Use the trained Random Forest to predict CKD status
y_forest_pred = ckd_forest.predict(X_test)

# Display the first 20 predictions
print(y_forest_pred[:20])

# Compare predictions with actual CKD labels
forest_accuracy = accuracy_score(y_test, y_forest_pred)

# Display the model's accuracy
print("Random Forest Accuracy:", forest_accuracy)
# Predict CKD status for the training records
y_forest_train_pred = ckd_forest.predict(X_train)

# Calculate training accuracy
forest_train_accuracy = accuracy_score(
    y_train,
    y_forest_train_pred
)

# Display training accuracy
print("Random Forest Training Accuracy:", forest_train_accuracy)
# Import the classification report function
from sklearn.metrics import classification_report

# Evaluate Logistic Regression
print("LOGISTIC REGRESSION")
print(classification_report(y_test, y_pred))

# Evaluate Decision Tree
print("\nDECISION TREE")
print(classification_report(y_test, y_tree_pred))

# Evaluate Random Forest
print("\nRANDOM FOREST")
print(classification_report(y_test, y_forest_pred))
# Import cross-validation tools
from sklearn.model_selection import StratifiedKFold, cross_val_score

# Create five stratified folds, maintaining class proportions
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)
# plt.show()
# plt.show ()
# Evaluate Logistic Regression using 5-fold cross-validation
logistic_scores = cross_val_score(
    ckd_model, X, y, cv=cv, scoring='accuracy'
)

# Evaluate Decision Tree using 5-fold cross-validation
tree_scores = cross_val_score(
    ckd_tree, X, y, cv=cv, scoring='accuracy'
)

# Evaluate Random Forest using 5-fold cross-validation
forest_scores = cross_val_score(
    ckd_forest, X, y, cv=cv, scoring='accuracy'
)

# Display accuracy for each fold and the average
print("Logistic Regression:", logistic_scores)
print("Logistic Regression Mean:", logistic_scores.mean())

print("Decision Tree:", tree_scores)
print("Decision Tree Mean:", tree_scores.mean())

print("Random Forest:", forest_scores)
print("Random Forest Mean:", forest_scores.mean())

# Extract feature importance from the trained Decision Tree
tree_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': ckd_tree.feature_importances_
})

# Sort features from highest to lowest importance
tree_importance = tree_importance.sort_values(
    by='Importance',
    ascending=False
)

# Display the results
print(tree_importance)
# Extract feature importance from the trained Random Forest
forest_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': ckd_forest.feature_importances_
})

# Sort features from highest to lowest importance
forest_importance = forest_importance.sort_values(
    by='Importance',
    ascending=False
)

# Display the results
print(forest_importance)


# Prepare the three trained CKD models for Power BI export
models = {
    'Logistic Regression': ckd_model,
    'Decision Tree': ckd_tree,
    'Random Forest': ckd_forest
}

# Store training and test predictions for all three models
all_model_predictions = []

# Loop through each trained model
for model_name, model in models.items():

    # Evaluate both training and test datasets
    datasets = [
        ('Training', X_train, y_train),
        ('Test', X_test, y_test)
    ]

    # Generate predictions for each dataset
    for dataset_name, X_data, y_actual in datasets:

        # Generate predicted CKD classifications
        predicted = model.predict(X_data)

        # Generate probability of CKD-positive classification
        probabilities = model.predict_proba(X_data)

        # Locate the probability column for CKD-positive class (1)
        positive_class_index = list(model.classes_).index(1)

        # Create the prediction output table
        prediction_output = pd.DataFrame({
            'Model': model_name,
            'Dataset': dataset_name,
            'Record_ID': Kidney_dataset.loc[X_data.index, 'Record_ID'],
            'Actual_CKD': y_actual,
            'Predicted_CKD': predicted,
            'CKD_Probability': probabilities[:, positive_class_index]
        })

        # Add the model predictions to the combined collection
        all_model_predictions.append(prediction_output)

# Combine all model predictions into one table
ckd_all_predictions = pd.concat(
    all_model_predictions,
    ignore_index=True
)


# Export the combined predictions for Power BI
ckd_all_predictions.to_csv("../04 Model Outputs/ckd_all_model_predictions.csv", index=False)

# Confirm successful export
print("\nAll CKD model predictions exported successfully.")
print(ckd_all_predictions.groupby(['Model', 'Dataset']).size())
print(ckd_all_predictions.head())

# Import permutation importance from scikit-learn
from sklearn.inspection import permutation_importance


# Store feature importance results for all models
all_feature_importance = []

# Calculate permutation importance for each model
for model_name, model in models.items():

    # Measure the effect of shuffling each feature on test accuracy
    importance_result = permutation_importance(
        model,
        X_test,
        y_test,
        n_repeats=10,
        random_state=42,
        scoring='accuracy'
    )

    # Organise the results into a table
    importance_output = pd.DataFrame({
        'Model': model_name,
        'Feature': X_test.columns,
        'Importance': importance_result.importances_mean
    })

    # Add the results to the combined collection
    all_feature_importance.append(importance_output)

# Combine results from all three models
feature_importance_comparison = pd.concat(
    all_feature_importance,
    ignore_index=True
)

# Export feature importance results for Power BI
ckd_feature_importance_comparison.to_csv("../04 Model Outputs/ckd_feature_importance_comparison.csv", index=False)

# Confirm successful export
print("\nFeature importance comparison exported successfully.")
print(feature_importance_comparison)

# DIALYSIS TRAINING AND TEST CONFUSION MATRICES

# Store the training and test datasets
dialysis_datasets = [
    ("Training", X_dialysis_train, y_dialysis_train),
    ("Test", X_dialysis_test, y_dialysis_test)
]

# Create an empty list to store confusion matrix results
dialysis_confusion_rows = []

# Calculate confusion matrix for each dataset
for dataset_name, X_data, y_actual in dialysis_datasets:

    # Generate predictions
    y_predicted = dialysis_model.predict(X_data)

    # Calculate confusion matrix
    cm = confusion_matrix(
        y_actual,
        y_predicted,
        labels=[0, 1]
    )

    # Extract TN, FP, FN and TP
    tn, fp, fn, tp = cm.ravel()

    # Store the results
    dialysis_confusion_rows.append({
        "Dataset": dataset_name,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "TP": tp
    })

    # Display the confusion matrix
    print(f"\nDIALYSIS {dataset_name.upper()} CONFUSION MATRIX")
    print(cm)

# Create one combined confusion matrix table
dialysis_confusion_export = pd.DataFrame(
    dialysis_confusion_rows
)

# Export the combined confusion matrices
dialysis_confusion_export.to_csv("../04 Model Outputs/dialysis_confusion_matrices.csv", index=False)


# Confirm successful export
print("\nDialysis confusion matrices exported successfully.")
print(dialysis_confusion_export)

# DIALYSIS LOGISTIC REGRESSION MODEL PERFORMANCE

# Create an empty list to store performance results
dialysis_performance_rows = []

# Evaluate both training and test datasets
for dataset_name, X_data, y_actual in dialysis_datasets:

    # Generate predictions
    y_predicted = dialysis_model.predict(X_data)

    # Calculate confusion matrix
    cm = confusion_matrix(
        y_actual,
        y_predicted,
        labels=[0, 1]
    )

    # Extract confusion matrix values
    tn, fp, fn, tp = cm.ravel()

    # Calculate performance metrics
    performance = {
        "Model": "Logistic Regression",
        "Dataset": dataset_name,

        "Accuracy": accuracy_score(
            y_actual, y_predicted
        ),

        "Sensitivity": recall_score(
            y_actual, y_predicted,
            pos_label=1,
            zero_division=0
        ),

        "Specificity": (
            tn / (tn + fp)
            if (tn + fp) > 0 else 0
        ),

        "Precision": precision_score(
            y_actual, y_predicted,
            pos_label=1,
            zero_division=0
        ),

        "F1_Score": f1_score(
            y_actual, y_predicted,
            pos_label=1,
            zero_division=0
        )
    }

    # Add results to the collection
    dialysis_performance_rows.append(performance)

# Create the performance table
dialysis_train_test_performance = pd.DataFrame(
    dialysis_performance_rows
)

# Export performance results
dialysis_train_test_performance.to_csv("../04 Model Outputs/dialysis_model_performance.csv", index=False)

# Confirm successful export
print("\nDIALYSIS MODEL PERFORMANCE")
print(dialysis_train_test_performance)

print("\nDialysis model performance exported successfully.")

# DIALYSIS LOGISTIC REGRESSION FEATURE IMPORTANCE

# Import permutation importance

# Calculate permutation importance using test data
dialysis_importance_result = permutation_importance(
    dialysis_model,
    X_dialysis_test,
    y_dialysis_test,
    n_repeats=10,
    random_state=42,
    scoring="balanced_accuracy"
)

# Create the feature importance table
dialysis_feature_importance = pd.DataFrame({
    "Feature": X_dialysis_test.columns,
    "Importance_Mean": dialysis_importance_result.importances_mean,
    "Importance_Std": dialysis_importance_result.importances_std
})

# Sort features from highest to lowest importance
dialysis_feature_importance = dialysis_feature_importance.sort_values(
    by="Importance_Mean",
    ascending=False
)

# Add feature ranking
dialysis_feature_importance.insert(
    0,
    "Rank",
    range(1, len(dialysis_feature_importance) + 1)
)

# Export feature importance to CSV
dialysis_feature_importance.to_csv("../04 Model Outputs/dialysis_logistic_regression_feature_importance.csv", index=False)

# Display the results
print("\nDIALYSIS LOGISTIC REGRESSION FEATURE IMPORTANCE")
print(dialysis_feature_importance)

# Confirm successful export
print("\nDialysis feature importance exported successfully.")
