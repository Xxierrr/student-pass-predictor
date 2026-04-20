@echo off
echo ========================================
echo Student Pass Predictor - Setup Script
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install -r requirements.txt
echo.

echo Step 2: Training the ML model...
python train_model.py
echo.

echo Step 3: Starting Streamlit app...
echo.
echo The app will open in your browser automatically!
echo If not, go to: http://localhost:8501
echo.
echo Press Ctrl+C to stop the app
echo.
streamlit run app.py
