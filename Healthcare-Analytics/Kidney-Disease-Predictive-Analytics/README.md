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

## 2. Project Components

The project is organised into eight stages:

1. Kidney disease dataset.
2. Data preparation and analysis using Excel.
3. Predictive modelling using Python.
4. Model outputs and exported results.
5. Interactive Power BI dashboards.
6. Dashboard screenshots and visual documentation.
7. CKD prediction findings.
8. Dialysis prediction findings.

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

**Detailed findings:** [CKD Prediction Findings](./07%20project%20findings:%20ckd-prediction/)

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

**Detailed findings:** [Dialysis Prediction Findings](./08%20project%20findings:%20dialysis-prediction/)

## 6. Model Outputs

The Python analysis generates seven CSV output files, stored in the `04 Model Outputs` folder.

| File | Description |
|---|---|
| `ckd_model_performance.csv` | CKD model performance metrics |
| `ckd_test_predictions.csv` | CKD test predictions |
| `ckd_all_model_predictions.csv` | Combined CKD model predictions |
| `ckd_feature_importance_comparison.csv` | CKD feature importance comparison |
| `dialysis_confusion_matrices.csv` | Dialysis training and test confusion matrices |
| `dialysis_model_performance.csv` | Dialysis model performance metrics |
| `dialysis_logistic_regression_feature_importance.csv` | Dialysis permutation feature importance |

These outputs support further analysis and visualisation in Power BI.

## 7. Power BI Interactive Dashboards

Microsoft Power BI was used to develop interactive dashboards for communicating the analytical results.

The dashboards include:

- CKD classification analysis.
- CKD model performance comparison.
- Dialysis predictive modelling.
- Training and test confusion matrices.
- Model performance indicators.
- Feature importance visualisations.

The dashboards allow users to explore model results and examine classification performance through visual reporting.

## 8. GitHub Actions Automation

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

## 9. Project Structure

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
├── 07 project findings: ckd-prediction/
│   └── README.md
│
├── 08 project findings: dialysis-prediction/
│   └── README.md
│
└── README.md
```

## 10. Reproducibility and Automation

The Python analysis script and generated model outputs are maintained in GitHub.

GitHub Actions automates the execution of the analysis and publishing of the resulting CSV files.

This supports repeatable analysis, version control and easier project maintenance.

## 11. Clinical Considerations and Limitations

The project uses synthetic patient profiles for educational and analytical purposes. The dataset does not represent actual hospital patients.

The predictive models demonstrate analytical techniques and classification performance within this dataset. Their results should not be assumed to generalise to real clinical populations.

Before any clinical application, the models would require evaluation using suitable real, de-identified patient data, independent validation and appropriate clinical oversight.

Predictive outputs should support investigation and decision-making, not replace professional medical judgement.

## 12. Conclusion

This project demonstrates an end-to-end healthcare analytics workflow, combining data preparation, exploratory analysis, machine learning, model evaluation, Power BI visualisation and automated execution through GitHub Actions.

It provides practical examples of how healthcare data can be transformed into analytical findings that may support research, healthcare planning and clinical decision-support development.

**The central objective is to demonstrate how data analytics can help healthcare professionals identify patterns, investigate risk and make more informed decisions.**
