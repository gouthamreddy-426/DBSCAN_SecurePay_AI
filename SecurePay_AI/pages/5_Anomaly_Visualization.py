import streamlit as st

from utils.visualization import (
    anomaly_scatter,
    fraud_distribution
)

st.title("📈 Anomaly Visualization")

if "clustered_data" not in st.session_state:

    st.warning(
        "Run DBSCAN first."
    )

    st.stop()

df = st.session_state[
    "clustered_data"
]

st.subheader(
    "Transaction Clusters"
)

fig1 = anomaly_scatter(df)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.subheader(
    "Fraud Distribution"
)

fig2 = fraud_distribution(df)

st.plotly_chart(
    fig2,
    use_container_width=True
)