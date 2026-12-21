## Kidney Disease Predictive Analytics

An end-to-end healthcare data analytics project exploring Chronic Kidney Disease (CKD) classification and dialysis prediction using Python, machine learning and Microsoft Power BI.

The project demonstrates how healthcare data can be prepared, explored, analysed and used to develop predictive models, evaluate their performance and communicate findings through interactive dashboards.

**Dataset:** 2,304 synthetic patient records  
**Predictive objectives:** CKD classification and dialysis prediction

## 1. Project Objectives

The project was developed to:

- Explore clinical and demographic patterns within a kidney disease dataset.
- Examine the relationship between kidney function indicators and CKD classification.
- Develop machine learning models for CKD classification.
- Develop a Logistic Regression model for dialysis prediction.
- Evaluate predictive performance using appropriate classification metrics.
- Investigate the importance of clinical predictors.
- Build interactive Power BI dashboards for communicating analytical findings.


## 2. Project Structure

```text
Kidney-Disease-Predictive-Analytics/
│
├── 01 Data: Kidney Disease Dataset/
│
├── 02 Excel: Data Preparation and Analysis/
│
├── 03 Python: Predictive Modelling/
│   └── kidney_disease_analysis.py
│
├── 04 Model Outputs/
│   ├── ckd_model_performance.csv
│   ├── ckd_test_predictions.csv
│   ├── ckd_all_model_predictions.csv
│   ├── ckd_feature_importance_comparison.csv
│   ├── dialysis_confusion_matrices.csv
│   ├── dialysis_model_performance.csv
│   └── dialysis_logistic_regression_feature_importance.csv
│
├── 05 Power BI: Interactive Dashboards/
│
├── 06 Images: Dashboard Screenshots/
│
├── 07 Project Findings: CKD-Prediction/
│   └── README.md
│
├── 08 Project Findings: Dialysis-Prediction/
│   └── README.md
│
└── README.md
```

## 3. Tools and Technologies

| Tool | Application |
|---|---|
| Python | Data analysis and predictive modelling |
| Pandas | Data manipulation and preparation |
| Scikit-learn | Machine learning and model evaluation |
| Microsoft Excel | Data preparation and exploratory analysis |
| Microsoft Power BI | Interactive dashboards and reporting |
| DAX | Measures, KPIs and dashboard calculations |
| GitHub | Version control and project documentation |
| GitHub Actions | Automated Python execution and output publishing |

## 4. Python Predictive Modelling

Python was used to develop, train and evaluate predictive models for two objectives.

### 4.1 Chronic Kidney Disease Prediction

Three machine learning algorithms were developed:

- Logistic Regression
- Decision Tree
- Random Forest

Model evaluation included:

- Training and test performance.
- Accuracy.
- Sensitivity and specificity.
- Precision and F1-score.
- Confusion matrix analysis.
- False-positive and false-negative classification.
- Feature importance comparison.

### 4.2 Dialysis Prediction

A Logistic Regression model was developed to classify records according to dialysis requirement.

The analysis included:

- Class imbalance assessment.
- Class-weighted Logistic Regression.
- Training and test evaluation.
- Confusion matrix analysis.
- Accuracy, sensitivity, specificity, precision and F1-score.
- Permutation feature importance.

## 5. Key Analytical Findings

### 5.1 CKD Classification

The Logistic Regression model achieved:

| Metric | Result |
|---|---:|
| Accuracy | 83.30% |
| Sensitivity | 82.55% |
| Specificity | 84.07% |
| Precision | 84.35% |
| F1-score | 83.44% |

GFR emerged as the dominant predictor in the CKD analysis.

The Decision Tree and Random Forest models also produced near-perfect classification results, highlighting the need to investigate the relationship between the synthetic dataset's target labels and predictor variables.

[CKD Prediction Findings](./07%20Project%20Findings%3A%20CKD-Prediction/README.md)

### 5.2 Dialysis Prediction

