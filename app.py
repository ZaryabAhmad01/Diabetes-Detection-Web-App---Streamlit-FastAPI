import streamlit as st
import requests

st.title("🩸 GlucoPredict 🧬 — AI-Powered Diabetes Risk Detection")
api_url="http://127.0.0.1:8000/predict"
st.image(
    "https://www.nuhs.edu.sg/images/nuhslibraries/content/patient-care/condition/diabetes/diabetes-main.png?sfvrsn=8eddc6fc_1",
    use_container_width=True
)

st.markdown("Enter your detail below:")
gender=st.selectbox("0 is select for female and 1 is for male",options=[0,1])
age=st.number_input("Enter your age ",min_value=1.0,max_value=110.0,value=60.0)
hypertension=st.selectbox("0 is No hypertension (normal blood pressure, 1  Has hypertension",options=[0,1])
heart_disease=st.selectbox("0 is No heart disease , 1  Has heart disease",options=[0,1])
bmi=st.number_input("How much your bmi score ",min_value=5.5,max_value=99.9,value=12.0)
HbA1c_level=st.number_input("Average blood sugar over 3 months example out of 10",min_value=1.0,max_value=10.0,value=7.7)
blood_glucose_level=st.number_input("Enter your blood_glucose_level",min_value=50,max_value=300,value=70)

if st.button("Submitted"):

    input_data={"gender":gender,
                "age":age,
                "hypertension":hypertension,
                "heart_disease":heart_disease,
                "bmi":bmi,
                "HbA1c_level":HbA1c_level,
                "blood_glucose_level":blood_glucose_level
                }
    try:
            
            response=requests.post(api_url,json=input_data)
            if response.status_code ==200:
                 result=response.json()
                 predict=result["prediction_label"]
                 if predict == "The patient has diabetes":
                      st.success("🩺 The patient has diabetes")
                 else:
                      st.success("✅ The patient has no diabetes")
            else:
                 st.error(f"server returned status {response.status_code}")
    except Exception as e:
             st.error(f"Error connecting to API: {e}")

st.markdown("---")
st.caption("© 2025 Zaryab Ahmad")
       

        
    



