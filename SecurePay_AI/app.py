import streamlit as st

st.set_page_config(
    page_title="SecurePay AI",
    page_icon="💳",
    layout="wide"
)

st.title("💳 SecurePay AI")
st.subheader("Credit Card Fraud Detection using DBSCAN Clustering")

st.markdown("""
### Project Overview

SecurePay AI helps identify suspicious and potentially fraudulent transactions using DBSCAN.

### Features

- Upload transaction data
- Preprocess and scale data
- Perform DBSCAN clustering
- Detect anomalies
- Visualize suspicious transactions
- Generate fraud insights

### Workflow

1. Upload Dataset
2. Preprocess Data
3. Run DBSCAN
4. Visualize Anomalies
5. View Fraud Insights
""")