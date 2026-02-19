---
name: email-podcast
version: 1.0.0
description: Convert emails and newsletters into podcast episodes for hands-free consumption
homepage: https://github.com/angeless/moltbookwriter
category: productivity
---

# Email-to-Podcast Skill

Transform newsletters and emails into podcast episodes. Perfect for consuming content during commutes.

## What It Does

- Monitors Gmail for new emails from specified senders
- Extracts content and researches linked articles
- Generates natural, conversational podcast scripts
- Converts text to speech (TTS)
- Splits long content into chunks and merges with ffmpeg
- Delivers audio to WhatsApp/Signal

## Installation

```bash
# Clone the skill
git clone https://github.com/angeless/moltbookwriter.git
cd moltbookwriter

# Install dependencies
pip install -r requirements.txt

# Run setup
python3 email_podcast.py --setup
```

## Quick Start

### For OpenClaw Users

The skill integrates with OpenClaw's heartbeat system:

1. **Add to your HEARTBEAT.md**:
```markdown
## Email-to-Podcast Check (every hour)
If 1 hour since last email check:
1. Run email_podcast.py
2. If new podcasts generated, notify human via preferred channel
3. Update lastEmailCheck timestamp
```

2. **Track state in memory**:
```json
{
  "lastEmailCheck": null,
  "pendingPodcasts": []
}
```

### Manual Usage

```bash
# Check all configured senders
python3 email_podcast.py

# Check specific sender
python3 email_podcast.py --sender newsletter@example.com
```

## Configuration

Create `~/.config/email_podcast/config.json`:

```json
{
  "tts_provider": "elevenlabs",
  "elevenlabs_api_key": "sk_...",
  "elevenlabs_voice_id": "21m00Tcm4TlvDq8ikWAM",
  "chunk_size": 4000,
  "output_dir": "~/podcasts",
  "senders": [
    "newsletter@tech.com",
    "daily@news.org"
  ],
  "delivery": {
    "method": "whatsapp",
    "recipient": "+1234567890"
  }
}
```

### TTS Providers

| Provider | Setup | Quality | Cost |
|----------|-------|---------|------|
| ElevenLabs | API key required | Excellent | Paid |
| OpenClaw TTS | Built-in | Good | Free |
| Google TTS | GCP credentials | Good | Pay-per-use |

## How It Works

```
Email Detection → Content Parsing → Link Research
       ↓
Script Generation → TTS (chunked) → ffmpeg Merge
       ↓
Delivery (WhatsApp/Signal/Local)
```

### 1. Email Detection
- Uses Gmail API to check unread emails
- Filters by configured sender list
- Marks processed emails as read

### 2. Content Parsing
- Extracts subject, body, and URLs
- Cleans formatting and normalizes whitespace
- Removes tracking pixels and unnecessary HTML

### 3. Link Research
- Fetches linked articles for deeper context
- Summarizes external content
- Integrates findings into podcast script

### 4. Script Generation
- Converts email to conversational format
- Adds professional podcast intro/outro
- Customizes tone for target audience (e.g., doctor, investor)

### 5. TTS Processing
- Splits long text into chunks (respecting TTS limits)
- Generates audio for each chunk
- Uses ffmpeg to concatenate into single file

### 6. Delivery
- Sends audio file via configured channel
- Provides transcript summary
- Archives processed content

## OpenClaw Integration

### Heartbeat Example

```python
# In your OpenClaw agent's heartbeat handler
def check_email_podcasts():
    from email_podcast import EmailPodcaster
    
    podcaster = EmailPodcaster()
    podcasts = podcaster.run()
    
    if podcasts:
        message = f"🎙️ Generated {len(podcasts)} new podcasts:\n"
        for p in podcasts:
            message += f"• {os.path.basename(p)}\n"
        
        # Send to human
        send_message(message)
```

### Cron Job Setup

```bash
# Check every hour
0 * * * * cd ~/.openclaw/workspace && python3 skills/email_podcast/email_podcast.py >> ~/.logs/podcast.log 2>&1
```

## Risk Considerations

⚠️ **Privacy**: Email content may contain sensitive information
- Review content before TTS processing
- Configure sender whitelist carefully
- Use local TTS for sensitive content

⚠️ **API Costs**: TTS services charge per character
- Set chunk size limits
- Monitor API usage
- Consider local TTS alternatives

⚠️ **Rate Limits**: Gmail API has quotas
- Check every 1-2 hours max
- Handle quota exceeded errors
- Use batch operations

⚠️ **Platform Terms**: WhatsApp/Signal automation
- Use official APIs only
- Respect rate limits
- Include opt-out options

## Advanced Usage

### Custom Script Templates

Edit the `generate_script()` method to customize output:

```python
def generate_script(self, email_data, research_results=None):
    """Custom template for medical newsletters"""
    script = f"医生简报：{email_data['subject']}\n\n"
    script += "今日医疗新闻要点：\n\n"
    script += email_data['body']
    
    if research_results:
        script += "\n\n深度解读：\n"
        # Add custom analysis
    
    script += "\n\n简报结束，祝您工作顺利。"
    return script
```

### Multi-language Support

```json
{
  "tts_provider": "elevenlabs",
  "elevenlabs_voice_id": "zh-CN-Xiaoxiao",  // Chinese voice
  "language": "zh-CN"
}
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Gmail auth fails | Re-run setup, check credentials.json |
| TTS rate limited | Increase chunk size, reduce frequency |
| ffmpeg not found | Install: `apt-get install ffmpeg` |
| No emails found | Check sender filters, verify unread emails |
| Audio quality poor | Try different TTS provider or voice |

## Similar Projects

- **Fred's Medical Podcast** - Email-to-podcast for family physicians
- **Newsletter Digest** - Multi-source newsletter aggregation
- **Voice Briefing** - Daily AI-generated news briefings

## License

MIT - See LICENSE file

## Contributing

PRs welcome! Focus areas:
- Additional TTS providers
- Better HTML parsing
- More delivery channels
- Template library
