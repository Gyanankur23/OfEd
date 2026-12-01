# Demo Instructions

## How to Run the Demo

1. Open your terminal/command prompt
2. Navigate to the project directory:
   ```
   cd C:\Users\Gyanankur Baruah\ofed
   ```
3. Run the Streamlit app:
   ```
   streamlit run demo_app.py
   ```
4. The app will open in your browser at http://localhost:8501

## Screen Recording Tips

### Before Recording:
- Close unnecessary browser tabs
- Clear your browser cache if needed
- Set your screen resolution to 1920x1080 for best quality
- Test the app once to make sure it works smoothly

### During Recording:
1. **Introduction (5-10 seconds)**
   - Show the full app interface
   - Explain what the app does briefly

2. **Demo the Prediction (20-30 seconds)**
   - Adjust the sliders for different flower measurements
   - Try a few examples:
     - Small petals → should predict Iris-setosa
     - Medium petals → should predict Iris-versicolor
     - Large petals → should predict Iris-virginica
   - Click "Predict Species" button
   - Show the result and confidence bars

3. **Show Feature Importance (10 seconds)**
   - Scroll down to show the feature importance chart
   - Explain that petal measurements are most important

4. **Conclusion (5 seconds)**
   - Wrap up by showing the model accuracy from the "About the Dataset" section

### Test Values to Use:
- **Iris-setosa example:** Sepal Length: 5.0, Sepal Width: 3.5, Petal Length: 1.4, Petal Width: 0.2
- **Iris-versicolor example:** Sepal Length: 6.0, Sepal Width: 2.8, Petal Length: 4.8, Petal Width: 1.6
- **Iris-virginica example:** Sepal Length: 6.5, Sepal Width: 3.0, Petal Length: 5.5, Petal Width: 1.8

### Recording Tools:
- **Windows:** Use Xbox Game Bar (Win + G) or OBS Studio
- **Mac:** Use QuickTime Player (Cmd + Space, type "QuickTime")
- **Browser extensions:** Loom, Screencastify

### Tips:
- Speak clearly and at a moderate pace
- Keep mouse movements smooth
- Don't rush the slider adjustments
- Make sure the prediction button click is visible
