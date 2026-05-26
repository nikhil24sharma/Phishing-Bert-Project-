import pandas as pd
import torch
from transformers import BertTokenizer, BertForSequenceClassification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 🔹 Load dataset
df = pd.read_csv("data/final_phishing_dataset.csv")

texts = df["text"].astype(str).tolist()
labels = df["label"].tolist()

# 🔹 Train-test split
X_test, _, y_test, _ = train_test_split(
    texts, labels, test_size=0.2, random_state=42
)

# 🔹 Load trained BERT model
MODEL_PATH = "saved_model"
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()

predictions = []

# 🔹 Predict
with torch.no_grad():
    for text in X_test:
        inputs = tokenizer(
            text,
            padding=True,
            truncation=True,
            max_length=128,
            return_tensors="pt"
        )
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()
        predictions.append(pred)

# 🔹 Accuracy
accuracy = accuracy_score(y_test, predictions) * 100
print(f"✅ BERT Model Accuracy: {accuracy:.2f}%")
