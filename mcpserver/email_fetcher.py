import os
import json
import base64
from email.mime.text import MIMEText
from mcpserver.gmail_auth import get_gmail_service

def get_emails_by_label(service, user_id='me', label_ids=['INBOX'], max_results=10):
    """
    Fetches emails with specific labels.
    Args:
        service: Authorized Gmail API service instance.
        user_id: User's email address. The special value "me"
                 can be used to indicate the authenticated user.
        label_ids: List of label IDs to filter emails.
        max_results: Maximum number of emails to retrieve.
    Returns:
        A list of email messages.
    """
    try:
        response = service.users().messages().list(userId=user_id,
                                                   labelIds=label_ids,
                                                   maxResults=max_results).execute()
        messages = []
        if 'messages' in response:
            messages.extend(response['messages'])

        while 'nextPageToken' in response:
            page_token = response['nextPageToken']
            response = service.users().messages().list(userId=user_id,
                                                       labelIds=label_ids,
                                                       maxResults=max_results,
                                                       pageToken=page_token).execute()
            if 'messages' in response:
                messages.extend(response['messages'])
        return messages
    except Exception as e:
        print(f"An error occurred while fetching emails: {e}")
        return []

def get_email_content(service, user_id, msg_id):
    """
    Get the full content of an email message.
    Args:
        service: Authorized Gmail API service instance.
        user_id: User's email address.
        msg_id: ID of the email message.
    Returns:
        A dictionary containing the email content (headers, body).
    """
    try:
        message = service.users().messages().get(userId=user_id, id=msg_id, format='full').execute()
        return message
    except Exception as e:
        print(f"An error occurred while getting email content: {e}")
        return None

def parse_email_payload(message):
    """
    Parses the payload of a Gmail message to extract relevant parts.
    Args:
        message: The raw message object from Gmail API.
    Returns:
        A dictionary with parsed email data (subject, sender, body).
    """
    headers = message['payload']['headers']
    subject = next(header['value'] for header in headers if header['name'] == 'Subject')
    sender = next(header['value'] for header in headers if header['name'] == 'From')

    body = ""
    if 'parts' in message['payload']:
        for part in message['payload']['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                break
            elif part['mimeType'] == 'text/html' and 'data' in part['body']:
                # Optionally handle HTML, but for simplicity, we prioritize plain text
                if not body: # Only use HTML if plain text wasn't found
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
    elif 'data' in message['payload']['body']:
        body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode('utf-8')

    return {
        'id': message['id'],
        'threadId': message['threadId'],
        'subject': subject,
        'sender': sender,
        'body': body
    }

def save_email_to_file(email_data, directory="saved_mails"):
    """
    Saves parsed email data to a JSON file.
    Args:
        email_data: Dictionary containing parsed email information.
        directory: The directory where emails will be saved.
    """
    os.makedirs(directory, exist_ok=True)
    file_path = os.path.join(directory, f"{email_data['id']}.json")
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(email_data, f, ensure_ascii=False, indent=4)
        print(f"Email '{email_data['subject']}' saved to {file_path}")
    except Exception as e:
        print(f"Error saving email {email_data['id']}: {e}")

if __name__ == '__main__':
    # Example usage:
    service = get_gmail_service()
    if service:
        print("Fetching emails with label 'MCP_mail'...")
        # Use the Label ID instead of the name
        emails = get_emails_by_label(service, label_ids=['Label_6758142555365825936'], max_results=5) # Modified line

        if emails:
            print(f"Found {len(emails)} emails.")
            for email in emails:
                full_message = get_email_content(service, 'me', email['id'])
                if full_message:
                    parsed_email = parse_email_payload(full_message)
                    save_email_to_file(parsed_email)
                    print(f"Subject: {parsed_email['subject']}")
                    print(f"From: {parsed_email['sender']}")
                    print(f"Body (excerpt): {parsed_email['body'][:200]}...")
                    print("-" * 50)
        else:
            print("No emails found with the label 'MCP_mail'.")
    else:
        print("Failed to get Gmail service. Please check authentication.")
