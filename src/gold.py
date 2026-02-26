import pandas as pd
from pathlib import Path
import logging

def run_gold_layer():
    logging.info("Starting Gold Layer")

    silver_path = Path("silver")
    gold_path = Path("gold")
    gold_path.mkdir(exist_ok=True)

    try:
        # Load cleaned data
        ehr = pd.read_csv(silver_path / "ehr.csv")
        vitals = pd.read_csv(silver_path / "vitals.csv")
        labs = pd.read_csv(silver_path / "labs.csv")

        # --- KPI 1: Total Patients ---
        total_patients = ehr["patient_id"].nunique()
        logging.info(f"Total unique patients: {total_patients}")

        # --- KPI 2: Average Heart Rate ---
        if "heart_rate" in labs.columns:
            avg_hr = labs["heart_rate"].mean()
            logging.info(f"Average Heart Rate: {avg_hr}")

        # --- KPI 3: Abnormal Lab Count ---
        if "lab_result" in labs.columns:
            abnormal = labs[labs["lab_result"] == "abnormal"]
            logging.info(f"Abnormal lab reports: {len(abnormal)}")

        # --- Anomaly Detection: Heart Rate ---
        if "heart_rate" in labs.columns:
            mean_hr = labs["heart_rate"].mean()
            std_hr = labs["heart_rate"].std()

            labs["z_score"] = (labs["heart_rate"] - mean_hr) / std_hr
            anomalies = labs[abs(labs["z_score"]) > 1.5]

            anomalies.to_csv(gold_path / "heart_rate_anomalies.csv", index=False)

            logging.info(f"Heart rate anomalies detected: {len(anomalies)}")
        # --- High Blood Pressure Detection ---
        if "blood_pressure" in labs.columns:
            def is_high_bp(bp):
                try:
                    systolic = int(bp.split("/")[0])
                    return systolic > 140
                except:
                    return False

            labs["high_bp"] = labs["blood_pressure"].apply(is_high_bp)
            high_bp_patients = labs[labs["high_bp"] == True]

            high_bp_patients.to_csv(gold_path / "high_bp_alerts.csv", index=False)

            logging.info(f"High BP cases detected: {len(high_bp_patients)}")
        # --- Create Aggregated Summaries ---

        patient_summary = ehr.groupby("gender").size().reset_index(name="count")
        patient_summary.to_csv(gold_path / "patient_summary.csv", index=False)

        vitals_summary = labs.groupby("patient_id")["heart_rate"].mean().reset_index()
        vitals_summary.to_csv(gold_path / "vitals_summary.csv", index=False)

        lab_summary = labs.groupby("patient_id").size().reset_index(name="lab_count")
        lab_summary.to_csv(gold_path / "lab_summary.csv", index=False)

        logging.info("Gold summaries created successfully")

    except Exception as e:
        logging.error(f"Gold layer failed: {e}")

    logging.info("Gold Layer Completed")