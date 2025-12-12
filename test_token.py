"""
Simple test script to verify the Gmail refresh token is working.

Run this after creating the token with gmail_token_creator.py to confirm
everything is set up correctly.

Usage:
    python test_token.py
"""

import os
import sys

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gmail_api import init_gmail_service, get_email_messages, get_email_message_details

CLIENT_FILE = os.path.join(os.path.dirname(__file__), 'client_secret.json')


def main():
    print("=" * 60)
    print("Gmail Token Test")
    print("=" * 60)
    print()
    
    # Step 1: Try to initialize the Gmail service
    print("[1/3] Initializing Gmail service...")
    try:
        service = init_gmail_service(CLIENT_FILE)
        print("      ✓ Gmail service initialized successfully!")
    except FileNotFoundError as e:
        print(f"      ✗ ERROR: {e}")
        print()
        print("Please run 'python gmail_token_creator.py' first to create the token.")
        return False
    except Exception as e:
        print(f"      ✗ ERROR: {e}")
        return False
    
    print()
    
    # Step 2: Try to fetch emails from inbox
    print("[2/3] Fetching latest 3 emails from inbox...")
    try:
        messages, next_page = get_email_messages(service, max_results=3)
        print(f"      ✓ Found {len(messages)} emails!")
    except Exception as e:
        print(f"      ✗ ERROR fetching emails: {e}")
        return False
    
    print()
    
    # Step 3: Get details of the first email
    print("[3/3] Getting details of the most recent email...")
    if messages:
        try:
            details = get_email_message_details(service, messages[0]['id'])
            if details:
                print("      ✓ Email details retrieved successfully!")
                print()
                print("-" * 60)
                print("Most Recent Email:")
                print("-" * 60)
                print(f"  From:    {details.get('sender', 'N/A')}")
                print(f"  Subject: {details.get('subject', 'N/A')}")
                print(f"  Date:    {details.get('date', 'N/A')}")
                print(f"  Snippet: {details.get('snippet', 'N/A')[:100]}...")
                print("-" * 60)
            else:
                print("      ✗ Could not get email details")
                return False
        except Exception as e:
            print(f"      ✗ ERROR getting email details: {e}")
            return False
    else:
        print("      (No emails in inbox to display)")
    
    print()
    print("=" * 60)
    print("✓ ALL TESTS PASSED - Token is working correctly!")
    print("=" * 60)
    print()
    print("Your Gmail MCP server is ready to use.")
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

