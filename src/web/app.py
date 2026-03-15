import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="🩺",
    layout="wide"
)

st.markdown("""
<style>

.main-title {
    font-size:60px;
    font-weight:bold;
    text-align:center;
    color:#1f77b4;
}

.subtitle {
    text-align:center;
    font-size:18px;
    color:gray;
}

.result-card {
    padding:25px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

.low-risk {
    background-color:#e8f5e9;
    color:#2e7d32;
}

.high-risk {
    background-color:#ffebee;
    color:#c62828;
}

.metric-box {
    padding:15px;
    border-radius:10px;
    background-color:#f5f7fa;
}

</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
model_path = os.path.join(BASE_DIR, "model", "diabetes_model.pkl")
model = joblib.load(model_path)

st.markdown('<p class="main-title">🩺 Diabetes Risk Prediction</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Predict the risk of diabetes using health indicators</p>', unsafe_allow_html=True)

st.divider()

st.sidebar.header("📋 Patient Health Data")

pregnancies = st.sidebar.number_input("Pregnancies", 0, 20, value=0)
glucose = st.sidebar.number_input("Glucose Level", 0, 300, value=0)
blood_pressure = st.sidebar.number_input("Blood Pressure", 0, 200, value=0)
skin_thickness = st.sidebar.number_input("Skin Thickness", 0, 100, value=0)
insulin = st.sidebar.number_input("Insulin", 0, 500, value=0)
bmi = st.sidebar.number_input("BMI", 0.0, 60.0, value=0.0)
dpf = st.sidebar.number_input("Diabetes Pedigree Function", 0.0, 3.0, value=0.0)
age = st.sidebar.number_input("Age", 0, 120, value=0)

predict_button = st.sidebar.button("🔍 Predict Risk")

col1, col2 = st.columns([1,1])

with col1:

    st.subheader("📊 Health Indicators")

    st.metric("Glucose", glucose)
    st.metric("Blood Pressure", blood_pressure)
    st.metric("BMI", bmi)
    st.metric("Age", age)

    st.progress(min(glucose / 200, 1.0))

with col2:

    st.subheader("🧠 Model Prediction")

    if predict_button:

        data = pd.DataFrame({
            "Pregnancies":[pregnancies],
            "Glucose":[glucose],
            "BloodPressure":[blood_pressure],
            "SkinThickness":[skin_thickness],
            "Insulin":[insulin],
            "BMI":[bmi],
            "DiabetesPedigreeFunction":[dpf],
            "Age":[age]
        })

        prediction = model.predict(data)

        if prediction[0] == 1:
            st.markdown(
                '<div class="result-card high-risk">⚠️ High Risk of Diabetes</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<div class="result-card low-risk">✅ Low Risk of Diabetes</div>',
                unsafe_allow_html=True
            )

st.divider()

st.markdown(
"""
<center>

Built with ❤️ using **Random Forest Machine Learning Model**

Dataset: *Pima Indians Diabetes Dataset*

</center>
""",
unsafe_allow_html=True
)