#!/usr/bin/env python3
"""
Email-to-Podcast Quick Start - For OpenClaw Users
Simplified version using OpenClaw's built-in TTS
"""

import os
import re
import json
import subprocess
from datetime import datetime
from pathlib import Path

class SimpleEmailPodcast:
    """Simplified email-to-podcast for OpenClaw integration"""
    
    def __init__(self):
        self.workspace = os.path.expanduser("~/.openclaw/workspace")
        self.output_dir = os.path.join(self.workspace, "podcasts")
        os.makedirs(self.output_dir, exist_ok=True)
    
    def extract_content(self, email_text):
        """Extract and clean email content"""
        # Remove email headers (everything before first blank line)
        parts = email_text.split('\n\n', 1)
        if len(parts) > 1:
            content = parts[1]
        else:
            content = email_text
        
        # Clean up
        content = re.sub(r'https?://\S+', '', content)  # Remove URLs for cleaner speech
        content = re.sub(r'\n\s*\n+', '\n\n', content)  # Normalize whitespace
        content = content.strip()
        
        return content[:4000]  # Limit for TTS
    
    def generate_script(self, subject, content):
        """Generate podcast-style script"""
        script = f"今日简报：{subject}\n\n{content}\n\n简报结束。"
        return script
    
    def save_for_tts(self, script, filename=None):
        """Save script for TTS processing"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"podcast_{timestamp}.txt"
        
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(script)
        
        return filepath
    
    def create_from_text(self, subject, email_text):
        """Create podcast from email text"""
        content = self.extract_content(email_text)
        script = self.generate_script(subject, content)
        filepath = self.save_for_tts(script)
        
        print(f"📝 Script saved: {filepath}")
        print(f"📊 Length: {len(script)} characters")
        
        return filepath

def demo():
    """Demo with sample content"""
    sample_email = """Subject: Daily Tech Briefing

Hello Angel,

Here's today's tech news:

1. OpenAI released GPT-5 with improved reasoning
2. Google announced new AI features for Workspace
3. A major security patch was released for Linux kernels

Stay informed!
"""
    
    converter = SimpleEmailPodcast()
    result = converter.create_from_text("每日科技简报", sample_email)
    
    print(f"\n✅ Demo podcast script created: {result}")
    print("\nTo generate audio, use OpenClaw's TTS tool with this text file.")

if __name__ == "__main__":
    demo()
