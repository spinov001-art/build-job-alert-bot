# 🔔 Job Alert Bot

Get new remote developer jobs sent directly to your Telegram — every hour, automatically.

**47 lines of Python. No paid APIs. No databases.**

## Quick Start

```bash
# 1. Install
pip install requests

# 2. Set credentials
export TELEGRAM_BOT_TOKEN="your-token-from-botfather"
export TELEGRAM_CHAT_ID="your-chat-id"

# 3. Run
python job_alert.py
```

## Setup Telegram Bot (2 minutes)

1. Open Telegram → search `@BotFather` → `/newbot`
2. Copy the token
3. Search `@userinfobot` → send any message → copy the ID

## Customize Keywords

Edit `KEYWORDS` in `job_alert.py`:

```python
KEYWORDS = ["python", "backend", "data", "scraping", "automation"]
```

## Automate with Cron

```bash
crontab -e
# Check every hour
0 * * * * cd /path/to/bot && python job_alert.py
```

## How It Works

1. Fetches remote jobs from [Arbeitnow API](https://www.arbeitnow.com/api/job-board-api) (free, no key)
2. Filters by your keywords + remote-only
3. Sends new matches to Telegram
4. Remembers seen jobs to avoid duplicates

## Why This Beats Job Board Alerts

| Feature | Email Alerts | This Bot |
|---------|-------------|----------|
| Speed | 6-12 hours | Real-time |
| Custom filters | Basic | Any keyword |
| Delivery | Buried in inbox | Telegram push |
| Cost | Free | Free |

## Related

- [python-morning-briefing](https://github.com/spinov001-art/python-morning-briefing) — Automated daily digest
- [build-weather-bot](https://github.com/spinov001-art/build-weather-bot) — Telegram weather bot
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — 60+ automation tools

## License

MIT
