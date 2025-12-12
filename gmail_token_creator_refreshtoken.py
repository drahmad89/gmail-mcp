from __future__ import annotations
import json, os, pathlib
from typing import List
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES: List[str] = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/gmail.send",
]

CLIENT_SECRET_FILE = "client_secret.json"  # Desktop type
TOKEN_FILE = "token.json"                  # where we persist tokens

def get_credentials() -> Credentials:
    creds: Credentials | None = None

    # 1) Try loading existing tokens
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # 2) If no creds or scopes changed/invalid, run the browser flow once
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            # 2a) Access token expired → refresh silently (no browser)
            creds.refresh(Request())
        else:
            # 2b) First time (or no refresh token) → open browser
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
            # Force issuing a refresh_token on first grant
            creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")

        # 3) Persist tokens (includes refresh_token) for next runs
        pathlib.Path(TOKEN_FILE).write_text(creds.to_json())

    return creds

def main():
    creds = get_credentials()

    # Build Gmail & Calendar services
    gmail = build("gmail", "v1", credentials=creds)
    calendar = build("calendar", "v3", credentials=creds)

    me = gmail.users().getProfile(userId="me").execute()
    print("Authorized as:", me["emailAddress"])

if __name__ == "__main__":
    main()
