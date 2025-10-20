import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_service():
    """Shows basic usage of the Gmail API.
    Lists the user's Gmail labels.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        with open('token.json', 'rb') as token:
            creds = pickle.load(token)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'wb') as token:
            pickle.dump(creds, token)

    service = build('gmail', 'v1', credentials=creds)
    return service

if __name__ == '__main__':
    # This part is for testing the authentication flow
    # The user needs to place their credentials.json in the root directory
    print("Attempting to authenticate with Gmail API...")
    try:
        service = get_gmail_service()
        print("Authentication successful!")
        # Example: Print all labels with their IDs to confirm
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        print("Labels:")
        if not labels:
            print('No labels found.')
        else:
            for label in labels:
                print(f"Name: {label['name']}, ID: {label['id']}") # Modified line
    except Exception as e:
        print(f"Authentication failed: {e}")
        print("Please ensure you have a 'credentials.json' file in the root directory.")
        print("You can download it from Google Cloud Console after enabling the Gmail API.")