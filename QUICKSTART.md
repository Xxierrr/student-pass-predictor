# 🚀 Quick Start Guide - Run on Streamlit

## Option 1: Automatic Setup (Easiest - Windows)

Just double-click the `setup_and_run.bat` file!

This will automatically:
1. Install all dependencies
2. Train the model
3. Start the Streamlit app

---

## Option 2: Manual Setup (All Platforms)

### Step 1: Install Dependencies

Open your terminal/command prompt in this folder and run:

```bash
pip install -r requirements.txt
```

**What this does:** Installs Streamlit, scikit-learn, and other required packages.

---

### Step 2: Train the Model

```bash
python train_model.py
```

**What this does:** 
- Generates training data
- Trains the ML model
- Saves it as `model.pkl`

**Expected output:**
```
🚀 Starting model training process...
📊 Generating training data...
✅ Generated 500 training samples
🤖 Training Logistic Regression model...
Model Accuracy: 85-90%
✅ Model saved successfully as 'model.pkl'
```

---

### Step 3: Run the Streamlit App

```bash
streamlit run app.py
```

**What this does:** Starts the web application

**Expected output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

The app will automatically open in your default browser!

---

## 🎯 Using the App

1. **Adjust the slider** to select study hours (0-10)
2. **Click "Predict"** button
3. **View the results:**
   - Pass/Fail prediction
   - Confidence probability
   - Interactive charts

---

## 🛑 Stopping the App

Press `Ctrl + C` in the terminal to stop the Streamlit server.

---

## ❓ Troubleshooting

### Problem: "pip is not recognized"
**Solution:** Make sure Python is installed and added to PATH.

### Problem: "streamlit: command not found"
**Solution:** Try:
```bash
python -m streamlit run app.py
```

### Problem: "Model file not found"
**Solution:** Run `python train_model.py` first before starting the app.

### Problem: Port already in use
**Solution:** Use a different port:
```bash
streamlit run app.py --server.port 8502
```

---

## 🌐 Accessing from Other Devices

If you want to access the app from another device on your network:

1. Look for the "Network URL" in the terminal output
2. Use that URL from any device on the same network
3. Example: `http://192.168.1.100:8501`

---

## 📱 Deploy Online (Streamlit Cloud)

Want to share your app with the world?

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Deploy!

See README.md for detailed deployment instructions.

---

**Need help? Check README.md for more details!**
