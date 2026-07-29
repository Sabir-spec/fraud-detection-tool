import pandas as pd

df = pd.read_csv("data/creditcard.csv")

print(df.shape)
print(df["Class"].value_counts())

feature_cols = [f"V{i}" for i in range(1, 29)]

z_scores = pd.DataFrame()
for col in feature_cols:
    mean = df[col].mean()
    std = df[col].std()
    z_scores[col] = (df[col] - mean) / std

df["max_abs_z"] = z_scores.abs().max(axis=1)
df["num_features_over_3std"] = (z_scores.abs() > 3).sum(axis=1)

df["flagged"] = df["num_features_over_3std"] >= 3

print(f"\nTotal flagged transactions: {df['flagged'].sum()}")
print(f"Total actual frauds (Class=1): {(df['Class'] == 1).sum()}")

flagged_and_fraud = df[(df["flagged"] == True) & (df["Class"] == 1)]
print(f"Flagged transactions that are ACTUALLY fraud: {len(flagged_and_fraud)}")

precision = len(flagged_and_fraud) / df["flagged"].sum() * 100
recall = len(flagged_and_fraud) / (df["Class"] == 1).sum() * 100
print(f"\nPrecision (of flagged, % actually fraud): {precision:.2f}%")
print(f"Recall (of real fraud, % caught): {recall:.2f}%")

df.to_csv("output/flagged_transactions.csv", index=False)
print("\nSaved to output/flagged_transactions.csv")

flagged_df = df[df["flagged"] == True].sort_values("num_features_over_3std", ascending=False)

with open("output/fraud_report.txt", "w") as f:
    f.write("FRAUD DETECTION REPORT\n")
    f.write("=======================\n\n")
    f.write(f"Total transactions analyzed: {len(df)}\n")
    f.write(f"Total flagged for review: {df['flagged'].sum()}\n")
    f.write(f"Confirmed frauds in flagged set: {len(flagged_and_fraud)}\n")
    f.write(f"Precision: {precision:.2f}%\n")
    f.write(f"Recall: {recall:.2f}%\n\n")
    f.write("METHODOLOGY:\n")
    f.write("Each transaction's 28 behavioral pattern features (V1-V28) were\n")
    f.write("compared against the dataset's overall mean and standard deviation\n")
    f.write("for each feature. Transactions with 3 or more features showing\n")
    f.write("statistically extreme values (more than 3 standard deviations from\n")
    f.write("normal) were flagged for manual review.\n\n")
    f.write("NOTE: This tool is designed as a first-pass filter to reduce manual\n")
    f.write("review workload, not as a final fraud determination. An initial\n")
    f.write("amount-based approach was tested first and found ineffective\n")
    f.write("(only 2.2% recall), since fraud in this dataset tends toward\n")
    f.write("smaller transaction amounts, not larger ones -- consistent with\n")
    f.write("real-world card-testing fraud patterns.\n")

flagged_df.head(50).to_csv("output/top_50_flagged_transactions.csv", index=False)
print("Report saved to output/fraud_report.txt")
print("Top 50 flagged transactions saved to output/top_50_flagged_transactions.csv")