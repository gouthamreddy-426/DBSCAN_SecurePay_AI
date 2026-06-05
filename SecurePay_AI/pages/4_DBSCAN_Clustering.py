import streamlit as st

from utils.clustering import (
    perform_dbscan
)

st.title("🤖 DBSCAN Clustering")

if "cleaned_data" not in st.session_state:

    st.warning(
        "Please preprocess data first."
    )

    st.stop()

df = st.session_state[
    "cleaned_data"
]

eps = st.slider(
    "EPS Value",
    min_value=0.1,
    max_value=5.0,
    value=0.8,
    step=0.1
)

min_samples = st.slider(
    "Min Samples",
    min_value=2,
    max_value=10,
    value=3
)

if st.button("Run DBSCAN"):

    clustered_df, scaled_data = (
        perform_dbscan(
            df,
            eps,
            min_samples
        )
    )
    st.write("Cluster Counts")
    st.write(clustered_df["Cluster"].value_counts())
    
    st.session_state[
        "clustered_data"
    ] = clustered_df

    st.success(
        "DBSCAN Completed"
    )

    st.dataframe(
        clustered_df.head()
    )   
    st.write(
    clustered_df["Cluster"].value_counts()
)