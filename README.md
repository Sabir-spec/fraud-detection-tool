<<<<<<< HEAD
# Transaction Fraud Detection Tool

A Python tool that identifies likely fraudulent transactions using
statistical outlier detection, validated against a real, labeled
fraud dataset.
## Dataset

This project uses the real Kaggle "Credit Card Fraud Detection" dataset
(284,807 transactions), which is too large to include directly in this
repository (150MB+, exceeds GitHub's 100MB file size limit). To run this
project yourself, download it from:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
and place it at `data/creditcard.csv`.

## What it does

- Analyzes 284,807 real, anonymized credit card transactions with
  confirmed fraud labels (492 genuine frauds, 0.172% of the dataset)
- Flags transactions whose behavioral pattern features are
  statistically extreme (3+ standard deviations from normal across
  3 or more features)
- Validated results against real fraud labels: 83.13% recall (catches
  83% of actual fraud), 5.07% precision (expected and normal for rare-
  event detection -- reduces 284,807 transactions to 8,071 for review)
- Includes an honest investigation of a duplicate-payment detection
  approach, documenting why it's unreliable on this specific anonymized
  dataset (no cardholder ID field) rather than presenting a misleading
  result

## Project structurefraud-detection-tool/
data/
creditcard.csv - real labeled transaction data
output/
fraud_report.txt - methodology + results summary
top_50_flagged_transactions.csv - sample of flagged transactions
recall_comparison_chart.png - before/after detection method chart
duplicate_detection_notes.txt - documented limitation finding
src/
detect_fraud.py - main outlier detection engine
detect_duplicates.py - duplicate payment investigation
make_fraud_chart.py - generates comparison chart
requirements.txt
README.md## How to run it

1. Create and activate a virtual environment:

py -m venv venv
.\venv\Scripts\Activate.ps1

2. Install dependencies:

pip install -r requirements.txt

3. Run the detection pipeline:

python src/detect_fraud.py
python src/detect_duplicates.py
python src/make_fraud_chart.py

4. Results land in the `output/` folder.

## Methodology and key finding

An initial approach flagging transactions with unusually large amounts
caught only 2.2% of real fraud, because investigation showed fraud in
this dataset skews toward *smaller* transaction amounts (median $9.25
vs. $22.00 for normal transactions) -- consistent with real-world
card-testing fraud. Switching to a multi-feature behavioral outlier
score (checking all 28 anonymized pattern features per transaction)
raised recall to 83.13%.

This tool is intended as a first-pass filter to reduce manual fraud
review workload, not as a final fraud determination -- consistent with
how rule-based/statistical detection is used in real fraud teams.
=======
# fraud-detection-tool
Statistical fraud detection engine validated against real labeled transaction data
>>>>>>> 5038beeac01da2709b91d83a9969db5d7166e109
