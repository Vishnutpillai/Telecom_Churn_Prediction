import streamlit as st
import pandas as pd
import joblib

# ==========================================
# LOAD MODEL AND COLUMN ORDER
# ==========================================

model = joblib.load('Best_model.pkl')

feature_columns = joblib.load('Column_order.pkl')

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Telecom Churn Prediction",
    layout="centered"
)

# ==========================================
# TITLE
# ==========================================

st.title(" Telecom Customer Churn Prediction")

st.write(
    "Predict whether a customer is likely to churn."
)

st.divider()

# ==========================================
# USER INPUTS
# ==========================================

Data_plan = st.selectbox(
    'Data Plan',
    [0, 1]
)

Day_mins = st.number_input(
    'Day Minutes Usage',
    min_value=0.0,
    format="%.2f"
)

Contract_Renewal = st.selectbox(
    'Contract Renewal',
    [0, 1]
)

Cust_Serv_Calls = st.number_input(
    'Customer Service Calls',
    min_value=0,
    step=1
)

Data_Usage = st.number_input(
    'Data Usage',
    min_value=0.0,
    format="%.2f"
)

Monthly_Charge = st.number_input(
    'Monthly Charge',
    min_value=0.0,
    format="%.2f"
)

# ==========================================
# PREDICT BUTTON
# ==========================================

if st.button("Predict Churn"):

    # ======================================
    # CHECK IF ALL VALUES ARE ZERO
    # ======================================

    if (
        Data_plan == 0 and
        Day_mins == 0 and
        Contract_Renewal == 0 and
        Cust_Serv_Calls == 0 and
        Data_Usage == 0 and
        Monthly_Charge == 0
    ):

        st.warning(
            " Please enter customer details before prediction."
        )

    else:

        # ==================================
        # CREATE INPUT DATAFRAME
        # ==================================

        input_data = pd.DataFrame({

            'DataPlan': [int(Data_plan)],

            'DayMins': [float(Day_mins)],

            'ContractRenewal': [int(Contract_Renewal)],

            'CustServCalls': [int(Cust_Serv_Calls)],

            'DataUsage': [float(Data_Usage)],

            'MonthlyCharge': [float(Monthly_Charge)]

        })

        # ==================================
        # MATCH TRAINING COLUMN ORDER
        # ==================================

        input_data = input_data.reindex(
            columns=feature_columns,
            fill_value=0
        )

        # ==================================
        # PREDICTION
        # ==================================

        prediction = model.predict(input_data)

        probability = model.predict_proba(input_data)[0][1]

        # ==================================
        # DISPLAY RESULT
        # ==================================

        st.subheader("Prediction Result")

        if prediction[0] == 1:

            st.error(
                f" Customer likely to churn ({probability:.2%})"
            )

        else:

            st.success(
                f" Customer likely to stay ({1 - probability:.2%})"
            )

        # ==================================
        # SHOW INPUT DATA
        # ==================================

        with st.expander("View Input Data"):

            st.dataframe(input_data)