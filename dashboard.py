import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Hospital Analytics Dashboard", layout="wide")

st.title("🏥 Hospital Data Analytics Dashboard")
st.sidebar.header("🔎 Filters")
patient_summary = pd.read_csv("gold/patient_summary.csv")
selected_gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + patient_summary["gender"].unique().tolist()
)

gold_path = Path("gold")

# Load data
patient_summary = pd.read_csv(gold_path / "patient_summary.csv")
vitals_summary = pd.read_csv(gold_path / "vitals_summary.csv")
lab_summary = pd.read_csv(gold_path / "lab_summary.csv")

heart_anomalies = pd.read_csv(gold_path / "heart_rate_anomalies.csv")
high_bp = pd.read_csv(gold_path / "high_bp_alerts.csv")

# KPI Section
st.header("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Patients", vitals_summary["patient_id"].nunique())
col2.metric("Heart Rate Anomalies", len(heart_anomalies))
col3.metric("High BP Cases", len(high_bp))

st.divider()

# Gender Distribution
if selected_gender != "All":
    filtered = patient_summary[patient_summary["gender"] == selected_gender]
else:
    filtered = patient_summary

st.bar_chart(filtered.set_index("gender"))

# Heart Rate Trend
st.subheader("❤️ Average Heart Rate per Patient")
st.line_chart(vitals_summary.set_index("patient_id"))

# Lab Summary
st.subheader("🧪 Lab Test Count per Patient")
st.bar_chart(lab_summary.set_index("patient_id"))

st.divider()

# Anomaly Table
st.dataframe(
    heart_anomalies.style.highlight_max(axis=0),
    use_container_width=True
)

st.download_button(
    label="Download Heart Rate Anomalies CSV",
    data=heart_anomalies.to_csv(index=False),
    file_name="heart_rate_anomalies.csv",
    mime="text/csv"
)

st.subheader("⚠ High Blood Pressure Alerts")
st.dataframe(high_bp)

st.divider()
st.subheader("📌 About This System")

st.write("""
This system implements a Bronze-Silver-Gold layered ETL architecture.
It performs anomaly detection on patient vitals and provides
interactive analytics dashboards for monitoring healthcare KPIs.
""")