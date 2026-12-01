# AI Explanation Verification

## What We Did and Our Numbers:
- Dataset: Iris (150 rows, 4 features: sepal_length, sepal_width, petal_length, petal_width)
- Target: class (3 species: setosa, versicolor, virginica)
- Train/test split: 80/20 (120 train, 30 test), stratified
- Baseline: Always predict most common class = 33.33% accuracy on test
- Model: Decision Tree Classifier (default parameters, random_state=42)
- Result: 93.33% accuracy on test
- Improvement: 60 percentage points better than baseline

## AI Explanation (Typical Response):
"The decision tree achieved 93.33% accuracy because it learned the underlying patterns in the iris flower measurements. The tree discovered that petal length and petal width are the most important features for distinguishing between the three iris species. By recursively splitting the data based on these measurements, the model can correctly classify most flowers. The tree was able to achieve such high accuracy because the iris dataset is relatively clean and the classes are well-separated in the feature space. This demonstrates that decision trees are effective for classification tasks with structured numerical data."

## Verification of Each Sentence:

**Sentence 1:** "The decision tree achieved 93.33% accuracy because it learned the underlying patterns in the iris flower measurements."
- [❌ NOT MATCHING] - We cannot verify "because it learned the underlying patterns" - this is speculation. We only know the accuracy was 93.33%, not WHY it achieved that score.

**Sentence 2:** "The tree discovered that petal length and petal width are the most important features for distinguishing between the three iris species."
- [❌ NOT MATCHING] - We did not check feature importance. We only trained the model and got 93.33% accuracy. We did not examine which features were most important.

**Sentence 3:** "By recursively splitting the data based on these measurements, the model can correctly classify most flowers."
- [✅ MATCHING] - This describes how decision trees work (recursive splitting), and "correctly classify most flowers" matches our 93.33% accuracy (28 out of 30 flowers).

**Sentence 4:** "The tree was able to achieve such high accuracy because the iris dataset is relatively clean and the classes are well-separated in the feature space."
- [❌ NOT MATCHING] - We did not verify that the dataset is "clean" or that classes are "well-separated." We only know the accuracy score, not the reasons for it.

**Sentence 5:** "This demonstrates that decision trees are effective for classification tasks with structured numerical data."
- [❌ NOT MATCHING] - One result on one dataset does not demonstrate general effectiveness. This is an overgeneralization we cannot support from our single experiment.

## Summary:
- **Matching sentences:** 1 out of 5 (20%)
- **Not matching sentences:** 4 out of 5 (80%)

The AI explanation made many claims that go beyond what we can verify from our actual experiment and numbers.
