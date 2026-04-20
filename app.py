"""
Student Pass/Fail Predictor - Streamlit Web Application
This app predicts whether a student will pass or fail based on study hours.
"""

import streamlit as st
import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Page configuration
st.set_page_config(
    page_title="Student Pass Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_resource
def load_model():
    """
    Load the trained model from disk.
    Uses Streamlit's caching to avoid reloading on every interaction.
    
    Returns:
        model: Loaded ML model or None if loading fails
    """
    try:
        model = joblib.load('model.pkl')
        return model
    except FileNotFoundError:
        st.error("❌ Model file not found! Please run 'train_model.py' first.")
        return None
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        return None


def predict_pass_fail(model, study_hours):
    """
    Make prediction using the trained model.
    
    Args:
        model: Trained ML model
        study_hours (float): Number of study hours
        
    Returns:
        tuple: (prediction, probability)
    """
    # Prepare input data
    input_data = np.array([[study_hours]])
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]
    
    return prediction, probability


def create_probability_chart(study_hours, pass_prob, fail_prob):
    """
    Create a bar chart showing prediction probabilities.
    
    Args:
        study_hours (float): Input study hours
        pass_prob (float): Probability of passing
        fail_prob (float): Probability of failing
        
    Returns:
        plotly figure object
    """
    fig = go.Figure(data=[
        go.Bar(
            x=['Fail', 'Pass'],
            y=[fail_prob * 100, pass_prob * 100],
            marker_color=['#FF4B4B', '#00CC66'],
            text=[f'{fail_prob*100:.1f}%', f'{pass_prob*100:.1f}%'],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title=f'Prediction Probabilities for {study_hours:.1f} Study Hours',
        yaxis_title='Probability (%)',
        xaxis_title='Outcome',
        height=400,
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        yaxis=dict(range=[0, 100])
    )
    
    return fig


def create_relationship_graph(model):
    """
    Create a graph showing the relationship between study hours and pass probability.
    
    Args:
        model: Trained ML model
        
    Returns:
        plotly figure object
    """
    # Generate data points for the curve
    hours = np.linspace(0, 10, 100).reshape(-1, 1)
    probabilities = model.predict_proba(hours)[:, 1] * 100
    
    fig = go.Figure()
    
    # Add the probability curve
    fig.add_trace(go.Scatter(
        x=hours.flatten(),
        y=probabilities,
        mode='lines',
        name='Pass Probability',
        line=dict(color='#00CC66', width=3),
        fill='tozeroy',
        fillcolor='rgba(0, 204, 102, 0.2)'
    ))
    
    # Add threshold line at 50%
    fig.add_hline(
        y=50,
        line_dash="dash",
        line_color="gray",
        annotation_text="50% Threshold",
        annotation_position="right"
    )
    
    fig.update_layout(
        title='Study Hours vs. Pass Probability',
        xaxis_title='Study Hours per Day',
        yaxis_title='Probability of Passing (%)',
        height=400,
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        hovermode='x unified',
        xaxis=dict(range=[0, 10]),
        yaxis=dict(range=[0, 100])
    )
    
    return fig


def main():
    """
    Main function to run the Streamlit application.
    """
    # Header
    st.title("🎓 Student Pass Predictor")
    st.markdown("### Predict student performance based on daily study hours")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("📖 About This App")
        st.markdown("""
        This application uses **Machine Learning** to predict whether a student 
        will **pass** or **fail** based on their daily study hours.
        
        **How it works:**
        1. Enter the number of study hours per day
        2. Click the **Predict** button
        3. View the prediction and probability
        
        **Model Details:**
        - Algorithm: Logistic Regression
        - Training samples: 500
        - Features: Study hours per day
        - Output: Pass/Fail classification
        
        **Interpretation:**
        - 🟢 **Pass**: High probability of success
        - 🔴 **Fail**: Needs more study time
        """)
        
        st.markdown("---")
        st.markdown("**💡 Tip:** Generally, 5+ hours of daily study increases pass probability!")
    
    # Load model
    model = load_model()
    
    if model is None:
        st.warning("⚠️ Please train the model first by running: `python train_model.py`")
        st.stop()
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Input Parameters")
        
        # Input slider for study hours
        study_hours = st.slider(
            "Select daily study hours:",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.5,
            help="Move the slider to select study hours per day (0-10 hours)"
        )
        
        # Display selected value
        st.metric("Selected Study Hours", f"{study_hours:.1f} hours")
        
        # Predict button
        predict_button = st.button("🔮 Predict", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("📊 Prediction Result")
        
        if predict_button:
            # Validate input
            if study_hours < 0 or study_hours > 10:
                st.error("❌ Invalid input! Please enter study hours between 0 and 10.")
            else:
                # Make prediction
                with st.spinner("Analyzing..."):
                    prediction, probability = predict_pass_fail(model, study_hours)
                    pass_prob = probability[1]
                    fail_prob = probability[0]
                
                # Display result
                if prediction == 1:
                    st.success("✅ **Prediction: PASS**")
                    st.balloons()
                else:
                    st.error("❌ **Prediction: FAIL**")
                
                # Display probability
                st.markdown(f"""
                **Confidence Level:**
                - Pass Probability: **{pass_prob*100:.2f}%**
                - Fail Probability: **{fail_prob*100:.2f}%**
                """)
                
                # Progress bar for pass probability
                st.progress(pass_prob)
                
                # Recommendation
                st.markdown("---")
                if pass_prob >= 0.8:
                    st.info("🌟 **Excellent!** Keep up the great work!")
                elif pass_prob >= 0.6:
                    st.info("👍 **Good!** You're on the right track!")
                elif pass_prob >= 0.4:
                    st.warning("⚠️ **Borderline.** Consider studying a bit more!")
                else:
                    st.warning("📚 **Needs Improvement.** Increase study hours for better results!")
    
    # Visualization section
    st.markdown("---")
    st.subheader("📈 Visualizations")
    
    viz_col1, viz_col2 = st.columns(2)
    
    with viz_col1:
        if predict_button:
            # Show probability chart for current prediction
            prob_chart = create_probability_chart(study_hours, pass_prob, fail_prob)
            st.plotly_chart(prob_chart, use_container_width=True)
        else:
            st.info("👆 Click 'Predict' to see probability distribution")
    
    with viz_col2:
        # Show relationship graph
        relationship_graph = create_relationship_graph(model)
        st.plotly_chart(relationship_graph, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>Built with ❤️ using Streamlit and scikit-learn</p>
        <p>🎓 Education is the key to success! 📚</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
