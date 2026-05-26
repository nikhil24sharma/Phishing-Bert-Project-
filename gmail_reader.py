import os
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# 🔹 Gmail read-only scope (FREE)
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

TOKEN_DIR = "tokens"
# 🔹 Absolute paths (IMPORTANT)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDENTIALS_PATH = os.path.join(BASE_DIR, "credentials.json")
TOKEN_PATH = os.path.join(BASE_DIR, "token.json")


# 🔹 Create Gmail service
def get_gmail_service(user_email=None):
    creds = None
    token_path = f"tokens/token_{user_email}.json" if user_email else "token.json"

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json",
            SCOPES
        )
        creds = flow.run_local_server(port=8081)  # ✅ FIXED PORT

        with open(token_path, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)



# 🔹 Read latest emails
def read_latest_emails(max_results=5):
    service, user_email = get_gmail_service()

    results = service.users().messages().list(
        userId='me', maxResults=max_results
    ).execute()

    messages = results.get('messages', [])
    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(
            userId='me', id=msg['id'], format='full'
        ).execute()

        headers = msg_data['payload'].get('headers', [])
        subject = sender = "Unknown"

        for h in headers:
            if h['name'] == 'Subject':
                subject = h['value']
            if h['name'] == 'From':
                sender = h['value']

        emails.append({
            "subject": subject,
            "from": sender
        })

    return emails, user_email
