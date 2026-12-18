
import streamlit as st

st.title("🏦 Loan Approval App")
st.write("Check whether you are eligible for a loan.")

st.divider()

name = st.text_input("Enter your Name")
age = st.number_input("Enter your Age", min_value=18)
salary = st.number_input("Enter your Monthly Salary (₹)", min_value=0)
loan = st.number_input("Enter Loan Amount (₹)", min_value=0)

credit = st.selectbox("Select Credit Score", ["Good", "Average", "Poor"])

if st.button("Check Eligibility"):

    if name == "":
        st.warning("Please enter your name.")

    elif age >= 21 and salary >= 30000 and loan <= salary * 20 and credit != "Poor":
        st.success("Congratulations! You are Eligible for Loan.")
        st.balloons()

    else:
        st.error("Sorry! You are Not Eligible for Loan.")

st.button("Reset")
