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
    font-size:70px;
    font-weight:800;
    text-align:center;
    background: linear-gradient(90deg, #2563eb, #1e3a8a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    text-align:center;
    font-size:22px;
    color:#6b7280;
    margin-bottom:30px;
}

.result-card {
    padding:30px;
    border-radius:20px;
    text-align:center;
    font-size:26px;
    font-weight:bold;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.1);
}

.low-risk {
    background-color:#e8f5e9;
    color:#2e7d32;
}

.high-risk {
    background-color:#ffebee;
    color:#c62828;
}

.info-card {
    padding:20px;
    border-radius:15px;
    background-color:#f9fafb;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.05);
}

</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
model_path = os.path.join(BASE_DIR, "model", "diabetes_model.pkl")
model = joblib.load(model_path)

st.markdown('<h1 class="main-title">🩺 Diabetes Risk Predictor</h1>', unsafe_allow_html=True)
st.markdown('<h5 class="subtitle">AI-powered prediction using health indicators</h5>', unsafe_allow_html=True)

st.divider()

st.sidebar.header("📋 Patient Data")

pregnancies = st.sidebar.number_input("Pregnancies", 0, 20, value=0)
glucose = st.sidebar.number_input("Glucose", 0, 300, value=0)
blood_pressure = st.sidebar.number_input("Blood Pressure", 0, 200, value=0)
skin_thickness = st.sidebar.number_input("Skin Thickness", 0, 100, value=0)
insulin = st.sidebar.number_input("Insulin", 0, 500, value=0)
bmi = st.sidebar.number_input("BMI", 0.0, 60.0, value=0.0)
dpf = st.sidebar.number_input("Diabetes Pedigree", 0.0, 3.0, value=0.0)
age = st.sidebar.number_input("Age", 0, 120, value=0)

predict_button = st.sidebar.button("🚀 Predict")

col1, col2 = st.columns([1,1])

with col1:

    st.subheader("📊 Health Overview")

    st.markdown(f"""
    <div class="info-card">
        <b>Glucose:</b> {glucose}<br>
        <b>Blood Pressure:</b> {blood_pressure}<br>
        <b>BMI:</b> {bmi}<br>
        <b>Age:</b> {age}
    </div>
    """, unsafe_allow_html=True)

    if bmi > 0:
        if bmi < 18.5:
            st.info("BMI: Underweight")
        elif bmi < 25:
            st.success("BMI: Normal")
        elif bmi < 30:
            st.warning("BMI: Overweight")
        else:
            st.error("BMI: Obese")

    if glucose > 0:
        st.write("Glucose Level Indicator")
        st.progress(min(glucose / 200, 1.0))

with col2:

    st.subheader("🧠 Prediction Result")

    if predict_button:
        if glucose == 0 or bmi == 0 or age == 0:
            st.warning("⚠️ Please fill important fields (Glucose, BMI, Age)")
        else:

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
            probability = model.predict_proba(data)[0][1]

            if prediction[0] == 1:
                st.markdown(
                    f'<div class="result-card high-risk">⚠️ High Risk<br>{probability*100:.1f}% Probability</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f'<div class="result-card low-risk">✅ Low Risk<br>{probability*100:.1f}% Probability</div>',
                    unsafe_allow_html=True
                )

            st.write("Risk Level")
            st.progress(probability)

st.divider()

st.markdown(
"""
<center>

"Powered by Random Forest Classifier | © 2026 Diabetes Prediction System. Dibuat untuk tujuan edukasi dan deteksi dini."

</center>
""",
unsafe_allow_html=True
)