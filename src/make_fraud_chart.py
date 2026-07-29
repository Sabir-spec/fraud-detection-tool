import matplotlib.pyplot as plt

labels = ["Amount-Only\nApproach", "Multi-Feature\nApproach"]
recall_values = [2.2, 83.13]

plt.figure(figsize=(7, 5))
bars = plt.bar(labels, recall_values, color=["#c0392b", "#27ae60"])
plt.ylabel("Recall (% of real fraud caught)")
plt.title("Fraud Detection Recall: Amount-Only vs. Multi-Feature Approach")
plt.ylim(0, 100)

for bar, value in zip(bars, recall_values):
    plt.text(bar.get_x() + bar.get_width()/2, value + 2, f"{value}%", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("output/recall_comparison_chart.png")
plt.close()

print("Chart saved to output/recall_comparison_chart.png")