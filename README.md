# 🎓 Student Pass/Fail Predictor

A Machine Learning web application built with Streamlit that predicts whether a student will pass or fail based on their daily study hours.

## 📋 Features

- ✅ Interactive web interface with Streamlit
- 🤖 Logistic Regression ML model
- 📊 Real-time predictions with probability scores
- 📈 Interactive visualizations using Plotly
- 🎨 Clean and modern UI with emojis
- 📱 Responsive design
- 🔒 Input validation and error handling

## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit** - Web framework
- **scikit-learn** - Machine Learning
- **Plotly** - Interactive visualizations
- **NumPy & Pandas** - Data manipulation
- **Joblib** - Model serialization

## 📦 Installation

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd student-pass-predictor

# Or simply download and extract the files
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Running the Application Locally

### Step 1: Train the Model

First, you need to train the machine learning model:

```bash
python train_model.py
```

This will:
- Generate 500 synthetic training samples
- Train a Logistic Regression model
- Display model accuracy and metrics
- Save the model as `model.pkl`

**Expected Output:**
```
🚀 Starting model training process...
📊 Generating training data...
✅ Generated 500 training samples
🤖 Training Logistic Regression model...
Model Accuracy: 85-90%
✅ Model saved successfully as 'model.pkl'
```

### Step 2: Run the Streamlit App

```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

If it doesn't open automatically, manually navigate to the URL shown in the terminal.

## 📖 How to Use the App

1. **Adjust the Slider**: Move the slider to select study hours (0-10 hours)
2. **Click Predict**: Press the "🔮 Predict" button
3. **View Results**: 
   - See if the prediction is PASS ✅ or FAIL ❌
   - Check the confidence probability
   - View interactive charts showing probabilities
4. **Explore Visualizations**: 
   - Probability distribution for your input
   - Study hours vs. pass probability curve

## 📁 Project Structure

```
student-pass-predictor/
│
├── train_model.py          # Model training script
├── app.py                  # Streamlit web application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── model.pkl              # Trained model (generated)
└── .gitignore             # Git ignore file (optional)
```

## 🌐 Deployment on Streamlit Cloud

### Prerequisites
- GitHub account
- Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))

### Step-by-Step Deployment

#### 1. Prepare Your Repository

Create a `.gitignore` file to exclude unnecessary files:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/

# Model file (will be generated on cloud)
model.pkl

# IDE
.vscode/
.idea/
*.swp
*.swo
```

#### 2. Push to GitHub

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Student Pass Predictor"

# Add remote repository
git remote add origin <your-github-repo-url>

# Push to GitHub
git push -u origin main
```

#### 3. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository
5. Set the main file path: `app.py`
6. Click "Deploy"

#### 4. Important: Model Training on Cloud

Since `model.pkl` is not in the repository, you need to ensure it's created on deployment.

**Option A: Include model.pkl in repository**
- Remove `model.pkl` from `.gitignore`
- Run `python train_model.py` locally
- Commit and push `model.pkl`

**Option B: Auto-train on startup (Advanced)**
Modify `app.py` to check if model exists and train if needed:

```python
import os

@st.cache_resource
def load_model():
    if not os.path.exists('model.pkl'):
        st.info("Training model for first time...")
        import train_model
        train_model.main()
    
    try:
        model = joblib.load('model.pkl')
        return model
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None
```

#### 5. Access Your Deployed App

Once deployed, you'll get a URL like:
```
https://your-app-name.streamlit.app
```

Share this URL with anyone to use your app!

## 🎯 Model Details

- **Algorithm**: Logistic Regression
- **Training Data**: 500 synthetic samples
- **Features**: Study hours per day (0-10 hours)
- **Target**: Binary classification (Pass=1, Fail=0)
- **Accuracy**: ~85-90% on test data

### How the Model Works

The model learns the relationship between study hours and pass/fail outcomes:
- **Low study hours (0-3)**: Higher probability of failing
- **Medium study hours (3-6)**: Transitional zone
- **High study hours (6-10)**: Higher probability of passing

## 🔧 Troubleshooting

### Model file not found
```
❌ Model file not found! Please run 'train_model.py' first.
```
**Solution**: Run `python train_model.py` before starting the app.

### Module not found errors
```
ModuleNotFoundError: No module named 'streamlit'
```
**Solution**: Install dependencies with `pip install -r requirements.txt`

### Port already in use
```
OSError: [Errno 48] Address already in use
```
**Solution**: Stop other Streamlit apps or use a different port:
```bash
streamlit run app.py --server.port 8502
```

## 🎨 Customization Ideas

- Add more features (attendance, previous grades, etc.)
- Use different ML algorithms (Random Forest, SVM, Neural Networks)
- Add data upload functionality for custom datasets
- Include model comparison features
- Add historical prediction tracking
- Implement user authentication

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

Built with ❤️ using Streamlit and scikit-learn

---

**Happy Learning! 🎓📚**
