import streamlit as st

st.title("🚨 Fraud Insights")

if "clustered_data" not in st.session_state:

    st.warning(
        "Run DBSCAN first."
    )

    st.stop()

df = st.session_state[
    "clustered_data"
]

fraud_df = df[
    df["Cluster"] == -1
]

normal_df = df[
    df["Cluster"] != -1
]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Transactions",
        len(df)
    )

with col2:
    st.metric(
        "Normal Transactions",
        len(normal_df)
    )

with col3:
    st.metric(
        "Fraud Anomalies",
        len(fraud_df)
    )

st.subheader(
    "Suspicious Transactions"
)

st.dataframe(fraud_df)

st.subheader(
    "Recommendations"
)

if len(fraud_df) > 0:

    st.error(
        """
        Potential fraud detected.

        Recommended Actions:
        - Verify customer identity
        - Block suspicious transactions
        - Alert security team
        - Enable multi-factor verification
        """
    )

else:

    st.success(
        "No significant anomalies detected."
    )

csv = df.to_csv(
    index=False
)

st.download_button(
    label="Download Analysis",
    data=csv,
    file_name="fraud_analysis.csv",
    mime="text/csv"
)
fraud_df = df[df["Cluster"] == -1]

st.metric(
    "Fraud Transactions",
    len(fraud_df)
)

if len(fraud_df) > 0:
    st.dataframe(fraud_df)