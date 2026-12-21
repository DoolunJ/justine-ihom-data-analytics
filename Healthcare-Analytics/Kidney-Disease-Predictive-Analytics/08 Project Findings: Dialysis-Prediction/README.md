# Dialysis Prediction: Predictive Modelling Findings

## 1. Project Overview

Dialysis is a major healthcare intervention for patients whose kidney function has deteriorated to the point where renal replacement therapy is required.

For hospitals, identifying patients who may require dialysis is important for clinical assessment, treatment coordination and resource planning. Predictive analytics offers an opportunity to examine clinical data patterns and investigate whether machine learning can identify records associated with dialysis requirements.

This project investigated the use of Logistic Regression to classify patient records according to whether dialysis was required.

The analysis used a synthetic kidney disease dataset containing 2,304 records.

**Target variable:** `Dialysis_Needed`

## 2. Dialysis Distribution and Class Imbalance

The initial analysis examined the distribution of records according to dialysis classification.

| Classification | Records | Percentage |
|---|---:|---:|
| Dialysis not required | 2,273 | 98.65% |
| Dialysis required | 31 | 1.35% |
| **Total** | **2,304** | **100%** |

Only 31 records were classified as requiring dialysis, representing 1.35% of the dataset.

This indicates a significant class imbalance, with the dialysis-negative group accounting for 98.65% of the records.

### Why class imbalance matters

In an imbalanced dataset, a model can achieve high accuracy simply by predicting the majority class.

For example, a model that classified every record as not requiring dialysis would achieve approximately 98.65% accuracy while failing to identify any dialysis-positive records.

For this reason, accuracy alone would not provide a reliable assessment of the model.

The evaluation therefore considered:

- Accuracy
- Sensitivity
- Specificity
- Precision
- F1-score
- Confusion matrix results

## 3. Predictive Modelling Approach

Logistic Regression was developed to classify records according to dialysis requirement.

### 3.1 Predictor Variables

The model used seven demographic and clinical variables:

| Variable | Description |
|---|---|
| Age | Patient age |
| Creatinine_Level | Blood creatinine measurement |
| BUN | Blood Urea Nitrogen measurement |
| Diabetes | Diabetes status |
| Hypertension | Hypertension status |
| GFR | Glomerular Filtration Rate |
| Urine_Output | Urine output measurement |

The target variable was `Dialysis_Needed`.

### 3.2 Handling Class Imbalance

The Logistic Regression model was configured with:

`class_weight='balanced'`

This adjusted the model's class weights to account for the unequal distribution of dialysis-positive and dialysis-negative records.

The dataset was divided into training and testing subsets using an 80:20 split, with stratification to preserve the class distribution.

| Dataset | Records |
|---|---:|
| Training | 1,843 |
| Testing | 461 |
| **Total** | **2,304** |

The model was trained using the training dataset and evaluated on both the training and test subsets.

## 4. Logistic Regression Model Performance

The model produced the following results:

| Evaluation Metric | Training | Test |
|---|---:|---:|
| Accuracy | 99.84% | 100.00% |
| Sensitivity | 100.00% | 100.00% |
| Specificity | 99.83% | 100.00% |
| Precision | 89.29% | 100.00% |
| F1-score | 94.34% | 100.00% |

### 4.1 Interpretation of the Results

**Accuracy**

The model correctly classified approximately 99.84% of the training records and all 461 test records.

**Sensitivity**

Sensitivity was 100% in both subsets. The model identified all dialysis-positive records in the training and test data.

**Specificity**

Specificity was approximately 99.83% in the training data and 100% in the test data. This indicates that the model correctly classified almost all records that did not require dialysis.

**Precision**

Training precision was 89.29%. Of the 28 records predicted as requiring dialysis in the training subset, 25 were actually dialysis-positive.

Test precision was 100%, meaning all six records predicted as requiring dialysis in the test subset were positive according to the dataset labels.

**F1-score**

The training F1-score was 94.34%, reflecting the balance between precision and sensitivity. The test F1-score was 100%.

## 5. Confusion Matrix Analysis

The confusion matrix provides a more detailed view of the model's classification results.

### 5.1 Training Dataset

| Actual / Predicted | Dialysis | No Dialysis |
|---|---:|---:|
| Dialysis | 25 | 0 |
| No Dialysis | 3 | 1,815 |

The training results showed:

- **25 true positives:** dialysis-positive records correctly identified.
- **1,815 true negatives:** dialysis-negative records correctly identified.
- **3 false positives:** records incorrectly classified as requiring dialysis.
- **0 false negatives:** no dialysis-positive records were missed.

The model identified all dialysis-positive training records, although three dialysis-negative records were incorrectly classified as positive.

### 5.2 Test Dataset

| Actual / Predicted | Dialysis | No Dialysis |
|---|---:|---:|
| Dialysis | 6 | 0 |
| No Dialysis | 0 | 455 |

The test results showed:

- **6 true positives:** dialysis-positive records correctly identified.
- **455 true negatives:** dialysis-negative records correctly identified.
- **0 false positives.**
- **0 false negatives.**

The model correctly classified all 461 test records.

### 5.3 What Do These Results Mean?

The model identified all dialysis-positive records in both subsets without producing false-negative classifications.

This is an encouraging result within the synthetic dataset.

However, the test dataset contained only six dialysis-positive records. The 100% test sensitivity is therefore based on a very small number of positive observations.

It should not be interpreted as evidence that the model would identify every patient requiring dialysis in a real hospital environment.

## 6. Permutation Feature Importance Analysis

Permutation importance was used to examine how much each predictor contributed to the model's classification performance.

