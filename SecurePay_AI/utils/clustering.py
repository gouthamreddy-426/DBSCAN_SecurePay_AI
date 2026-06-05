from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler


def perform_dbscan(
        df,
        eps=0.8,
        min_samples=3
):

    features = [
        "Amount",
        "Merchant_Score",
        "Customer_Spending_Score",
        "Location_Risk"
    ]

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(
        df[features]
    )

    model = DBSCAN(
        eps=eps,
        min_samples=min_samples
    )

    clusters = model.fit_predict(
        scaled_data
    )

    df["Cluster"] = clusters

    return df, scaled_data