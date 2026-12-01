# Wrong Predictions Analysis

## Model Comparison (5-fold Cross-Validation)

### Decision Tree
- Mean accuracy: 95.33%
- Std deviation: 3.40%
- Individual scores: [96.67%, 96.67%, 90.00%, 93.33%, 100.00%]

### Logistic Regression
- Mean accuracy: 97.33%
- Std deviation: 2.49%
- Individual scores: [96.67%, 100.00%, 93.33%, 96.67%, 100.00%]

### Comparison
- Logistic Regression performs slightly better (2.00 percentage points higher mean accuracy)
- Logistic Regression has lower standard deviation (more consistent)

## Feature Importance (Decision Tree)

| Feature       | Importance |
|---------------|------------|
| petal_length  | 56.41%     |
| petal_width   | 42.26%     |
| sepal_length  | 1.33%      |
| sepal_width   | 0.00%      |

**Key finding:** Petal measurements (length and width) account for 98.67% of the decision tree's feature importance. Sepal measurements contribute almost nothing.

## 10 Wrong Predictions Analysis

Collected from 10-fold cross-validation with Decision Tree:

| Sepal Length | Sepal Width | Petal Length | Petal Width | Actual            | Predicted         |
|--------------|-------------|--------------|------------|-------------------|-------------------|
| 6.0          | 3.0         | 4.8          | 1.8        | Iris-virginica    | Iris-versicolor   |
| 4.9          | 2.5         | 4.5          | 1.7        | Iris-virginica    | Iris-versicolor   |
| 5.9          | 3.2         | 4.8          | 1.8        | Iris-versicolor   | Iris-virginica    |
| 6.3          | 2.8         | 5.1          | 1.5        | Iris-virginica    | Iris-versicolor   |
| 6.3          | 2.5         | 4.9          | 1.5        | Iris-versicolor   | Iris-virginica    |
| 6.0          | 2.7         | 5.1          | 1.6        | Iris-versicolor   | Iris-virginica    |
| 7.2          | 3.0         | 5.8          | 1.6        | Iris-virginica    | Iris-versicolor   |
| 6.7          | 3.0         | 5.0          | 1.7        | Iris-versicolor   | Iris-virginica    |
| 6.0          | 2.2         | 5.0          | 1.5        | Iris-virginica    | Iris-versicolor   |
| 6.1          | 2.6         | 5.6          | 1.4        | Iris-virginica    | Iris-versicolor   |

## What the Wrong Predictions Have in Common

1. **Always between versicolor and virginica**: All 10 wrong predictions are confusions between Iris-versicolor and Iris-virginica. None involve Iris-setosa.

2. **Overlapping petal measurements**: The petal length ranges from 4.5 to 5.8 cm, and petal width ranges from 1.4 to 1.8 cm. This is the overlapping region where versicolor and virginica are hard to distinguish.

3. **No setosa confusion**: Iris-setosa is always correctly classified (its petal length is typically < 2.0 cm, which is clearly separable).

4. **Feature importance explains the errors**: Since petal length and width are the most important features (98.67% combined), errors occur precisely in the region where these features overlap between species.

5. **Boundary cases**: These are the "boundary cases" - flowers that have measurements intermediate between the two species, making them difficult to classify even for the model.

## Conclusion

The model struggles most with distinguishing between versicolor and virginica in the overlapping region of their petal measurements. This is expected given that these two species are known to be harder to separate than setosa from the others.
