import streamlit as st
import joblib
import os
import pandas as pd

from soc_charts import show_charts

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.abspath(os.path.join(__file__, "..", ".."))
model_path = os.path.join(BASE_DIR, "models", "model.pkl")

# ---------------- LOAD MODEL ----------------
model = joblib.load(model_path)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI SOC Dashboard", layout="wide")

# ---------------- HEADER ----------------
st.title("🛡️ AI-Powered Cyber Security SOC Dashboard")
st.markdown("Real-time Threat Detection System (ML + SOC Simulation)")

# ---------------- SIDEBAR INPUT ----------------
st.sidebar.header("📡 Network Traffic Input")

packet_size = st.sidebar.slider("Packet Size", 0, 2000, 500)
failed_logins = st.sidebar.slider("Failed Logins", 0, 20, 2)
request_rate = st.sidebar.slider("Request Rate", 0, 1000, 100)

# ---------------- PREDICTION ----------------
if st.sidebar.button("Detect Threat"):

    input_data = pd.DataFrame([{
        "packet_size": packet_size,
        "failed_logins": failed_logins,
        "request_rate": request_rate
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("🔍 Detection Result")

    if prediction == "Normal":
        st.success(f"System Status: {prediction} 🟢")
    else:
        st.error(f"Threat Detected: {prediction} 🔴")

    # ---------------- THREAT SCORE ----------------
    score = (packet_size / 20) + (failed_logins * 10) + (request_rate / 50)
    st.metric("⚠ Threat Score", round(score, 2))

# ---------------- SOC ANALYTICS SECTION ----------------
st.markdown("---")
st.header("📊 SOC Analytics Dashboard")

show_charts()

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("SOC Simulation System | ML + AI + Streamlit")

