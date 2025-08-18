#!/usr/bin/env python3
"""
Gmail API Integration for Email Reply Draft Agent
Provides functionality to read emails from Gmail and send replies.
"""

import os
import logging
import base64
import email
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import json

# Gmail API imports
try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    GMAIL_AVAILABLE = True
except ImportError:
    GMAIL_AVAILABLE = False
    logging.warning("Gmail API libraries not available. Install with: pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client")

# Configure logging with lazy % formatting
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GmailIntegration:
    """Gmail API integration for email operations"""
    
    def __init__(self, credentials_path: str = None, token_path: str = None):
        """Initialize Gmail integration"""
        self.credentials_path = credentials_path or "credentials.json"
        self.token_path = token_path or "token.json"
        self.service = None
        self.creds = None
        
        # Gmail API scopes
        self.SCOPES = [
            'https://www.googleapis.com/auth/gmail.readonly',
            'https://www.googleapis.com/auth/gmail.send',
            'https://www.googleapis.com/auth/gmail.modify'
        ]
    
    def authenticate(self) -> bool:
        """Authenticate with Gmail API"""
        try:
            if not GMAIL_AVAILABLE:
                logger.error("Gmail API libraries not available")
                return False
            
            # Check if token exists
            if os.path.exists(self.token_path):
                self.creds = Credentials.from_authorized_user_file(self.token_path, self.SCOPES)
            
            # If no valid credentials, get new ones
            if not self.creds or not self.creds.valid:
                if self.creds and self.creds.expired and self.creds.refresh_token:
                    self.creds.refresh(Request())
                else:
                    if not os.path.exists(self.credentials_path):
                        logger.error("Credentials file not found: %s", self.credentials_path)
                        return False
                    
                    flow = InstalledAppFlow.from_client_secrets_file(self.credentials_path, self.SCOPES)
                    self.creds = flow.run_local_server(port=0)
                
                # Save credentials
                with open(self.token_path, 'w') as token:
                    token.write(self.creds.to_json())
            
            # Build service
            self.service = build('gmail', 'v1', credentials=self.creds)
            logger.info("Gmail authentication successful")
            return True
            
        except Exception as e:
            logger.error("Gmail authentication failed: %s", str(e))
            return False
    
    def list_emails(self, max_results: int = 10, query: str = None) -> List[Dict[str, Any]]:
        """List emails from Gmail"""
        try:
            if not self.service:
                if not self.authenticate():
                    return []
            
            # Build query
            if not query:
                query = "is:unread"  # Default to unread emails
            
            # Get messages
            results = self.service.users().messages().list(
                userId='me', 
                q=query, 
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for message in messages:
                email_data = self.get_email_details(message['id'])
                if email_data:
                    emails.append(email_data)
            
            logger.info("Retrieved %d emails from Gmail", len(emails))
            return emails
            
        except Exception as e:
            logger.error("Error listing emails: %s", str(e))
            return []
    
    def get_email_details(self, message_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a specific email"""
        try:
            if not self.service:
                return None
            
            message = self.service.users().messages().get(
                userId='me', 
                id=message_id, 
                format='full'
            ).execute()
            
            # Extract headers
            headers = message['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
            date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Unknown Date')
            
            # Extract body
            body = self._extract_email_body(message['payload'])
            
            email_data = {
                'id': message_id,
                'subject': subject,
                'sender': sender,
                'date': date,
                'body': body,
                'snippet': message.get('snippet', ''),
                'labels': message.get('labelIds', [])
            }
            
            return email_data
            
        except Exception as e:
            logger.error("Error getting email details: %s", str(e))
            return None
    
    def _extract_email_body(self, payload: Dict[str, Any]) -> str:
        """Extract email body from payload"""
        try:
            if 'body' in payload and payload['body'].get('data'):
                return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
            
            if 'parts' in payload:
                for part in payload['parts']:
                    if part['mimeType'] == 'text/plain':
                        if part['body'].get('data'):
                            return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    elif part['mimeType'] == 'text/html':
                        if part['body'].get('data'):
                            return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
            
            return "Body not available"
            
        except Exception as e:
            logger.error("Error extracting email body: %s", str(e))
            return "Error reading body"
    
    def send_reply(self, original_message_id: str, reply_text: str, subject: str = None) -> bool:
        """Send a reply to an email"""
        try:
            if not self.service:
                if not self.authenticate():
                    return False
            
            # Get original message details
            original_message = self.service.users().messages().get(
                userId='me', 
                id=original_message_id, 
                format='metadata'
            ).execute()
            
            # Extract headers
            headers = original_message['payload']['headers']
            original_subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
            original_sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
            
            # Create reply subject
            if not subject:
                if not original_subject.startswith('Re:'):
                    subject = f"Re: {original_subject}"
                else:
                    subject = original_subject
            
            # Create message
            message = self._create_message(
                to=original_sender,
                subject=subject,
                body=reply_text,
                thread_id=original_message.get('threadId')
            )
            
            # Send message
            sent_message = self.service.users().messages().send(
                userId='me', 
                body=message
            ).execute()
            
            logger.info("Reply sent successfully: %s", sent_message['id'])
            return True
            
        except Exception as e:
            logger.error("Error sending reply: %s", str(e))
            return False
    
    def _create_message(self, to: str, subject: str, body: str, thread_id: str = None) -> Dict[str, Any]:
        """Create a Gmail message"""
        try:
            message = email.mime.text.MIMEText(body)
            message['to'] = to
            message['subject'] = subject
            
            if thread_id:
                message['In-Reply-To'] = thread_id
                message['References'] = thread_id
            
            raw = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
            
            return {
                'raw': raw,
                'threadId': thread_id
            }
            
        except Exception as e:
            logger.error("Error creating message: %s", str(e))
            return {}
    
    def mark_as_read(self, message_id: str) -> bool:
        """Mark an email as read"""
        try:
            if not self.service:
                return False
            
            self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            
            logger.info("Email marked as read: %s", message_id)
            return True
            
        except Exception as e:
            logger.error("Error marking email as read: %s", str(e))
            return False
    
    def search_emails(self, query: str, max_results: int = 20) -> List[Dict[str, Any]]:
        """Search emails with custom query"""
        try:
            if not self.service:
                if not self.authenticate():
                    return []
            
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for message in messages:
                email_data = self.get_email_details(message['id'])
                if email_data:
                    emails.append(email_data)
            
            logger.info("Search returned %d emails", len(emails))
            return emails
            
        except Exception as e:
            logger.error("Error searching emails: %s", str(e))
            return []
    
    def get_email_statistics(self) -> Dict[str, Any]:
        """Get email statistics"""
        try:
            if not self.service:
                if not self.authenticate():
                    return {}
            
            # Get profile
            profile = self.service.users().getProfile(userId='me').execute()
            
            # Get labels
            labels = self.service.users().labels().list(userId='me').execute()
            
            # Count emails by label
            label_counts = {}
            for label in labels.get('labels', []):
                if label['type'] == 'user':
                    label_counts[label['name']] = label.get('messagesTotal', 0)
            
            stats = {
                'email_address': profile.get('emailAddress', 'Unknown'),
                'total_messages': profile.get('messagesTotal', 0),
                'threads_total': profile.get('threadsTotal', 0),
                'label_counts': label_counts,
                'last_updated': datetime.now().isoformat()
            }
            
            return stats
            
        except Exception as e:
            logger.error("Error getting email statistics: %s", str(e))
            return {}

def create_gmail_credentials_template():
    """Create a template for Gmail API credentials"""
    template = {
        "installed": {
            "client_id": "YOUR_CLIENT_ID.apps.googleusercontent.com",
            "project_id": "your-project-id",
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
            "client_secret": "YOUR_CLIENT_SECRET",
            "redirect_uris": ["urn:ietf:wg:oauth:2.0:oob", "http://localhost"]
        }
    }
    
    with open('credentials_template.json', 'w') as f:
        json.dump(template, f, indent=2)
    
    logger.info("Gmail credentials template created: credentials_template.json")

if __name__ == "__main__":
    # Create credentials template if running directly
    create_gmail_credentials_template()
    print("Gmail API integration module loaded successfully!")
    print("To use Gmail integration:")
    print("1. Create a Google Cloud Project")
    print("2. Enable Gmail API")
    print("3. Create OAuth 2.0 credentials")
    print("4. Download credentials as 'credentials.json'")
    print("5. Place in the same directory as this script")
