# Chronic Kidney Disease Prediction: Analytical Findings

## 1. Project Overview

Kidney disease can progress without obvious symptoms, making early identification an important challenge in healthcare. By the time some patients require emergency dialysis, opportunities for earlier intervention may already have been missed.

Hospitals generate valuable information through routine laboratory investigations, clinical assessments, admissions and treatment records. Predictive analytics can help examine these data patterns and identify records that may warrant further clinical assessment.

This project explored how data analytics and machine learning could support two healthcare questions:

1. Which patient records are classified as having Chronic Kidney Disease (CKD)?
2. Which records are classified as requiring dialysis?

The project used a synthetic kidney disease dataset to demonstrate an end-to-end analytical workflow, from data exploration and rule-based classification to machine learning and interactive Power BI reporting.

**Important:** The models were developed using synthetic data. Their results demonstrate analytical methods and should not be interpreted as evidence of clinical performance in a real hospital.

## 2. Project Objectives

The project set out to:

1. Examine the distribution of CKD-positive and CKD-negative records.
2. Investigate kidney function indicators, including GFR, creatinine and BUN.
3. Examine demographic and risk-factor patterns associated with CKD classification.
4. Investigate the distribution of records classified as requiring dialysis.
5. Develop machine learning models for CKD and dialysis classification.
6. Compare model performance using appropriate evaluation metrics.
7. Develop interactive dashboards to communicate analytical findings.
8. Explore how similar analytical methods could support healthcare management and decision-making.

## 3. Exploratory Data Analysis: What the Dataset Revealed

### 3.1 Does GFR Alone Tell the Whole Story?

GFR is an important indicator of kidney function. A GFR below 60 is commonly used as an important threshold in CKD assessment. However, the dataset revealed that this threshold did not capture every record classified as CKD-positive.

The analysis showed:

- All 834 records with GFR below 60 were classified as CKD-positive.
- Another 338 CKD-positive records had GFR values of 60 and above.
- These 338 records represented approximately 29% of all CKD-positive records.

This finding demonstrates that, within this dataset, relying exclusively on a GFR cutoff would fail to identify a substantial proportion of records classified as CKD-positive.

It also highlights the importance of examining other clinical indicators and the wider patient profile rather than relying on a single measurement.

### 3.2 Creatinine and BUN Analysis

Creatinine and Blood Urea Nitrogen (BUN) were grouped into elevated and not-elevated categories to examine their relationship with CKD classification.

The combined analysis revealed:

- The highest CKD-positive proportion, 66.47%, occurred among records where both creatinine and BUN were elevated.
- Records where neither marker was elevated still had a CKD-positive proportion of 35.65%.

This suggests that creatinine and BUN, considered individually or together, did not fully explain the CKD classifications in the dataset.

### 3.3 Demographic and Risk-Factor Analysis

Age groups, diabetes and hypertension categories were examined to understand how CKD classifications were distributed across different demographic and risk-factor groups.

CKD-positive records occurred across all the examined age groups and risk-factor categories.

These findings were descriptive. They showed patterns in the dataset but did not establish that age, diabetes or hypertension caused the observed CKD classifications.

## 4. Rule-Based Classification: Testing Simple Clinical Markers

Before applying machine learning, I tested two simple classification approaches using creatinine and BUN.

- **AND rule:** Both creatinine and BUN must be elevated for a record to be classified as positive.
- **OR rule:** Either creatinine or BUN must be elevated for a record to be classified as positive.

### 4.1 Results Across the Full Dataset

| Evaluation Metric | AND Rule | OR Rule |
|---|---:|---:|
| Accuracy | 56.42% | 58.94% |
| Sensitivity | 28.92% | 80.29% |
| Specificity | 84.85% | 36.84% |
| Precision | 66.47% | 56.82% |
| F1-score | 40.31% | 66.55% |

The OR rule achieved higher sensitivity, identifying more CKD-positive records, but had substantially lower specificity.