Dialysis-positive records represented 31 of the 2,304 records, equivalent to a prevalence of 1.35%.

The Logistic Regression model achieved:

| Metric | Training | Test |
|---|---:|---:|
| Accuracy | 99.84% | 100.00% |
| Sensitivity | 100.00% | 100.00% |
| Specificity | 99.83% | 100.00% |
| Precision | 89.29% | 100.00% |
| F1-score | 94.34% | 100.00% |

GFR was the dominant predictor in the dialysis model, with a permutation importance value of 0.51 mean decrease in balanced accuracy.

The test confusion matrix recorded six true positives and 455 true negatives, with no false-positive or false-negative classifications.

These results require cautious interpretation because only six dialysis-positive records were present in the test subset.

[Dialysis Prediction Findings](./08%20Project%20Findings%3A%20Dialysis-Prediction/README.md)

## 6. Power BI Interactive Dashboards

Microsoft Power BI was used to develop interactive dashboards for exploring kidney disease patterns, identifying risk factors and evaluating predictive model performance.

The project includes five dashboard views:

### 6.1 CKD Analytics Overview

![CKD Analytics Overview](./06%20Images%3A%20Dashboard%20screenshots/CKD%20Analytics%20Overview.jpg)

Provides an overview of the dataset and key CKD indicators.

### 6.2 CKD Distribution and Risk Factor Analysis

![CKD Distribution and Risk Factor Analysis](./06%20Images%3A%20Dashboard%20screenshots/CKD%20Distribution%20%26%20Risk%20Factor%20Analysis.jpg)

Explores CKD distribution and the relationship between clinical indicators and CKD classification.

### 6.3 CKD Identification

![CKD Identification](./06%20Images%3A%20Dashboard%20screenshots/CKD%20Identification.jpg)

Presents CKD identification patterns across the dataset.

### 6.4 CKD Predictive Modelling

![CKD Predictive Modelling](./06%20Images%3A%20Dashboard%20screenshots/CKD%20Predictive%20Modelling.jpg)

Communicates model performance and predictive classification results.

### 6.5 Dialysis Predictive Modelling

![Dialysis Predictive Modelling](./06%20Images%3A%20Dashboard%20screenshots/Dialysis%20Predictive%20Modelling.jpg)

Presents dialysis prediction performance, confusion matrix results and feature importance.

## 7. GitHub Actions Automation

GitHub Actions was configured to automate the execution of the Python analysis.

The workflow performs the following tasks:

1. Checks out the repository.
2. Sets up the Python environment.
3. Installs the required libraries.
4. Executes the Python analysis script.
5. Generates the seven CSV output files.
6. Commits and pushes updated outputs to the repository.

The workflow can be triggered manually or through relevant changes to project files.

**Workflow file:** `.github/workflows/kidney-analysis.yml`

## 8. Reproducibility and Automation

The Python analysis script and generated model outputs are maintained in GitHub.

GitHub Actions automates the execution of the analysis and publishing of the resulting CSV files.

This supports repeatable analysis, version control and easier project maintenance.

## 9. Clinical Considerations and Limitations

The project uses synthetic patient profiles for educational and analytical purposes. The dataset does not represent actual hospital patients.

The predictive models demonstrate analytical techniques and classification performance within this dataset. Their results should not be assumed to generalise to real clinical populations.

Before any clinical application, the models would require evaluation using suitable real, de-identified patient data, independent validation and appropriate clinical oversight.

Predictive outputs should support investigation and decision-making, not replace professional medical judgement.

## 10. Conclusion

This project demonstrates an end-to-end healthcare analytics workflow, combining data preparation, exploratory analysis, machine learning, model evaluation, Power BI visualisation and automated execution through GitHub Actions.

It provides practical examples of how healthcare data can be transformed into analytical findings that may support research, healthcare planning and clinical decision-support development.

**The central objective is to demonstrate how data analytics can help healthcare professionals identify patterns, investigate risk and make more informed decisions.**