The method measures the change in model performance when the values of an individual predictor are randomly shuffled.

The analysis used balanced accuracy as its evaluation measure.

| Predictor | Mean Decrease in Balanced Accuracy |
|---|---:|
| GFR | **0.51** |
| Age | 0.00 |
| BUN | 0.00 |
| Creatinine_Level | 0.00 |
| Diabetes | 0.00 |
| Hypertension | 0.00 |
| Urine_Output | 0.00 |

### Key Finding: GFR Dominated the Model

GFR emerged as the dominant predictor, with a mean decrease in balanced accuracy of approximately 0.51 when its values were shuffled.

The other predictors displayed mean importance values of 0.00 at the precision shown in the dashboard.

This indicates that the model relied heavily on GFR when making dialysis classifications.

The finding highlights the importance of kidney function measurements in the model's predictions. However, it does not establish that the other variables have no clinical importance or that GFR independently determines the need for dialysis.

## 7. Power BI Dashboard and Visualisation

A dedicated Power BI dashboard was developed to communicate the dialysis predictive modelling results.

The dashboard brought together the dataset distribution, model performance, training and test confusion matrices, and permutation feature importance.

### 7.1 Key Performance Indicators

The dashboard included:

| Indicator | Result |
|---|---:|
| Total records | 2,304 |
| CKD cases | 1,172 |
| Non-CKD cases | 1,132 |
| Dialysis cases | 31 |
| Dialysis prevalence | 1.35% |

### 7.2 Model Performance Visualisation

A clustered column chart compared training and test performance across:

- Accuracy
- Sensitivity
- Specificity
- Precision
- F1-score

This allowed the performance of the model to be examined across both datasets.

### 7.3 Confusion Matrix Visualisation

Separate matrix visuals displayed the training and test classification results.

These made it possible to distinguish correctly classified records from false-positive and false-negative classifications.

### 7.4 Feature Importance Visualisation

A horizontal bar chart showed GFR as the dominant predictor, with a mean decrease in balanced accuracy of 0.51.

### Dashboard Value

The dashboard provides a consolidated view of the dialysis model and its classification results. It allows users to examine model performance and understand which predictor had the greatest influence on the model's predictions.

In a real healthcare environment, a similar reporting approach could support the review of predictive outputs, subject to appropriate validation and clinical oversight.

## 8. Healthcare Management Implications

The analysis demonstrates potential applications of predictive analytics in dialysis-related healthcare planning.

**Dialysis capacity planning**

Validated predictive models could help hospitals estimate potential demand for dialysis services and plan dialysis chairs, staffing, equipment and consumables.

**Clinical assessment and coordination**

Predictive outputs could help prioritise records for further clinical review and support coordination between nephrology teams and other care providers.

**Resource allocation**

Understanding the distribution of patients who may require dialysis could support more informed planning of hospital resources.

**Proactive care**

With suitable longitudinal clinical data and validated prediction methods, hospitals could investigate whether patients at risk of deterioration can be identified earlier and assessed before an emergency presentation.

These are potential applications of the analytical approach, not benefits measured directly by this synthetic dataset.

## 9. Limitations and Responsible Implementation

### 9.1 Severe Class Imbalance

Only 31 of the 2,304 records were dialysis-positive.

Although class weighting was used, the small number of positive records limits the strength of conclusions that can be drawn from the model's performance.

### 9.2 Small Test Positive Group

Only six dialysis-positive records were present in the test subset.

A 100% sensitivity result based on six positive observations is not sufficient to establish reliable performance across a wider patient population.

### 9.3 Synthetic Data

The dataset contains simulated patient profiles rather than actual hospital records.

Synthetic data may contain simpler and more consistent relationships than real-world electronic health records.

The model's performance cannot therefore be assumed to transfer directly to a live clinical environment.

### 9.4 GFR and Target Classification

GFR emerged as the dominant predictor. Since GFR is closely related to kidney disease severity and may be associated with the way dialysis labels were constructed, this relationship requires further investigation.

The high importance of GFR may partly reflect the structure of the synthetic dataset. It does not establish that the model has learned a generalisable clinical relationship.

### 9.5 Clinical Validation

Before practical implementation, the model would require:

- Evaluation using suitable real, de-identified hospital data.
- Testing on a substantially larger number of dialysis-positive records.
- Assessment across different patient populations and hospital settings.
- Clinical review of false-positive and false-negative predictions.
- Ongoing performance monitoring.

The model should be treated as a demonstration of clinical decision-support analytics, not an autonomous diagnostic instrument.

## 10. Overall Findings and Conclusion

The dialysis prediction analysis produced several important findings:

1. Dialysis-positive records represented 1.35% of the dataset, demonstrating a substantial class imbalance.
2. Logistic Regression was developed using seven demographic and clinical predictor variables.
3. Class weighting was applied to account for the unequal distribution of dialysis-positive and dialysis-negative records.
4. The model achieved 99.84% training accuracy and 100% test accuracy.
5. Sensitivity was 100% in both subsets, with no false-negative classifications.
6. The training confusion matrix recorded three false positives, while the test confusion matrix recorded no false positives or false negatives.
7. GFR emerged as the dominant predictor, with a mean decrease in balanced accuracy of 0.51.
8. Power BI provided an interactive way to communicate the model's performance, classification results and feature importance.

The most important consideration is that these results were obtained from synthetic data, with only six dialysis-positive records in the test subset.

The next step would be to evaluate the model using a larger and more representative collection of real, de-identified clinical records.

**The objective is not to predict dialysis with certainty or replace clinical judgement. It is to demonstrate how healthcare data can be analysed to identify patterns, investigate risk and support more informed clinical and operational decisions.**
