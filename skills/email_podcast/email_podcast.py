#!/usr/bin/env python3
"""
Email-to-Podcast Skill
Convert newsletters and emails into podcast episodes
"""

import os
import re
import json
import hashlib
import requests
from datetime import datetime
from pathlib import Path
from email.mime.text import MIMEText
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

class EmailPodcaster:
    def __init__(self, config_path=None):
        self.config_path = config_path or os.path.expanduser("~/.config/email_podcast/config.json")
        self.load_config()
        self.scopes = ['https://www.googleapis.com/auth/gmail.readonly']
        self.service = None
        
    def load_config(self):
        """Load configuration"""
        if os.path.exists(self.config_path):
            with open(self.config_path) as f:
                self.config = json.load(f)
        else:
            self.config = {
                "tts_provider": "openclaw",  # or "elevenlabs"
                "chunk_size": 4000,  # TTS char limit
                "output_dir": "~/podcasts",
                "senders": [],  # List of allowed sender emails
                "delivery": {
                    "method": "whatsapp",  # or "signal"
                    "recipient": ""
                }
            }
    
    def save_config(self):
        """Save configuration"""
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def authenticate_gmail(self):
        """Authenticate with Gmail API"""
        creds = None
        token_path = os.path.expanduser("~/.config/email_podcast/token.json")
        credentials_path = os.path.expanduser("~/.config/email_podcast/credentials.json")
        
        if os.path.exists(token_path):
            creds = Credentials.from_authorized_user_file(token_path, self.scopes)
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(credentials_path):
                    print(f"❌ Gmail credentials not found at {credentials_path}")
                    print("Please download from Google Cloud Console")
                    return False
                flow = InstalledAppFlow.from_client_secrets_file(
                    credentials_path, self.scopes)
                creds = flow.run_local_server(port=0)
            
            with open(token_path, 'w') as token:
                token.write(creds.to_json())
        
        self.service = build('gmail', 'v1', credentials=creds)
        return True
    
    def check_new_emails(self, sender_filter=None):
        """Check for new emails from allowed senders"""
        if not self.service:
            if not self.authenticate_gmail():
                return []
        
        query = "is:unread"
        if sender_filter:
            query += f" from:{sender_filter}"
        elif self.config.get("senders"):
            senders_query = " OR ".join([f"from:{s}" for s in self.config["senders"]])
            query += f" ({senders_query})"
        
        results = self.service.users().messages().list(
            userId='me', q=query, maxResults=10).execute()
        
        messages = results.get('messages', [])
        return messages
    
    def parse_email(self, msg_id):
        """Parse email content"""
        message = self.service.users().messages().get(
            userId='me', id=msg_id, format='full').execute()
        
        headers = message['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
        
        # Extract body
        body = ""
        if 'parts' in message['payload']:
            for part in message['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    body = part['body'].get('data', '')
                    break
                elif part['mimeType'] == 'text/html':
                    # Would need HTML parsing here
                    pass
        else:
            body = message['payload']['body'].get('data', '')
        
        # Decode base64
        import base64
        if body:
            body = base64.urlsafe_b64decode(body).decode('utf-8', errors='ignore')
        
        # Extract URLs
        urls = re.findall(r'https?://[^\s<>"{}|\\^`[\]]+', body)
        
        return {
            'id': msg_id,
            'subject': subject,
            'sender': sender,
            'body': body,
            'urls': urls,
            'timestamp': int(message['internalDate'])
        }
    
    def research_url(self, url, max_chars=2000):
        """Fetch and summarize URL content"""
        try:
            response = requests.get(url, timeout=10, headers={
                'User-Agent': 'Mozilla/5.0 (compatible; Bot/1.0)'
            })
            if response.status_code == 200:
                # Simple text extraction (could use better parser)
                text = response.text
                # Remove scripts and styles
                text = re.sub(r'<script[^>]*>.*?</script>', '', text, flags=re.DOTALL)
                text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL)
                # Extract text from HTML
                text = re.sub(r'<[^>]+>', ' ', text)
                text = re.sub(r'\s+', ' ', text).strip()
                return text[:max_chars]
        except Exception as e:
            print(f"⚠️  Failed to fetch {url}: {e}")
        return None
    
    def generate_script(self, email_data, research_results=None):
        """Generate podcast script from email content"""
        script = f"今日简报：{email_data['subject']}\n\n"
        
        # Clean up body text
        body = email_data['body']
        # Remove excessive whitespace
        body = re.sub(r'\n\s*\n', '\n\n', body)
        body = body[:3000]  # Limit body length
        
        script += body
        
        # Add research context
        if research_results:
            script += "\n\n相关链接深度内容：\n"
            for url, content in research_results.items():
                if content:
                    script += f"\n来自 {url} 的补充信息：\n{content[:500]}\n"
        
        script += "\n\n简报结束。"
        return script
    
    def split_into_chunks(self, text, chunk_size=4000):
        """Split text into TTS-friendly chunks"""
        chunks = []
        while len(text) > chunk_size:
            # Find a good breaking point (period or newline)
            break_point = text[:chunk_size].rfind('. ')
            if break_point == -1:
                break_point = text[:chunk_size].rfind('\n')
            if break_point == -1:
                break_point = chunk_size
            
            chunks.append(text[:break_point + 1].strip())
            text = text[break_point + 1:].strip()
        
        if text:
            chunks.append(text)
        
        return chunks
    
    def text_to_speech(self, text, output_path):
        """Convert text to speech using available TTS"""
        # For OpenClaw TTS, we'd call the tts tool
        # For ElevenLabs, use their API
        
        if self.config.get("tts_provider") == "elevenlabs":
            return self._tts_elevenlabs(text, output_path)
        else:
            return self._tts_openclaw(text, output_path)
    
    def _tts_elevenlabs(self, text, output_path):
        """ElevenLabs TTS implementation"""
        api_key = self.config.get("elevenlabs_api_key")
        voice_id = self.config.get("elevenlabs_voice_id", "21m00Tcm4TlvDq8ikWAM")
        
        if not api_key:
            print("❌ ElevenLabs API key not configured")
            return False
        
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": api_key
        }
        data = {
            "text": text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.5
            }
        }
        
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                f.write(response.content)
            return True
        else:
            print(f"❌ ElevenLabs TTS failed: {response.status_code}")
            return False
    
    def _tts_openclaw(self, text, output_path):
        """OpenClaw TTS implementation"""
        # This would use the tts tool
        # For now, we'll save text for manual processing
        with open(output_path.replace('.mp3', '.txt'), 'w') as f:
            f.write(text)
        print(f"📝 Text saved to {output_path.replace('.mp3', '.txt')} for TTS processing")
        return True
    
    def combine_audio_files(self, audio_files, output_path):
        """Combine multiple audio files using ffmpeg"""
        if len(audio_files) == 1:
            os.rename(audio_files[0], output_path)
            return True
        
        # Create concat list file
        list_file = output_path.replace('.mp3', '_list.txt')
        with open(list_file, 'w') as f:
            for audio_file in audio_files:
                f.write(f"file '{audio_file}'\n")
        
        # Use ffmpeg to concatenate
        cmd = f"ffmpeg -y -f concat -safe 0 -i {list_file} -acodec libmp3lame -q:a 2 {output_path}"
        result = os.system(cmd)
        
        # Cleanup
        os.remove(list_file)
        for f in audio_files:
            os.remove(f)
        
        return result == 0
    
    def process_email(self, msg_id):
        """Process a single email into podcast"""
        print(f"📧 Processing email {msg_id}...")
        
        # Parse email
        email_data = self.parse_email(msg_id)
        print(f"   Subject: {email_data['subject']}")
        
        # Research URLs
        research_results = {}
        for url in email_data['urls'][:3]:  # Limit to 3 URLs
            print(f"   🔍 Researching: {url}")
            content = self.research_url(url)
            if content:
                research_results[url] = content
        
        # Generate script
        script = self.generate_script(email_data, research_results)
        
        # Split into chunks
        chunks = self.split_into_chunks(script)
        print(f"   📝 Split into {len(chunks)} chunks")
        
        # Generate audio for each chunk
        output_dir = os.path.expanduser(self.config.get("output_dir", "~/podcasts"))
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_files = []
        
        for i, chunk in enumerate(chunks):
            chunk_path = f"{output_dir}/chunk_{timestamp}_{i:03d}.mp3"
            print(f"   🔊 Generating audio chunk {i+1}/{len(chunks)}...")
            if self.text_to_speech(chunk, chunk_path):
                audio_files.append(chunk_path)
        
        # Combine audio files
        final_path = f"{output_dir}/podcast_{timestamp}.mp3"
        if audio_files:
            print(f"   🎵 Combining audio...")
            if self.combine_audio_files(audio_files, final_path):
                print(f"   ✅ Podcast saved: {final_path}")
                return final_path
        
        return None
    
    def run(self, sender_filter=None):
        """Main execution"""
        print("🎙️ Email-to-Podcast Skill")
        print("=" * 50)
        
        # Check for new emails
        print("📧 Checking for new emails...")
        messages = self.check_new_emails(sender_filter)
        
        if not messages:
            print("   No new emails found")
            return []
        
        print(f"   Found {len(messages)} new emails")
        
        podcasts = []
        for msg in messages:
            podcast_path = self.process_email(msg['id'])
            if podcast_path:
                podcasts.append(podcast_path)
                # Mark as read
                self.service.users().messages().modify(
                    userId='me', id=msg['id'],
                    body={'removeLabelIds': ['UNREAD']}).execute()
        
        print(f"\n✅ Generated {len(podcasts)} podcasts")
        return podcasts

def main():
    """CLI entry point"""
    import argparse
    parser = argparse.ArgumentParser(description='Email-to-Podcast Converter')
    parser.add_argument('--sender', help='Filter by sender email')
    parser.add_argument('--setup', action='store_true', help='Initial setup')
    args = parser.parse_args()
    
    podcaster = EmailPodcaster()
    
    if args.setup:
        print("🔧 Initial setup...")
        podcaster.save_config()
        print(f"Config saved to {podcaster.config_path}")
        print("\nNext steps:")
        print("1. Download Gmail credentials from Google Cloud Console")
        print("2. Save as ~/.config/email_podcast/credentials.json")
        print("3. Add sender emails to config")
        print("4. Run again to authenticate")
        return
    
    podcasts = podcaster.run(sender_filter=args.sender)
    
    if podcasts:
        print("\n🎵 Generated podcasts:")
        for p in podcasts:
            print(f"   - {p}")

if __name__ == "__main__":
    main()