The AND rule achieved higher specificity but missed a considerable proportion of positive records.

This demonstrated the trade-off between identifying more positive cases and generating false-positive classifications.

### 4.2 Can Simple Rules Identify CKD-Positive Records When GFR Is 60 or Above?

To investigate the records that might be missed by a GFR-only threshold, I examined the 1,470 records with GFR values of 60 and above.

| Evaluation Metric | AND Rule | OR Rule |
|---|---:|---:|
| Sensitivity | 43.2% | 100% |
| Specificity | 84.9% | 36.8% |
| Precision | 46.1% | 32.1% |

The results revealed two important limitations:

- The AND rule missed more than half of the CKD-positive records in this subgroup.
- The OR rule identified all CKD-positive records but also classified 1,053 of the 1,470 records as positive, approximately 72% of the subgroup.

The OR rule would therefore generate a substantial number of false-positive classifications if used alone.

**Finding:** Neither simple rule provided a satisfactory balance between sensitivity and specificity. This supported further investigation using predictive modelling approach.

## 5. Machine Learning: Can Predictive Models Improve Classification?

Logistic Regression, Decision Tree and Random Forest models were developed to classify CKD records.

### 5.1 Logistic Regression Performance

The Logistic Regression model achieved the following results:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 83.30% |
| Sensitivity | 82.55% |
| Specificity | 84.07% |
| Precision | 84.35% |
| F1-score | 83.44% |

The model correctly classified approximately 83 out of every 100 records.

Its sensitivity of 82.55% indicated that it identified approximately 83% of the records classified as CKD-positive.

Its specificity of 84.07% indicated that it correctly classified approximately 84% of the CKD-negative records.

The precision of 84.35% showed that approximately 84% of records predicted as CKD-positive were actually CKD-positive in the test data.

### 5.2 Feature Importance

The feature importance analysis for Logistic Regression identified GFR as the dominant predictor.

| Predictor | Reported Importance |
|---|---:|
| GFR | 59.6% |
| BUN | 23.0% |
| Creatinine | 13.6% |
| Diabetes and Hypertension | Relatively low |

GFR contributed the largest share of the reported importance, followed by BUN and creatinine.

This finding is consistent with the strong relationship between kidney function measurements and CKD classification in the dataset.

However, feature importance describes the model's reliance on variables. It does not establish clinical causation.

### 5.3 Decision Tree and Random Forest Performance

Decision Tree and Random Forest achieved 100% accuracy on the training and test datasets, with cross-validation results of approximately 99.96%.

Although these scores appear impressive, they require careful interpretation.

The near-perfect performance suggests that the synthetic dataset may contain highly consistent classification patterns. The models may have learned deterministic relationships between the clinical measurements and the target labels.

Consequently, the results should not be interpreted as evidence that these models would achieve similar accuracy on real hospital records.

**Key finding:** The Logistic Regression model provided a more moderate performance result, while the near-perfect tree-based results highlighted the need to investigate label construction, feature-target relationships and potential information leakage before making clinical claims.

## 6. Power BI Analysis and Visualisation

An interactive Power BI dashboard was developed to communicate the analytical findings through visual comparisons, indicators and filters.

### 6.1 Key Performance Indicators

The dashboard included indicators for:

- Total records.
- CKD-positive and CKD-negative records.
- CKD-positive rate.
- Records classified as requiring dialysis.
- CKD-positive and CKD-negative records with GFR below 60.
- CKD-positive and CKD-negative records with GFR of 60 or above.
- Predicted CKD-positive records under the AND and OR rules.
- Diabetes and hypertension groups.

A Python models slicer was also included to support comparisons between model outputs.

### 6.2 Healthcare Performance Indicators

