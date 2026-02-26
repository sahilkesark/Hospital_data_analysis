import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import logging


def run_visualizations():
    logging.info("Starting Visualization Layer")

    gold_path = Path("gold")
    viz_path = Path("visualizations")
    viz_path.mkdir(exist_ok=True)

    try:
        # Load gold data
        patient_summary = pd.read_csv(gold_path / "patient_summary.csv")
        vitals_summary = pd.read_csv(gold_path / "vitals_summary.csv")
        lab_summary = pd.read_csv(gold_path / "lab_summary.csv")

        # 1️⃣ Gender Distribution
        plt.figure()
        plt.bar(patient_summary["gender"], patient_summary["count"])
        plt.title("Patient Distribution by Gender")
        plt.xlabel("Gender")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig(viz_path / "gender_distribution.png")
        plt.close()

        # 2️⃣ Avg Heart Rate per Patient
        plt.figure()
        plt.plot(vitals_summary["patient_id"], vitals_summary["heart_rate"])
        plt.title("Average Heart Rate per Patient")
        plt.xlabel("Patient ID")
        plt.ylabel("Avg Heart Rate")
        plt.tight_layout()
        plt.savefig(viz_path / "avg_heart_rate.png")
        plt.close()

        # 3️⃣ Lab Count per Patient
        plt.figure()
        plt.bar(lab_summary["patient_id"], lab_summary["lab_count"])
        plt.title("Lab Test Count per Patient")
        plt.xlabel("Patient ID")
        plt.ylabel("Lab Count")
        plt.tight_layout()
        plt.savefig(viz_path / "lab_count.png")
        plt.close()

        logging.info("Visualizations created successfully")

    except Exception as e:
        logging.error(f"Visualization layer failed: {e}")

    logging.info("Visualization Layer Completed")