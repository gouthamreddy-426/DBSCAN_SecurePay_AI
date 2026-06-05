import os

project_name = "SecurePay_AI"

folders = [
    project_name,
    f"{project_name}/pages",
    f"{project_name}/utils",
    f"{project_name}/datasets",
    f"{project_name}/outputs"
]

files = [
    f"{project_name}/app.py",

    f"{project_name}/pages/1_Dashboard.py",
    f"{project_name}/pages/2_Data_Upload.py",
    f"{project_name}/pages/3_Preprocessing.py",
    f"{project_name}/pages/4_DBSCAN_Clustering.py",
    f"{project_name}/pages/5_Anomaly_Visualization.py",
    f"{project_name}/pages/6_Fraud_Insights.py",

    f"{project_name}/utils/data_loader.py",
    f"{project_name}/utils/preprocessing.py",
    f"{project_name}/utils/clustering.py",
    f"{project_name}/utils/visualization.py",

    f"{project_name}/datasets/transactions.csv",
    f"{project_name}/outputs/fraud_analysis.csv",

    f"{project_name}/requirements.txt",
    f"{project_name}/README.md"
]

print("\nCreating SecurePay_AI Project Structure...\n")

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"✓ Folder Created: {folder}")

for file in files:
    with open(file, "w", encoding="utf-8") as f:
        pass
    print(f"✓ File Created: {file}")

print("\n🎉 SecurePay_AI Project Structure Created Successfully!")