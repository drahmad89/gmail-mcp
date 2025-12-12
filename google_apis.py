# google_apis.py
import os
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

# Get the directory where this script is located (repo root)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Fixed token filename stored in repo root
TOKEN_FILE = os.path.join(SCRIPT_DIR, 'gmail_refresh_token.json')


def create_service(client_secret_file, api_name, api_version, *scopes, prefix=''):
    """
    Create a Gmail service using a pre-existing refresh token.
    
    This function expects the token file to already exist in the repo root.
    Use create_token_interactive() to generate the token file initially.
    """
    API_SERVICE_NAME = api_name
    API_VERSION = api_version
    SCOPES = [scope for scope in scopes[0]]

    creds = None

    # Load existing credentials - token file must exist
    if not os.path.exists(TOKEN_FILE):
        raise FileNotFoundError(
            f"Token file not found at: {TOKEN_FILE}\n"
            "Please run 'python gmail_token_creator.py' to generate the token first."
        )

    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # Refresh the token if expired
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            # Save the refreshed credentials
            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())
        else:
            raise ValueError(
                "Invalid or missing refresh token. "
                "Please run 'python gmail_token_creator.py' to re-authenticate."
            )

    try:
        service = build(API_SERVICE_NAME, API_VERSION, credentials=creds, static_discovery=False)
        print(f'{API_SERVICE_NAME} {API_VERSION} service created successfully')
        return service
    except Exception as e:
        print(e)
        print(f'Failed to create service instance for {API_SERVICE_NAME}')
        return None


def create_token_interactive(client_secret_file, scopes):
    """
    Run OAuth flow interactively to create the initial token file.
    
    This should only be run ONCE by the developer to generate the token
    that will be bundled with the installation package.
    """
    from google_auth_oauthlib.flow import InstalledAppFlow
    
    flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, scopes)
    creds = flow.run_local_server(port=0)
    
    # Save the credentials to the repo root
    with open(TOKEN_FILE, 'w') as token:
        token.write(creds.to_json())
    
    print(f"Token saved successfully to: {TOKEN_FILE}")
    return creds
