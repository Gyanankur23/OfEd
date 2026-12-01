# Project Notes

## Status
- [x] Create folder structure (data/, notes/)
- [x] Create exploration notebook
- [x] Choose dataset
- [x] Download/copy dataset to data/ folder
- [x] Identify target column
- [x] Load and explore data
- [x] Split train/test (80/20)
- [x] Define metric
- [x] Build baseline model
- [x] Build initial model (Decision Tree)
- [x] Evaluate model
- [x] Verify AI explanation
- [x] Compare models with cross-validation
- [x] Analyze feature importance
- [x] Analyze wrong predictions
- [ ] Improve model

## Dataset Ideas
Choose a dataset with:
- A few hundred to a few thousand rows
- One clear column to predict

Popular free datasets:
- **Kaggle datasets**: https://www.kaggle.com/datasets
- **UCI Machine Learning Repository**: https://archive.ics.uci.edu/ml/
- **Scikit-learn built-in datasets**: Small, easy to use

Example datasets to consider:
- Iris dataset (classification)
- Titanic (classification - survival prediction)
- Boston Housing (regression - house prices)
- Diabetes dataset (regression)
- Wine quality (classification)

## Dataset Selection
- **Name**: Iris
- **Source**: https://archive.ics.uci.edu/ml/datasets/Iris
- **Rows**: 150
- **Target Column**: class (Iris Setosa, Iris Versicolour, or Iris Virginica)
- **Prediction Type**: Classification
- **Missing Values**: None
- **Features**: 4 (sepal length, sepal width, petal length, petal width in cm)

## Train/Test Split
- **Train size**: 120 rows (80%)
- **Test size**: 30 rows (20%)
- **Stratified**: Yes (maintains class distribution)
- **Random state**: 42 (for reproducibility)

## Metric
- **Primary metric**: Accuracy (percentage of correct predictions)
- **Baseline accuracy**: 33.33% (all 3 classes are equally common at 50 each)
- **Goal**: Beat the baseline to build a useful model

## Baseline Model
- **Strategy**: Always predict the most common class from training data
- **Baseline score on test data**: 33.33%
- **Implementation**: Dummy classifier that always predicts the majority class
- **Note**: Any useful model must achieve >33.33% accuracy

## First Model: Decision Tree
- **Model type**: Decision Tree Classifier
- **Features used**: sepal_length, sepal_width, petal_length, petal_width
- **Score on test data**: 93.33%
- **Comparison**: 60 percentage points more accurate than baseline
- **Result**: Successfully beats the baseline by a large margin

## AI Explanation Verification
- **What we verified**: Checked typical AI explanations against our actual numbers and what we did
- **Finding**: Most AI claims (80%) went beyond what we could verify from our experiment
- **Key issue**: AI often claims models "learned patterns" or "discovered important features" without evidence
- **Lesson**: Be skeptical of explanations that go beyond your actual measurements and results

## Model Comparison (5-fold Cross-Validation)
- **Decision Tree**: 95.33% mean accuracy (±3.40%)
- **Logistic Regression**: 97.33% mean accuracy (±2.49%)
- **Winner**: Logistic Regression by 2.00 percentage points
- **Note**: Logistic Regression is more consistent (lower std deviation)

## Feature Importance (Decision Tree)
- **petal_length**: 56.41%
- **petal_width**: 42.26%
- **sepal_length**: 1.33%
- **sepal_width**: 0.00%
- **Key insight**: Petal measurements dominate (98.67% combined importance)

## Wrong Predictions Analysis
- **Total wrong predictions collected**: 10 (from 10-fold CV)
- **Common pattern**: All confusions are between versicolor and virginica
- **No setosa errors**: Setosa is always correctly classified
- **Overlap region**: Errors occur where petal measurements overlap (4.5-5.8 cm length, 1.4-1.8 cm width)
- **Conclusion**: Model struggles with boundary cases between the two similar species
