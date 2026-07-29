import pandas as pd

df = pd.read_csv("data/creditcard.csv")

df = df.sort_values(["Amount", "Time"]).reset_index(drop=True)

df["prev_amount"] = df["Amount"].shift(1)
df["prev_time"] = df["Time"].shift(1)
df["time_diff"] = df["Time"] - df["prev_time"]

df["possible_duplicate"] = (df["Amount"] == df["prev_amount"]) & (df["time_diff"] <= 60) & (df["time_diff"] >= 0)

duplicate_count = df["possible_duplicate"].sum()
duplicate_and_fraud = df[(df["possible_duplicate"] == True) & (df["Class"] == 1)]

print(f"Possible duplicate transactions found: {duplicate_count}")
print(f"Of those, confirmed fraud: {len(duplicate_and_fraud)}")

duplicates_df = df[df["possible_duplicate"] == True]
duplicates_df.to_csv("output/possible_duplicates.csv", index=False)
print("Saved to output/possible_duplicates.csv")

print("\nMost common transaction amounts:")
print(df["Amount"].value_counts().head(10))

print(f"\nTotal unique amounts in dataset: {df['Amount'].nunique()}")
print(f"Total transactions: {len(df)}")

with open("output/duplicate_detection_notes.txt", "w") as f:
    f.write("DUPLICATE PAYMENT DETECTION -- LIMITATION NOTE\n")
    f.write("================================================\n\n")
    f.write(f"Initial check flagged {duplicate_count} transactions as possible\n")
    f.write("duplicates (same amount, within 60 seconds of each other).\n\n")
    f.write("However, this figure is misleading and should not be presented\n")
    f.write("as genuine duplicate fraud. Investigation showed common round\n")
    f.write("amounts (e.g. $1.00) appear over 13,000 times across the dataset,\n")
    f.write("from unrelated cardholders. With this many coincidental repeats\n")
    f.write("across a high-volume 2-day period, most 'duplicates' found are\n")
    f.write("statistical coincidence, not real repeated charges.\n\n")
    f.write("ROOT CAUSE: this dataset does not include a cardholder or account\n")
    f.write("ID field (anonymized for privacy), which is the field genuinely\n")
    f.write("required to detect 'the same person charged twice.' Without it,\n")
    f.write("amount + time proximity alone cannot reliably distinguish real\n")
    f.write("duplicate fraud from coincidental overlap.\n\n")
    f.write("CONCLUSION: duplicate-payment detection, as commonly implemented\n")
    f.write("in real fraud systems, requires an account/cardholder identifier.\n")
    f.write("This limitation is specific to this anonymized dataset, not to\n")
    f.write("the detection technique itself -- on data that includes a proper\n")
    f.write("account ID (e.g. a real client's transaction records), this same\n")
    f.write("method would be genuinely effective.\n")

print("Limitation notes saved to output/duplicate_detection_notes.txt")