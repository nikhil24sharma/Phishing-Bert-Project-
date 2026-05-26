print("🔍 Phishing Detection Script Started")

import torch
from transformers import BertTokenizer, BertForSequenceClassification

model = BertForSequenceClassification.from_pretrained("saved_model")
tokenizer = BertTokenizer.from_pretrained("saved_model")

model.eval() 

def predict_phishing(text):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        prediction = torch.argmax(logits, dim=1).item()

    return "🚨 Phishing" if prediction == 1 else "✅ Legitimate"

samples = [
    "Urgent! Verify your bank account now",
    "Meeting scheduled tomorrow at 10 AM",
    "Click here to reset your password immediately",
    "Welcome to the official university portal"
]

print("\n📊 Prediction Results:")
for text in samples:
    print(f"\nText: {text}")
    print("Prediction:", predict_phishing(text))

