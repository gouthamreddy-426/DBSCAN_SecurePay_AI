import plotly.express as px


def anomaly_scatter(df):

    fig = px.scatter(
        df,
        x="Amount",
        y="Customer_Spending_Score",
        color=df["Cluster"].astype(str),
        hover_data=["Transaction_ID"],
        title="Transaction Clusters"
    )

    return fig


def fraud_distribution(df):

    df_copy = df.copy()

    df_copy["Status"] = df_copy["Cluster"].apply(
        lambda x: "Fraud/Anomaly"
        if x == -1
        else "Normal"
    )

    fig = px.pie(
        df_copy,
        names="Status",
        title="Fraud Distribution"
    )

    return fig