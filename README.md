# 🏥 Hospital Data Analytics Pipeline

A multi-layer ETL-based healthcare analytics system built using Python.  
This project implements a Bronze–Silver–Gold data architecture, performs anomaly detection on patient vitals, and provides an interactive dashboard for monitoring key health metrics.

---

## 📌 Problem Statement

Hospitals generate fragmented patient data across multiple sources such as EHR records, vitals monitoring systems, and lab reports.  
However, this data is often not structured for analytics or proactive monitoring.

This project solves that by:

- Structuring raw healthcare data
- Cleaning and standardizing records
- Generating business KPIs
- Detecting anomalies in patient vitals
- Providing interactive dashboards for insights

---

## 🏗 Architecture

The system follows a **Bronze–Silver–Gold ETL Architecture**:

### 🥉 Bronze Layer
- Raw data ingestion
- CSV storage without modification

### 🥈 Silver Layer
- Data cleaning and normalization
- Missing value handling
- Timestamp standardization
- Duplicate removal

### 🥇 Gold Layer
- KPI generation
- Aggregations
- Statistical anomaly detection (Z-score method)
- Alert generation (High Blood Pressure detection)

### 📊 Dashboard Layer
- Interactive analytics using Streamlit
- KPI cards
- Visual charts
- Anomaly reports
- Downloadable CSV insights

---

## 🚀 Features

- Multi-layer ETL pipeline
- Modular Python architecture
- Logging for traceability
- Heart rate anomaly detection (Z-score based)
- High blood pressure alerts
- Interactive Streamlit dashboard
- Clean project structure
- Git version controlled

---

## 🧠 Anomaly Detection Logic

Heart rate anomalies are detected using:

Z-Score = (value - mean) / standard deviation

If absolute Z-score > threshold → flagged as anomaly.

High blood pressure detection:
Systolic BP > 140 → Alert generated.

---

## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- Logging module

---

## 📂 Project Structure


hospital_pipeline/
│
├── data/
├── bronze/
├── silver/
├── gold/
├── visualizations/
├── logs/
│
├── src/
│ ├── bronze.py
│ ├── silver.py
│ ├── gold.py
│ ├── utils.py
│
├── dashboard.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore


Built as part of HCL Python Hackathon training program