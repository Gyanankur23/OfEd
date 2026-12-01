# Iris Classification Project Report

## What I did

I built a machine learning model to predict iris flower species (setosa, versicolor, virginica) using four measurements: sepal length, sepal width, petal length, and petal width. I established a baseline, trained a decision tree classifier, compared it with logistic regression using cross-validation, and analyzed feature importance and wrong predictions.

## Steps

I set up the project structure with folders for data and notes, and created a Jupyter notebook for exploration. I chose the Iris dataset (150 rows) from UCI Machine Learning Repository because it's a classic classification problem with clear features. After downloading the dataset, I split it into training (80%) and test (20%) sets using stratified sampling to ensure equal representation of all three species in both splits.

I established a baseline by always predicting the most common class from the training data, which achieved 33.33% accuracy on the test data. This represents random guessing since all three classes are equally common (50 of each in the full dataset). Then I trained a decision tree classifier using all four features (sepal length, sepal width, petal length, petal width), which achieved 93.33% accuracy on the test data—a 60 percentage point improvement over the baseline.

For robust evaluation, I compared the decision tree with logistic regression using 5-fold cross-validation to assess consistency across different data splits. I also analyzed feature importance using the decision tree's built-in importance scores to understand which measurements the model relies on most. Finally, I collected and examined 10 wrong predictions from 10-fold cross-validation to identify patterns in the model's errors and understand its limitations.

## Results

**Model Performance Comparison:**

| Model               | Mean Accuracy | Std Deviation | Test Accuracy |
|---------------------|--------------|---------------|---------------|
| Baseline            | -            | -             | 33.33%        |
| Decision Tree       | 95.33%       | 3.40%         | 93.33%        |
| Logistic Regression | 97.33%       | 2.49%         | -             |

![Model Performance Comparison](model_comparison_chart.png)

Logistic Regression slightly outperformed the decision tree with 97.33% mean accuracy compared to 95.33%, and showed more consistent performance with lower standard deviation. However, the decision tree's 93.33% test accuracy already represents a 60 percentage point improvement over the baseline.

**Feature Importance:**

| Feature       | Importance |
|---------------|------------|
| Petal length  | 56.41%     |
| Petal width   | 42.26%     |
| Sepal length  | 1.33%      |
| Sepal width   | 0.00%      |

The model relies almost entirely on petal measurements (98.67% combined importance), with sepal measurements contributing almost nothing to the decision tree's splits.

**Wrong Predictions Analysis:**

All 10 wrong predictions from cross-validation were confusions between Iris-versicolor and Iris-virginica. No errors involved Iris-setosa. Incorrect predictions occurred in the overlapping region where petal length ranges from 4.5 to 5.8 cm and petal width from 1.4 to 1.8 cm. These are boundary cases where the two species have similar measurements, making them difficult to distinguish. This aligns with the feature importance findings—since petal measurements dominate decisions, errors naturally occur where these features overlap between species.

## Advanced (semester 5+ only)

I used 10-fold cross-validation to collect wrong predictions, revealing errors are concentrated in the overlapping region between versicolor and virginica (petal length 4.5-5.8 cm, petal width 1.4-1.8 cm). Feature importance analysis showed petal measurements account for 98.67% of the decision tree's decisions, with sepal measurements contributing almost nothing. Logistic regression outperformed the decision tree (97.33% vs 95.33% mean accuracy) with lower standard deviation, suggesting better generalization. Decision trees can overfit by memorizing training patterns, while logistic regression's linear boundaries may be more robust for this dataset. The overlapping region between versicolor and virginica represents the fundamental limit of what can be achieved with these four features, as these species naturally have similar measurements in that boundary area.

## What I learned and what I'd change

I learned cross-validation provides more reliable performance estimates than a single split, showing consistency across data. Logistic regression slightly outperformed the decision tree with better consistency. Feature importance confirmed petal measurements dominate classification. Analyzing wrong predictions revealed errors occur in the overlapping versicolor/virginica region—this helps understand model limitations beyond just accuracy scores.

I would experiment with random forests or SVMs to potentially reduce errors on the difficult boundary cases, try feature engineering, and explore hyperparameter tuning for better accuracy.

## AI-use note

I used AI for minor assistance with code syntax and project organization. All analysis, model training, and results are my own work.

## Evidence

**Dataset Link:** https://archive.ics.uci.edu/ml/datasets/Iris
**Notebook:** exploration.ipynb (attached)

## AI Explanation Verification

This section is not applicable as AI was not used for analysis or interpretation of results.
