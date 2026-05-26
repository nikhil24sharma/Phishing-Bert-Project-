import pandas as pd
import random

phishing_intents = [
    "verify your account",
    "confirm your identity",
    "reset your password",
    "update your payment details",
    "unusual activity detected",
    "account will be suspended"
]

legit_intents = [
    "meeting scheduled",
    "project update",
    "assignment submission",
    "invoice attached",
    "team discussion",
    "weekly report"
]

email_templates = [
    "Urgent: {}",
    "Action required: {}",
    "Security alert: {}",
    "Important notice: {}",
    "{}. Please respond immediately."
]

website_templates = [
    "http://secure-{}.com/login",
    "http://{}.verify-account.net",
    "https://{}.official-portal.com",
    "http://{}.update-info.org",
]

data = []

# Generate phishing emails
for intent in phishing_intents:
    for temp in email_templates:
        data.append({
            "text": temp.format(intent),
            "label": 1,
            "type": "email"
        })

# Generate legit emails
for intent in legit_intents:
    for temp in email_templates:
        data.append({
            "text": temp.format(intent),
            "label": 0,
            "type": "email"
        })

# Generate phishing websites
for intent in phishing_intents:
    for temp in website_templates:
        data.append({
            "text": temp.format(intent.replace(" ", "-")),
            "label": 1,
            "type": "website"
        })

# Generate legit websites
for intent in legit_intents:
    data.append({
        "text": f"https://www.{intent.replace(' ', '')}.com",
        "label": 0,
        "type": "website"
    })

# Expand to 1000+
while len(data) < 1000:
    data.append(random.choice(data))

df = pd.DataFrame(data)
df = df.sample(frac=1).reset_index(drop=True)

df.to_csv("final_phishing_dataset.csv", index=False)

print("✅ Dataset ready")
print("📊 Total samples:", len(df))
