import streamlit as st
import numpy as np
import pickle

st.title('Telecom Customer Churn Prediction')

# Input fields for a few important features (customize as needed)
tenure = st.text_input('Enter Tenure (in months)')
monthly_charges = st.text_input('Enter Monthly Charges')
total_charges = st.text_input('Enter Total Charges')
contract = st.selectbox('Contract Type (0: Month-to-month, 1: One year, 2: Two year)', [0, 1, 2])
paperless_billing = st.selectbox('Paperless Billing (0: No, 1: Yes)', [0, 1])
payment_method = st.selectbox('Payment Method (0: Electronic check, 1: Mailed check, 2: Bank transfer, 3: Credit card)', [0, 1, 2, 3])

btn_click = st.button('Predict Churn')

# Load model
with open("churn_model.pkl", "rb") as f:
    model = pickle.load(f)

# Prediction
if btn_click:
    try:
        # Create input array
        arr = np.array([
            int(tenure),
            float(monthly_charges),
            float(total_charges),
            int(contract),
            int(paperless_billing),
            int(payment_method)
        ]).reshape(1, -1)

        # Predict
        output = model.predict(arr)[0]

        # Output
        if output == 1:
            st.write(output)
            st.error("❌ The customer is likely to churn.")
        else:
            st.write(output)
            st.success("✅ The customer is likely to stay.")
    except:
        st.warning("⚠️ Please enter valid numeric inputs.")
