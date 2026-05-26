from flask import Flask, render_template, request, jsonify
import torch
from transformers import BertTokenizer, BertForSequenceClassification

#  IMPORT UPDATED GMAIL FUNCTION
from gmail_reader import read_latest_emails

app = Flask(__name__)

#  Load trained BERT model
MODEL_PATH = "saved_model"
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()


#  Prediction function
def predict_text(text):
    inputs = tokenizer(
        text,
        padding=True,
        truncation=True,
        max_length=128,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()

    return "Phishing" if pred == 1 else "Legitimate"


#  Home page (manual text check)
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    text = ""

    if request.method == "POST":
        text = request.form["message"]
        result = predict_text(text)

    return render_template("index.html", result=result, text=text)


#  GMAIL SCAN (MULTI-USER)
@app.route("/gmail")
def gmail_scan():
    emails, user_email = read_latest_emails(5)

    results = []
    for mail in emails:
        prediction = predict_text(mail["body"])
        results.append({
            "subject": mail["subject"],
            "from": mail["from"],
            "prediction": prediction
        })

    return render_template(
        "gmail.html",
        results=results,
        user=user_email
    )


#  API endpoint (optional)
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = data.get("text", "")
    prediction = predict_text(text)

    return jsonify({
        "input": text,
        "prediction": prediction
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
