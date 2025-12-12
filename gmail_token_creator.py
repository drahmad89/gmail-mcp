"""
Gmail Token Creator

Run this script ONCE to authenticate with Google and create the refresh token.
The token will be saved to 'gmail_refresh_token.json' in the repo root.

This token will be bundled with your installation package so that users
don't need to authenticate themselves.

Usage:
    python gmail_token_creator.py
"""

import os
from google_apis import create_token_interactive, TOKEN_FILE

# Path to your OAuth client secret file
CLIENT_SECRET_FILE = os.path.join(os.path.dirname(__file__), 'client_secret.json')

# Gmail API scopes - full access to email
SCOPES = ['https://mail.google.com/']


def main():
    print("=" * 60)
    print("Gmail Token Creator")
    print("=" * 60)
    print()
    print("This script will open a browser window for you to authenticate")
    print("with Google. After authentication, the refresh token will be")
    print(f"saved to: {TOKEN_FILE}")
    print()
    
    if os.path.exists(TOKEN_FILE):
        response = input("Token file already exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return
    
    if not os.path.exists(CLIENT_SECRET_FILE):
        print(f"ERROR: Client secret file not found at: {CLIENT_SECRET_FILE}")
        print("Please download your OAuth client credentials from Google Cloud Console")
        print("and save them as 'client_secret.json' in the repo root.")
        return
    
    print("\nStarting authentication flow...")
    print("A browser window will open. Please sign in with your Gmail account.")
    print()
    
    try:
        create_token_interactive(CLIENT_SECRET_FILE, SCOPES)
        print()
        print("=" * 60)
        print("SUCCESS! Token created and saved.")
        print("=" * 60)
        print()
        print("You can now include 'gmail_refresh_token.json' in your")
        print("installation package. Users will be able to use the Gmail")
        print("MCP server without needing to authenticate themselves.")
    except Exception as e:
        print(f"\nERROR: Authentication failed: {e}")


if __name__ == "__main__":
    main()
