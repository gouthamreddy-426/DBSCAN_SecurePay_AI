import streamlit as st

st.title("📊 Dashboard")

if "data" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["data"]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Transactions",
        len(df)
    )

with col2:
    st.metric(
        "Average Amount",
        f"₹{df['Amount'].mean():,.2f}"
    )

with col3:
    st.metric(
        "Average Risk",
        round(
            df["Location_Risk"].mean(),
            2
        )
    )

st.subheader("Dataset Preview")

st.dataframe(df.head())