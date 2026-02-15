import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Page Config

st.set_page_config(
    page_title="Fraud Detection System",
    layout="centered"
)

st.title("💳 Fraud Detection System")
st.write("Upload a CSV file to automatically detect fraudulent transactions.")

# Load Model & Scaler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

try:
    model = joblib.load(os.path.join(MODEL_DIR, "fraud_model_xgb.pkl"))
    scaler = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))
    st.success("Model and scaler loaded successfully.")
except Exception as e:
    st.error(f"Failed to load model or scaler: {e}")
    st.stop()

# Upload CSV

uploaded_file = st.file_uploader(
    "Upload Credit Card Transactions CSV",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.subheader("📄 Uploaded File Preview")
    st.dataframe(data.head(10))

    # Feature Validation
    expected_features = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]

    missing_cols = [col for col in expected_features if col not in data.columns]

    if missing_cols:
        st.error(f"Missing columns in CSV: {missing_cols}")
        st.stop()

    # Prepare Data
    X = data[expected_features]

    # Scale Amount
    X["Amount"] = scaler.transform(X[["Amount"]])

    # Prediction
    predictions = model.predict(X)

    data["Fraud_Prediction"] = predictions
    data["Fraud_Prediction"] = data["Fraud_Prediction"].map(
        {0: "Legitimate", 1: "Fraud"}
    )

    # SUMMARY

    st.subheader("📊 Prediction Summary")

    total = len(data)
    legit_count = (data["Fraud_Prediction"] == "Legitimate").sum()
    fraud_count = (data["Fraud_Prediction"] == "Fraud").sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Transactions", total)
    col2.metric("Legitimate", legit_count)
    col3.metric("Fraudulent", fraud_count)

    legit_percent = (legit_count / total) * 100
    fraud_percent = (fraud_count / total) * 100

    st.write(f"✅ Legitimate: **{legit_percent:.2f}%**")
    st.write(f"🚨 Fraudulent: **{fraud_percent:.2f}%**")

    # BAR CHART
    
    chart_df = pd.DataFrame({
        "Type": ["Legitimate", "Fraud"],
        "Count": [legit_count, fraud_count]
    })

    st.bar_chart(chart_df.set_index("Type"))

    # RESULTS PREVIEW
    
    st.subheader("🔍 Prediction Results Preview (First 10 Rows)")
    st.dataframe(data.head(10))

    # DOWNLOAD
    
    st.download_button(
        label="⬇️ Download Full Results as CSV",
        data=data.to_csv(index=False),
        file_name="fraud_predictions.csv",
        mime="text/csv"
    )