
import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load('loan_model.pkl')

# Application Title
st.title("Loan Approval Prediction System")

st.write("Enter Applicant Details")

# Applicant Details
income = st.number_input("Monthly Income (₹'000)", min_value=1, value=50)

credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=740)

loan_amount = st.number_input("Loan Amount (₹'000)", min_value=1, value=250)

employment_years = st.number_input("Employment Years", min_value=0, value=6)

# Prediction
if st.button("Predict Loan Status"):

    applicant = pd.DataFrame({
        'Income': [income],
        'Credit Score': [credit_score],
        'Loan Amount': [loan_amount],
        'Employment Years': [employment_years]
    })

    prediction = model.predict(applicant)

    st.subheader("Prediction Result")

    if prediction[0] == "Approved":
        st.success("Congratulations! Loan Approved.")
    else:
        st.error("Sorry! Loan Rejected.")
