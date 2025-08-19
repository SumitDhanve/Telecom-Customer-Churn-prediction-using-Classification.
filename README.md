# Telecom Customer Churn Prediction

This project predicts **customer churn** (whether a customer will leave the telecom service or not) using **machine learning**.  
Churn prediction is crucial for telecom companies to retain customers by identifying at-risk users and offering proactive solutions.

---

## Project Overview
- **Goal**: Predict whether a customer will churn based on demographic, usage, and account information.  
- **Dataset**: Telecom customer dataset containing 7,032 records and 21 features.  
- **Target Variable**: `Churn` (0 = No, 1 = Yes).  

---

## Dataset Information
- **Total Records**: 7,032 customers  
- **Features (21 columns)**:
  - **Demographics**: Gender, SeniorCitizen, Partner, Dependents  
  - **Services**: PhoneService, InternetService, OnlineSecurity, StreamingTV, etc.  
  - **Account Info**: Contract, PaperlessBilling, PaymentMethod, MonthlyCharges, TotalCharges, Tenure  
  - **Target**: Churn  

 **Churn Distribution**:
- No: 5,163 customers (73.4%)  
- Yes: 1,869 customers (26.6%)  

---

## ⚙️ Methodology
1. **Data Preprocessing**
   - Handle missing values
   - Encode categorical variables into numerical format
   - Scale numerical features (e.g., MonthlyCharges, TotalCharges, Tenure)

2. **Exploratory Data Analysis (EDA)**
   - Visualize churn distribution
   - Identify correlations between features and churn
   - Detect important churn drivers

3. **Modeling**
   - Trained multiple models: Logistic Regression, Random Forest, Gradient Boosted Decision Trees (GBDT)
   - Selected **GBDT** for best performance

4. **Evaluation Metrics**
   - Accuracy
   - Precision
   - Recall
   - F1-score
   - ROC-AUC

---

## Model Performance
<img width="792" height="433" alt="image" src="https://github.com/user-attachments/assets/3364ec46-3c2e-420e-8b82-f7aa84aa8094" />


 **GBDT chosen as the final model** due to best balance of precision and recall.

---

## Streamlit Web App
A user-friendly **Streamlit app** is created to interact with the model.  
Users can input customer details (e.g., tenure, charges, contract type) and get a churn prediction instantly.

### Run the app:
streamlit run app.py
```bash
streamlit run churn_prediction.py
