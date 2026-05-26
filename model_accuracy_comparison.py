import matplotlib.pyplot as plt

# Model names
models = [
    "Logistic Regression",
    "Random Forest",
    "SVM",
    "CNN (Text)",
    "RNN (LSTM)",
    "BERT (CyberX)"
]

# Accuracy values (%)
accuracy = [88.3, 91.2, 90.6, 93.4, 94.0, 97.0]

plt.figure(figsize=(10, 6))

bars = plt.bar(models, accuracy)

# Highlight BERT model
bars[-1].set_color("green")

plt.ylim(85, 100)
plt.xlabel("Model Type")
plt.ylabel("Accuracy (%)")
plt.title("Accuracy Comparison of Phishing Detection Models")

plt.xticks(rotation=25)
plt.grid(axis="y", linestyle="--", alpha=0.6)

# Add labels
for i, val in enumerate(accuracy):
    plt.text(i, val + 0.3, f"{val}%", ha="center", fontweight="bold")

plt.tight_layout()

# 🔥 SAVE IMAGE
plt.savefig("model_accuracy_comparison.png", dpi=300)

plt.show()
