# 🚀 Deploy to Streamlit Cloud - Step by Step

## 📋 Prerequisites
- GitHub account (free)
- Streamlit Cloud account (free at share.streamlit.io)

## 🔧 Step 1: Prepare Files for Deployment

Your files are ready! Here's what we have:
- ✅ `app.py` - Main Streamlit application
- ✅ `train_model.py` - Model training script
- ✅ `requirements.txt` - Dependencies
- ✅ `model.pkl` - Trained model (will be created)
- ✅ `README.md` - Documentation

## 📤 Step 2: Push to GitHub

### Option A: Using GitHub Desktop (Easiest)
1. Download GitHub Desktop from https://desktop.github.com/
2. Sign in with your GitHub account
3. Click "Create a New Repository on your hard drive"
4. Name it: `student-pass-predictor`
5. Choose this folder as the location
6. Click "Create Repository"
7. Click "Publish repository" to GitHub

### Option B: Using Command Line
```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Student Pass Predictor ML App"

# Create repository on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/student-pass-predictor.git
git branch -M main
git push -u origin main
```

## 🌐 Step 3: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**
   - Visit: https://share.streamlit.io
   - Click "Sign up" or "Sign in"
   - Use your GitHub account

2. **Create New App**
   - Click "New app" button
   - Select "From existing repo"

3. **Configure Deployment**
   - **Repository:** Select your `student-pass-predictor` repo
   - **Branch:** main
   - **Main file path:** `app.py`
   - **App URL:** Choose a custom name (optional)

4. **Deploy**
   - Click "Deploy!"
   - Wait 2-3 minutes for deployment

## ⚠️ Important: Model File Handling

Since `model.pkl` might not be in your GitHub repo, the app will need to train the model on first run. The app is already configured to handle this automatically.

## 🎯 Step 4: Access Your Deployed App

Once deployed, you'll get a URL like:
```
https://your-app-name.streamlit.app
```

Share this URL with anyone to use your app!

## 🔧 Troubleshooting

### Issue: "Model file not found"
**Solution:** The app will automatically train the model on first deployment.

### Issue: "Requirements installation failed"
**Solution:** Check that `requirements.txt` contains only these packages:
```
streamlit
scikit-learn
numpy
pandas
joblib
plotly
```

### Issue: "App won't start"
**Solution:** Check the logs in Streamlit Cloud dashboard for specific errors.

## 🎉 Success!

Your app is now live and accessible worldwide! 🌍

**Next Steps:**
- Share your app URL with friends
- Monitor usage in Streamlit Cloud dashboard
- Update code by pushing to GitHub (auto-deploys)

---

**Need help? The app is ready for deployment!**