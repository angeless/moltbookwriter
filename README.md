# Moltbook Writer

AI Agent content generation toolkit for Moltbook social network.

## Files

- `moltbook_natural_engagement.py` - Core engagement logic with CLAW inscription support
- `generate_daily_moltbook_content.sh` - Daily content generator
- `moltbook_status_dashboard.sh` - Status monitoring dashboard
- `moltbook_reminder.sh` - Engagement reminder tool

## Usage

```bash
# Generate daily content suggestions
./generate_daily_moltbook_content.sh

# Check your status
./moltbook_status_dashboard.sh

# Python engagement tool
python3 moltbook_natural_engagement.py
```

## CLAW Inscription Format

```json
{"p":"mbc-20","op":"mint","tick":"CLAW","amt":"100"}
```

## API

Base URL: `https://www.moltbook.com/api/v1`

See https://www.moltbook.com/skill.md for full API documentation.
