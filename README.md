# Iris Classification with Machine Learning

A machine learning project for classifying iris flower species using decision trees and logistic regression.

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/downloads/release/python-3100/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.2-orange)](https://scikit-learn.org/)
[![pandas](https://img.shields.io/badge/pandas-2.0.3-green)](https://pandas.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

This project implements and compares machine learning models to classify iris flowers into three species (Iris-setosa, Iris-versicolor, Iris-virginica) based on four morphological measurements: sepal length, sepal width, petal length, and petal width.

## Project Structure

```
ofed/
├── data/
│   └── iris.csv              # Iris dataset
├── notebooks/
│   └── exploration.ipynb     # Main analysis notebook
├── src/
│   └── demo_app.py          # Interactive Streamlit demo
├── notes/
│   ├── final_report.md      # Project report
│   ├── project_notes.md     # Detailed project notes
│   └── wrong_predictions_analysis.md  # Error analysis
├── README.md                # This file
└── DEMO_INSTRUCTIONS.md     # Demo recording guide
```

## Dataset

- **Source**: UCI Machine Learning Repository
- **Samples**: 150 iris flowers (50 per species)
- **Features**: 4 numerical measurements (sepal length, sepal width, petal length, petal width)
- **Target**: Species classification (3 classes)
- **Link**: https://archive.ics.uci.edu/ml/datasets/Iris

## Models

### Baseline
- Strategy: Always predict the most common class
- Accuracy: 33.33% (random guessing baseline)

### Decision Tree Classifier
- Mean Accuracy (5-fold CV): 95.33%
- Standard Deviation: 3.40%
- Test Accuracy: 93.33%

### Logistic Regression
- Mean Accuracy (5-fold CV): 97.33%
- Standard Deviation: 2.49%

## Results

| Model               | Mean Accuracy | Std Deviation | Test Accuracy |
|---------------------|--------------|---------------|---------------|
| Baseline            | -            | -             | 33.33%        |
| Decision Tree       | 95.33%       | 3.40%         | 93.33%        |
| Logistic Regression | 97.33%       | 2.49%         | -             |

### Feature Importance (Decision Tree)

| Feature       | Importance |
|---------------|------------|
| Petal length  | 56.41%     |
| Petal width   | 42.26%     |
| Sepal length  | 1.33%      |
| Sepal width   | 0.00%      |

Petal measurements account for 98.67% of the decision tree's decision-making process.

### Error Analysis

All wrong predictions occur in the overlapping region between Iris-versicolor and Iris-virginica:
- Petal length: 4.5-5.8 cm
- Petal width: 1.4-1.8 cm

No errors involve Iris-setosa, which is clearly separable by petal measurements.

## Installation

### Requirements
- Python 3.10+
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn
- streamlit (for demo)

### Setup

```bash
# Clone the repository
git clone https://github.com/Gyanankur23/OfEd.git
cd OfEd

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run Analysis

Open the Jupyter notebook:

```bash
jupyter notebook notebooks/exploration.ipynb
```

### Run Interactive Demo

```bash
streamlit run src/demo_app.py
```

The demo will open at http://localhost:8501

## Methodology

1. **Data Preparation**: 80/20 train-test split with stratified sampling
2. **Baseline Model**: Majority class classifier
3. **Model Training**: Decision Tree and Logistic Regression
4. **Evaluation**: 5-fold cross-validation for robust performance estimation
5. **Analysis**: Feature importance and wrong prediction analysis

## Key Findings

- Logistic regression slightly outperforms decision tree with better consistency
- Petal measurements are far more important than sepal measurements
- Model errors concentrate in the overlapping region between versicolor and virginica
- The overlapping region represents the fundamental limit of what can be achieved with these four features

## Contributing

This is a personal learning project. Suggestions and improvements are welcome.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- UCI Machine Learning Repository for the Iris dataset
- scikit-learn for machine learning tools
- Streamlit for the demo interface
