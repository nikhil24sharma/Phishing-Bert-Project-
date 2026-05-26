print("🚀 Training script started")

import pandas as pd
import torch
from torch.utils.data import DataLoader, TensorDataset
from transformers import BertTokenizer, BertForSequenceClassification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

email_df = pd.read_csv("data/final_phishing_dataset.csv")
website_df = pd.read_csv("data/final_phishing_dataset.csv")

df = pd.concat([email_df, website_df], ignore_index=True)

texts = df["text"].tolist()
labels = df["label"].tolist()

print("📄 Total samples:", len(texts))

train_texts, test_texts, train_labels, test_labels = train_test_split(
    texts, labels, test_size=0.2, random_state=42
)

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

train_encodings = tokenizer(
    train_texts,
    padding=True,
    truncation=True,
    max_length=128,
    return_tensors="pt"
)

train_labels_tensor = torch.tensor(train_labels)

train_dataset = TensorDataset(
    train_encodings["input_ids"],
    train_encodings["attention_mask"],
    train_labels_tensor
)

train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
model = BertForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=2
)

optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)

model.train()
for epoch in range(4):
    print(f"🔁 Epoch {epoch + 1}")
    for batch in train_loader:
        input_ids, attention_mask, batch_labels = batch

        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            labels=batch_labels
        )

        loss = outputs.loss
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

model.eval()

all_encodings = tokenizer(
    texts,
    padding=True,
    truncation=True,
    max_length=128,
    return_tensors="pt"
)

true_labels = torch.tensor(labels)

with torch.no_grad():
    outputs = model(
        input_ids=all_encodings["input_ids"],
        attention_mask=all_encodings["attention_mask"]
    )

logits = outputs.logits
full_preds = torch.argmax(logits, dim=1)

print("Predictions count:", len(full_preds))
print("Labels count:", len(true_labels))

accuracy = accuracy_score(true_labels.tolist(), full_preds.tolist())
print(f"\n🎯 Model Accuracy: {accuracy * 100:.2f}%")
