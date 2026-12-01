import streamlit as st
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
import os

# Page config
st.set_page_config(page_title="Iris Classification Demo")

st.title("Iris Flower Classification")
st.write("Enter the flower measurements below to predict the species.")

# Load data and train model
@st.cache_resource
def load_model():
    # Load the dataset
    column_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'class']
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'iris.csv')
    df = pd.read_csv(data_path, names=column_names)

    # Train model on full dataset
    feature_cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    X = df[feature_cols]
    y = df['class']

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)

    return model, df

model, df = load_model()

# Input fields
st.header("Flower Measurements")

col1, col2 = st.columns(2)

with col1:
    sepal_length = st.slider("Sepal Length (cm)", 4.0, 8.0, 5.4, 0.1)
    sepal_width = st.slider("Sepal Width (cm)", 2.0, 4.5, 3.0, 0.1)

with col2:
    petal_length = st.slider("Petal Length (cm)", 1.0, 7.0, 4.0, 0.1)
    petal_width = st.slider("Petal Width (cm)", 0.1, 2.5, 1.3, 0.1)

# Predict button
if st.button("Predict Species", type="primary"):
    # Create input dataframe
    input_data = pd.DataFrame({
        'sepal_length': [sepal_length],
        'sepal_width': [sepal_width],
        'petal_length': [petal_length],
        'petal_width': [petal_width]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    # Display result
    st.success(f"**Predicted Species:** {prediction}")

    # Show probabilities
    st.subheader("Prediction Confidence")
    classes = model.classes_
    prob_df = pd.DataFrame({
        'Species': classes,
        'Probability': probabilities
    }).sort_values('Probability', ascending=False)

    st.bar_chart(prob_df.set_index('Species'))

    # Show feature importance
    st.subheader("Feature Importance")
    feature_importance = pd.DataFrame({
        'Feature': ['Sepal Length', 'Sepal Width', 'Petal Length', 'Petal Width'],
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=False)

    st.bar_chart(feature_importance.set_index('Feature'))

# Show dataset info
with st.expander("About the Dataset"):
    st.write(f"""
    - **Total samples:** {len(df)}
    - **Features:** 4 (sepal length, sepal width, petal length, petal width)
    - **Species:** 3 (Iris-setosa, Iris-versicolor, Iris-virginica)
    - **Model:** Decision Tree Classifier
    - **Training accuracy:** {model.score(df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']], df['class']):.2%}
    """)
