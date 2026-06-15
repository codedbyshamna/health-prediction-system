def delete_patient(patient_id):

    conn = sqlite3.connect("health.db")

    conn.execute(
        "DELETE FROM patients WHERE id=?",
        (patient_id,)
    )

    conn.commit()
    conn.close()
def update_patient(patient_id, full_name, dob, email,
                   glucose, haemoglobin,
                   cholesterol, remarks):

    conn = sqlite3.connect("health.db")

    conn.execute("""
    UPDATE patients
    SET full_name=?,
        dob=?,
        email=?,
        glucose=?,
        haemoglobin=?,
        cholesterol=?,
        remarks=?
    WHERE id=?
    """,
    (full_name, dob, email,
     glucose, haemoglobin,
     cholesterol, remarks,
     patient_id))

    conn.commit()
    conn.close()

import sqlite3

def create_table():
    conn = sqlite3.connect("health.db")

    conn.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        haemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_patient(full_name, dob, email,
                glucose, haemoglobin,
                cholesterol, remarks):

    conn = sqlite3.connect("health.db")

    conn.execute("""
    INSERT INTO patients
    (full_name,dob,email,glucose,
     haemoglobin,cholesterol,remarks)
    VALUES(?,?,?,?,?,?,?)
    """,
    (full_name,dob,email,
     glucose,haemoglobin,
     cholesterol,remarks))

    conn.commit()
    conn.close()


def get_patients():

    conn = sqlite3.connect("health.db")

    records = conn.execute(
        "SELECT * FROM patients"
    ).fetchall()

    conn.close()

    return records