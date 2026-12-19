# Kidney Disease Predictive Analytics

An end-to-end healthcare analytics project exploring Chronic Kidney Disease classification and dialysis prediction using machine learning and Power BI.

## Project Components

1. Chronic Kidney Disease (CKD) Prediction
2. Dialysis Predictive Modelling
3. Data Preparation and Exploration
4. Model Evaluation and Performance Analysis
5. Interactive Power BI Dashboards

## Tools and Technologies

- Python
- Pandas
- Scikit-learn
- NumPy
- Microsoft Power BI
- DAX
- Microsoft Excel
- GitHub
- GitHub Actions

## Python Predictive Modelling

Python was used to develop and evaluate predictive models for CKD classification and dialysis prediction.

### CKD Prediction

The CKD analysis includes:

- Logistic Regression
- Training and testing data split
- Model accuracy evaluation
- Confusion matrix
- Sensitivity and specificity
- Precision and F1-score
- False-positive and false-negative analysis
- Feature importance comparison

### Dialysis Prediction

The dialysis analysis includes:

- Logistic Regression with class weighting
- Training and testing evaluation
- Confusion matrix analysis
- Accuracy, sensitivity, specificity, precision and F1-score
- Feature importance analysis

## Model Outputs

The Python analysis generates seven CSV output files, stored in the `04 Model Outputs` folder.

| File | Description |
|---|---|
| `ckd_model_performance.csv` | CKD model performance metrics |
| `ckd_test_predictions.csv` | CKD test predictions |
| `ckd_all_model_predictions.csv` | Combined model predictions |
| `ckd_feature_importance_comparison.csv` | Feature importance comparison |
| `dialysis_confusion_matrices.csv` | Dialysis confusion matrices |
| `dialysis_model_performance.csv` | Dialysis model performance |
| `dialysis_logistic_regression_feature_importance.csv` | Dialysis feature importance |

## GitHub Actions Automation

This project uses GitHub Actions to automate the execution of the Python analysis.

The workflow performs the following tasks:

1. Checks out the repository.
2. Sets up the Python environment.
3. Installs the required libraries.
4. Executes the Python analysis script.
5. Generates the seven CSV output files.
6. Commits and pushes the updated outputs to the repository.

The workflow can be triggered manually or through relevant changes to project files.

**Workflow file:** `.github/workflows/kidney-analysis.yml`

## Project Structure

```text
justine-ihom-data-analytics/
│
├── .github/
│   └── workflows/
│       └── kidney-analysis.yml
│
└── Healthcare-Analytics/
    └── Kidney-Disease-Predictive-Analytics/
        ├── 01 Data: Kidney Disease Dataset/
        ├── 02 Excel: Data Preparation and Analysis/
        ├── 03 Python: Predictive Modelling/
        │   └── kidney_disease_analysis.py
        ├── 04 Model Outputs/
        ├── 04 Power BI: Interactive Dashboards/
        ├── 05 Images: Dashboard Screenshots/
        ├── 06 Project Findings: CKD/
        └── 07 Project Findings: Dialysis/
```

## Reproducibility

The Python analysis script and generated model outputs are maintained in GitHub.

GitHub Actions automates the execution and publishing of the output files, supporting repeatable analysis and easier project maintenance.

## Clinical Considerations

The findings represent analytical results from the project dataset. Predictive model outputs are intended for educational and analytical purposes and should not be treated as independent clinical diagnoses or substitutes for professional medical judgement.
