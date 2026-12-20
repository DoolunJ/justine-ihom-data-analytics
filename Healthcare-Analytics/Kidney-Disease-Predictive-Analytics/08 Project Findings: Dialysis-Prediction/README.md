# Dialysis Predictive Modelling

# Dialysis Prediction: Predictive Modelling Findings

## 1. Project Overview

Dialysis is a major healthcare intervention for patients whose kidney function has deteriorated to the point where renal replacement therapy is required.

For hospitals, identifying patients who may require dialysis is important for clinical assessment, treatment coordination and resource planning. Late identification can contribute to emergency presentations and make it more difficult to organise planned care.

This project investigated whether machine learning could identify records classified as requiring dialysis using available clinical and demographic variables.

A Logistic Regression model was developed to examine the relationship between patient characteristics, kidney function indicators and the dialysis classification.

The analysis was conducted using a synthetic kidney disease dataset containing 2,304 records.

**Target variable:** `Dialysis_Needed`

## 2. Dialysis Distribution and Class Imbalance

The first stage examined the distribution of records according to dialysis classification.

| Classification | Records | Percentage |
|---|---:|---:|
| Dialysis not required | 2,273 | 98.65% |
| Dialysis required | 31 | 1.35% |
| **Total** | **2,304** | **100%** |

Only 31 records were classified as requiring dialysis.

This represents a significant class imbalance, with the dialysis-negative group accounting for approximately 98.65% of the dataset.

### Why class imbalance matters

In an imbalanced dataset, a model can achieve high overall accuracy simply by predicting the majority class.

For example, a model that classified every record as not requiring dialysis would achieve approximately 98.65% accuracy while failing to identify any dialysis-positive records.

For this reason, accuracy alone would not provide a reliable assessment of the model.

The evaluation therefore considered:

- Sensitivity
- Specificity
- Precision
- F1-score
- Confusion matrix results

## 3. Predictive Modelling Approach

Logistic Regression was selected to develop the dialysis classification model.

### 3.1 Predictor Variables

The model used seven predictor variables:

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

The model was trained on the training dataset and evaluated on both the training and test subsets.

## 4. Model Performance

The Logistic Regression model produced the following reported results:

| Evaluation Metric | Training | Test |
|---|---:|---:|
| Accuracy | 99.84% | 100% |
| Sensitivity | 100% | 100% |
| Specificity | 99.83% | 100% |
| Precision | 89.29% | 100% |
| F1-score | 94.34% | 100% |

### 4.1 Interpretation of the Results

**Accuracy**

The model correctly classified approximately 99.84% of the training records and all 461 test records.

**Sensitivity**

Sensitivity was 100% in both subsets. The model identified all dialysis-positive records in the training and test data.

**Specificity**

Specificity was approximately 99.83% in the training data and 100% in the test data. This indicates that the model correctly classified almost all records that did not require dialysis.

**Precision**

Training precision was approximately 89.29%. This means that some training records predicted as dialysis-positive were actually dialysis-negative.

Test precision was 100%, meaning all records predicted as dialysis-positive in the test subset were positive according to the dataset labels.

**F1-score**

The training F1-score was approximately 94.34%, reflecting the balance between precision and sensitivity. The test F1-score was 100%.

## 5. Confusion Matrix Analysis

The confusion matrix provides a more detailed view of the model's classification results.

### 5.1 Training Dataset

| Actual / Predicted | No Dialysis | Dialysis |
|---|---:|---:|
| No Dialysis | 1,815 | 3 |
| Dialysis | 0 | 25 |

The model correctly identified all 25 dialysis-positive training records.

It also correctly classified 1,815 dialysis-negative records, while three negative records were incorrectly classified as requiring dialysis.

There were no false-negative classifications in the training results.

### 5.2 Test Dataset

| Actual / Predicted | No Dialysis | Dialysis |
|---|---:|---:|
| No Dialysis | 455 | 0 |
| Dialysis | 0 | 6 |

The test confusion matrix showed:

- 455 true negatives.
- 6 true positives.
- 0 false positives.
- 0 false negatives.

The model correctly classified all 461 test records.

### 5.3 What Do These Results Mean?

The model identified all dialysis-positive records in both subsets without producing false-negative classifications.

This is an encouraging result within the synthetic dataset.

However, the test dataset contained only six dialysis-positive records. Therefore, the 100% test sensitivity is based on a very small number of positive observations.

It should not be interpreted as evidence that the model would identify every patient requiring dialysis in a real hospital.

## 6. Feature Importance Analysis

Permutation importance was used to examine the contribution of the predictor variables to model performance.

The method evaluates how model performance changes when the values of an individual predictor are randomly shuffled.

GFR emerged as the dominant predictor in the dialysis model.

This finding highlights the importance of kidney function measurements in the model's classification of dialysis requirement.

The feature importance analysis should be interpreted as an assessment of the model's dependence on the available variables. It does not establish that a particular variable independently causes a patient to require dialysis.

## 7. Power BI Analysis and Visualisation

The dialysis predictive modelling results were integrated into a dedicated Power BI dashboard.

The dashboard was designed to communicate model performance and allow users to examine the classification results interactively.

### Key dashboard indicators

- Total records.
- Dialysis-positive records.
- Dialysis-negative records.
- Dialysis classification rate.
- Training and test performance.
- True positives.
- True negatives.
- False positives.
- False negatives.
- Model evaluation metrics.
- Feature importance.

### Dashboard Value

The confusion matrix provides a direct view of correct and incorrect classifications, while the performance indicators summarise how the model performed across the training and test subsets.

In a hospital environment, a similar reporting approach could help clinical and management teams review predictive outputs, examine high-risk classifications and understand model performance.

Such a system would require clinical validation and appropriate oversight before operational use.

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

Synthetic data may have simpler and more consistent relationships than real-world electronic health records.

The model's performance cannot therefore be assumed to transfer directly to a live clinical environment.

### 9.4 Clinical Interpretation

The model identifies patterns associated with the dialysis labels in the dataset. It does not independently determine whether dialysis is clinically indicated.

Dialysis decisions involve clinical assessment and multiple considerations beyond a predictive classification.

### 9.5 Validation Requirements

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
6. The test confusion matrix recorded 455 true negatives and six true positives, with no false positives or false negatives.
7. GFR emerged as the dominant predictor in the permutation importance analysis.
8. The findings demonstrate the potential of predictive analytics for exploring dialysis classification and supporting healthcare planning.

The most important consideration is that these results were obtained from synthetic data, with only six dialysis-positive records in the test subset.

The next step would be to evaluate the model using a larger and more representative collection of real, de-identified clinical records.

**The objective is not to predict dialysis with certainty or replace clinical judgement. It is to demonstrate how healthcare data can be analysed to identify patterns, investigate risk and support more informed clinical and operational decisions.**
