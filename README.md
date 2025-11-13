# Diabetes Detection Web App - Streamlit & FastAPI

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-orange.svg)
![Machine Learning](https://img.shields.io/badge/ML-Healthcare-brightgreen.svg)

A complete web application that predicts diabetes risk using machine learning with **96.8% accuracy**. Features a Streamlit frontend and FastAPI backend.

## 👨‍💻 Developer

**Zaryab Ahmad**
- 🌐 Portfolio: [zaryabahmad.com](https://zaryabahmad01.github.io/Portfolio/)
- 💼 LinkedIn: [Zaryab Ahmad](https://www.linkedin.com/in/zaryab-ahmad-56740b295)
- 💻 GitHub: [ZaryabAhmaa01](https://github.com/ZaryabAhmaa01)
- 🎓 BSIT Student | AI & Machine Learning Enthusiast

## 🌟 Features

- **🤖 AI-Powered Predictions** - 96.8% accurate diabetes risk assessment
- **⚡ Real-Time Results** - Get instant predictions
- **🎯 7 Health Parameters** - Comprehensive risk analysis
- **📱 User-Friendly Interface** - Clean and intuitive design
- **🔒 Secure API** - FastAPI backend with proper validation

## 🛠️ Tech Stack

**Frontend:** Streamlit, Pandas  
**Backend:** FastAPI, Uvicorn, Pydantic  
**Machine Learning:** Scikit-learn, Random Forest, Joblib

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/ZaryabAhmaa01/Diabetes-Detection-Web-App---Streamlit-FastAPI.git
cd Diabetes-Detection-Web-App---Streamlit-FastAPI
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Backend Server
```bash
uvicorn api:app --reload --port 8000
```

### 4. Start Frontend
```bash
streamlit run app.py
```

## 📊 Model Performance

- **Accuracy:** 96.8%
- **Precision:** 94.2%
- **Recall:** 92.7%

## 💡 Usage

1. Open `http://localhost:8501`
2. Enter patient health parameters:
   - Gender, Age, Hypertension, Heart Disease
   - BMI, HbA1c Level, Blood Glucose Level
3. Click "Submit" for instant prediction

## 📁 Project Structure
```
├── app.py                 # Streamlit frontend
├── api.py                # FastAPI backend
├── diabetes_model.joblib # Trained model
├── scaler.joblib        # Feature scaler
├── model.ipynb          # Training notebook
└── requirements.txt     # Dependencies
```

## ⚠️ Disclaimer
This application is for educational purposes only. Always consult healthcare professionals for medical diagnoses.

---

## 📞 Connect With Me

- **Portfolio:** [zaryabahmad.com](https://zaryabahmad01.github.io/Portfolio/)
- **LinkedIn:** [Zaryab Ahmad](https://www.linkedin.com/in/zaryab-ahmad-56740b295)
- **GitHub:** [ZaryabAhmaa01](https://github.com/ZaryabAhmaa01)

---

**⭐ If you find this project helpful, please give it a star!**

---

*Built with ❤️ by Zaryab Ahmad*

