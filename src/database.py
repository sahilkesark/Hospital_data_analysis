import sqlite3
from pathlib import Path
import logging

DB_PATH = Path("hospital.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    logging.info("Initializing database")

    conn = get_connection()
    cursor = conn.cursor()

    # Patient summary table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patient_summary (
            gender TEXT,
            count INTEGER
        )
    """)

    # Vitals summary table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vitals_summary (
            patient_id INTEGER,
            heart_rate REAL
        )
    """)

    # Lab summary table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lab_summary (
            patient_id INTEGER,
            lab_count INTEGER
        )
    """)

    # Anomaly table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS heart_rate_anomalies (
            patient_id INTEGER,
            heart_rate REAL,
            z_score REAL
        )
    """)

    # High BP table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS high_bp_alerts (
            patient_id INTEGER,
            heart_rate REAL,
            blood_pressure TEXT
        )
    """)

    conn.commit()
    conn.close()

    logging.info("Database initialized successfully")