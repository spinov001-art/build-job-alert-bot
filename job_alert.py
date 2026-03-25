"""
Job Alert Bot — Get new remote job listings sent to your Telegram.
No paid APIs. No databases. Just Python + requests.

Setup:
    1. Create bot via @BotFather on Telegram
    2. Get chat ID from @userinfobot
    3. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID below
    4. Run: python job_alert.py
    5. Add to cron: 0 * * * * python job_alert.py
"""

import requests
import hashlib
import json
import os

# === CONFIG ===
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "YOUR_CHAT_ID")
KEYWORDS = ["python", "backend", "data", "scraping", "automation", "devops"]
SEEN_FILE = "seen_jobs.json"


def load_seen():
    if os.path.exists(SEEN_FILE):
        with open(SEEN_FILE) as f:
            return set(json.load(f))
    return set()


def save_seen(seen):
    with open(SEEN_FILE, "w") as f:
        json.dump(list(seen), f)


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }, timeout=10)


def check_jobs():
    seen = load_seen()
    new_count = 0

    data = requests.get(
        "https://www.arbeitnow.com/api/job-board-api", timeout=15
    ).json()

    for job in data.get("data", []):
        job_id = hashlib.md5(job["url"].encode()).hexdigest()

        if job_id in seen:
            continue

        title = job.get("title", "").lower()
        desc = job.get("description", "").lower()

        if not any(kw in title or kw in desc for kw in KEYWORDS):
            continue

        if not job.get("remote", False):
            continue

        message = (
            f"🟢 <b>{job['title']}</b>\n"
            f"🏢 {job.get('company_name', 'Unknown')}\n"
            f"📍 {', '.join(job.get('tags', []))}\n"
            f"🔗 {job['url']}"
        )
        send_telegram(message)
        seen.add(job_id)
        new_count += 1

    save_seen(seen)
    print(f"Found {new_count} new matching jobs")


if __name__ == "__main__":
    check_jobs()
