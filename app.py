import streamlit as st
import re
from datetime import date

from database import create_table
from database import add_patient
from database import get_patients
from database import delete_patient
from database import update_patient

create_table()
def valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)
st.set_page_config(
    page_title="Health Prediction System",
    page_icon="🏥",
    layout="wide"
)
st.sidebar.title("🏥 Health Prediction System")
st.sidebar.success("AI/ML Developer Task 1")
st.sidebar.info("Patient Management and Health Risk Prediction")
st.markdown(
    "<h1 style='text-align:center; color:#1E88E5;'>🏥 Health Prediction System</h1>",
    unsafe_allow_html=True
)

st.info(
    "Welcome to the Health Prediction System. Enter patient details below to predict health risks and manage patient records."
)

st.subheader("📝 Patient Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")

with col2:
    email = st.text_input("Email Address")

dob = st.date_input("Date of Birth")

glucose = st.number_input("Glucose")
haemoglobin = st.number_input("Haemoglobin")
cholesterol = st.number_input("Cholesterol")

if st.button("Save Patient"):

    if not valid_email(email):
        st.error("Please enter a valid email address")

    elif dob > date.today():
        st.error("Date of Birth cannot be in the future")

    else:

        if glucose > 140:
            remarks = "Possible Diabetes Risk"
            st.warning("⚠️ Possible Diabetes Risk")

        elif haemoglobin < 10:
            remarks = "Possible Anemia Risk"
            st.warning("⚠️ Possible Anemia Risk")

        elif cholesterol > 240:
            remarks = "Possible Heart Disease Risk"
            st.warning("⚠️ Possible Heart Disease Risk")

        else:
            remarks = "Healthy"
            st.success("✅ Healthy")

        add_patient(
            name,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Saved Successfully")
st.subheader("📋 Patient Records")

records = get_patients()

import pandas as pd

df = pd.DataFrame(
    records,
    columns=[
        "ID",
        "Name",
        "DOB",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Remarks"
    ]
)

st.dataframe(df, use_container_width=True)

st.subheader("🗑️ Delete Patient")

patient_id = st.number_input(
    "Enter Patient ID to Delete",
    min_value=1,
    step=1
)

if st.button("Delete Patient"):

    delete_patient(patient_id)

    st.success("Patient Deleted Successfully")

st.subheader("✏️ Update Patient")

update_id = st.number_input(
    "Patient ID to Update",
    min_value=1,
    step=1,
    key="update_id"
)

new_name = st.text_input(
    "New Full Name",
    key="new_name"
)

if st.button("Update Name"):

    update_patient(
        update_id,
        new_name,
        str(dob),
        email,
        glucose,
        haemoglobin,
        cholesterol,
        "Updated Record"
    )

    st.success("Patient Updated Successfully")

st.markdown("---")
st.markdown(
    "Developed by **Shamna P S** | MSc Applied Data Science"
)