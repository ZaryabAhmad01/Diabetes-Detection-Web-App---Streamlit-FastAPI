import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page config
st.set_page_config(
    page_title="GlucoPredict - Diabetes Risk Detection",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    /* Your CSS here */
    .main-title {
        text-align: center;
        background: linear-gradient(120deg, #FF6B6B, #FF8E53);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem;
        font-weight: bold;
        margin-bottom: 0;
    }
    
    .sub-title {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    .info-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        margin: 20px 0;
    }
    
    .metric-card {
        background: white;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
</style>
""", unsafe_allow_html=True)

# Header with emojis
st.markdown('<h1 class="main-title">🩸 GlucoPredict 🧬</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">AI-Powered Diabetes Risk Detection System</p>', unsafe_allow_html=True)

# API URL
api_url = "http://127.0.0.1:8000/predict"

# Image with caption
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.image(
        "https://www.nuhs.edu.sg/images/nuhslibraries/content/patient-care/condition/diabetes/diabetes-main.png?sfvrsn=8eddc6fc_1",
        use_container_width=True,
        caption="Understanding Diabetes: Early Detection Saves Lives"
    )

# Create two columns for input
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📋 Personal Information")
    gender = st.selectbox(
        "Gender",
        options=[0, 1],
        format_func=lambda x: "Female 👩" if x == 0 else "Male 👨",
        help="Select your gender"
    )
    
    age = st.number_input(
        "Age (years)",
        min_value=1.0,
        max_value=110.0,
        value=60.0,
        help="Enter your age in years"
    )
    
    bmi = st.number_input(
        "BMI Score",
        min_value=5.5,
        max_value=99.9,
        value=12.0,
        help="Body Mass Index (BMI)"
    )

with col2:
    st.markdown("### ❤️ Health Indicators")
    hypertension = st.selectbox(
        "Hypertension Status",
        options=[0, 1],
        format_func=lambda x: "No Hypertension ✅" if x == 0 else "Has Hypertension ⚠️",
        help="Do you have hypertension?"
    )
    
    heart_disease = st.selectbox(
        "Heart Disease Status",
        options=[0, 1],
        format_func=lambda x: "No Heart Disease ✅" if x == 0 else "Has Heart Disease ⚠️",
        help="Do you have heart disease?"
    )
    
    HbA1c_level = st.number_input(
        "HbA1c Level",
        min_value=1.0,
        max_value=10.0,
        value=7.7,
        help="Average blood sugar over 3 months"
    )
    
    blood_glucose_level = st.number_input(
        "Blood Glucose Level",
        min_value=50,
        max_value=300,
        value=70,
        help="Current blood glucose level"
    )

# Add a visual representation of risk factors
if st.button("🔍 Analyze Risk", use_container_width=True):
    
    input_data = {
        "gender": gender,
        "age": age,
        "hypertension": hypertension,
        "heart_disease": heart_disease,
        "bmi": bmi,
        "HbA1c_level": HbA1c_level,
        "blood_glucose_level": blood_glucose_level
    }
    
    with st.spinner("🔄 Analyzing your data..."):
        try:
            response = requests.post(api_url, json=input_data)
            
            if response.status_code == 200:
                result = response.json()
                prediction = result["prediction_label"]
                
                # Create a nice result display
                st.markdown("---")
                st.markdown("### 📊 Analysis Results")
                
                col1, col2, col3 = st.columns(3)
                
                # Show input summary
                with col1:
                    st.metric("Age", f"{age:.0f} years")
                with col2:
                    st.metric("BMI", f"{bmi:.1f}")
                with col3:
                    st.metric("Blood Glucose", f"{blood_glucose_level}")
                
                # Show prediction with styling
                if prediction == "The patient has diabetes":
                    st.error("⚠️ **High Risk Detected**\n\nThe patient shows indicators of diabetes. Please consult a healthcare provider for proper diagnosis.")
                    
                    # Add recommendations
                    with st.expander("📋 Recommendations"):
                        st.markdown("""
                        - 🏥 Schedule an appointment with your doctor
                        - 🥗 Consider dietary changes
                        - 🏃‍♂️ Increase physical activity
                        - 📊 Monitor blood sugar levels regularly
                        """)
                else:
                    st.success("✅ **Low Risk Detected**\n\nThe patient shows no indicators of diabetes. Maintain a healthy lifestyle!")
                    
                    with st.expander("💪 Prevention Tips"):
                        st.markdown("""
                        - 🥗 Maintain a balanced diet
                        - 🏃‍♀️ Exercise regularly
                        - 💧 Stay hydrated
                        - 🏥 Regular check-ups
                        """)
                
                # Add a risk gauge
                risk_score = 0.8 if prediction == "The patient has diabetes" else 0.2
                fig = px.pie(
                    values=[risk_score, 1-risk_score],
                    names=['Risk', 'Safe'],
                    color=['Risk', 'Safe'],
                    color_discrete_map={'Risk': '#FF6B6B', 'Safe': '#96C93D'},
                    title="Risk Assessment"
                )
                st.plotly_chart(fig, use_container_width=True)
                
            else:
                st.error(f"❌ Server returned status {response.status_code}")
                
        except Exception as e:
            st.error(f"❌ Error connecting to API: {e}")


st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px;'>
        © 2025 Zaryab Ahmad | AI-Powered Healthcare Solutions
    </div>
    """, 
    unsafe_allow_html=True
)