| Indicator | Analytical Purpose |
|---|---|
| CKD-positive count | Measure the number of records classified as CKD-positive. |
| CKD classification rate | Understand the proportion classified as CKD-positive. |
| Dialysis-positive count | Measure records classified as requiring dialysis. |
| Dialysis classification rate | Understand the proportion classified as requiring dialysis. |
| GFR category distribution | Examine the distribution of kidney function categories. |
| Marker group distribution | Compare creatinine and BUN patterns. |

### 6.3 Dashboard Value

Interactive reporting allows users to examine the dataset from different perspectives rather than relying exclusively on static tables.

In a real hospital environment, similar dashboards could support clinical reporting, service planning and management reviews, provided suitable operational and clinical data were available.

## 7. Healthcare Management Implications

The project demonstrates several potential applications of predictive analytics in healthcare management.

**Earlier identification and screening**

Analytical models could help identify records that warrant further assessment, repeat testing or referral for clinical review.

**Dialysis capacity planning**

Validated estimates of future dialysis demand could help hospitals plan dialysis chairs, staffing, equipment and supplies.

**Targeted outreach**

Risk-factor patterns could help healthcare teams investigate which groups may benefit from targeted screening programmes.

**Operational and cost planning**

Earlier identification and planned care may help healthcare organisations reduce avoidable emergency presentations and improve resource planning.

**Transparent decision support**

Model outputs, performance metrics and feature importance can help clinicians examine how predictions were generated rather than relying on unexplained classifications.

These are potential applications, not outcomes demonstrated by the synthetic dataset.

## 8. Limitations and Responsible Implementation

The project was developed with clear limitations in mind.

### 8.1 Synthetic Data

The dataset contains simulated patient profiles rather than actual hospital records. Synthetic data provides a safe environment for demonstrating analytical methods, but it may be cleaner and more uniform than real electronic health records.

Real hospital data can contain missing values, inconsistent measurements, coding errors, changes in clinical practice and other complexities.

### 8.2 Model Generalisation

The reported model performance cannot be assumed to transfer to a real hospital environment.

Before clinical application, the models would require testing and validation using suitable, de-identified local patient data.

### 8.3 GFR and Target Classification

GFR is used as a predictor in the models and is also closely associated with CKD classification. This creates a potential overlap between the predictor and the target definition.

The high performance of the tree-based models may partly reflect this relationship. Further investigation would be needed to determine how well the models identify risk beyond information already represented in standard kidney function measurements.

### 8.4 Clinical Decision Support

The models are intended as demonstrations of clinical decision-support methods, not autonomous diagnostic instruments.

Any real-world implementation would require clinical oversight, appropriate validation, monitoring and governance.

## 9. Overall Findings

The project produced several important findings:

1. GFR below 60 captured 834 CKD-positive records, but another 338 CKD-positive records had GFR values of 60 or above.
2. Creatinine and BUN showed useful classification patterns but did not independently explain all CKD-positive records.
3. Simple AND and OR rules demonstrated a clear sensitivity-specificity trade-off.
4. Logistic Regression achieved 83.30% accuracy, with sensitivity of 82.55% and specificity of 84.07%.
5. GFR was the dominant predictor in the Logistic Regression feature importance analysis.
6. Decision Tree and Random Forest achieved near-perfect results, raising important questions about the structure of the synthetic labels and potential information leakage.
7. Power BI provided an interactive way to communicate the findings and examine different classification groups.

## 10. Conclusion

The most important outcome of this project is not simply the accuracy achieved by the models. It is the process of examining the data, testing simple clinical-marker rules, comparing machine learning approaches, investigating model drivers and recognising the limitations of the results.

The analysis demonstrated how existing healthcare data could be explored to identify patterns that may support earlier screening and more informed healthcare planning.

The next meaningful step would be to evaluate the analytical workflow using real, de-identified hospital data, with appropriate clinical validation and oversight.

**The objective is not to replace clinical judgement. It is to demonstrate how data analytics can help healthcare teams ask better questions, identify patterns and make more informed decisions.**
