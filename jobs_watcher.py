import json
import os
import smtplib
from email.mime.text import MIMEText

import feedparser


def env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    return value if value else default


FEED_URL = env("FEED_URL", "https://jobs.oakland.edu/postings/all_jobs.atom")
STATE_FILE = "seen_jobs.json"

SMTP_SERVER = env("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(env("SMTP_PORT", "587"))
EMAIL_FROM = env("EMAIL_FROM")
EMAIL_TO = env("EMAIL_TO")
SMTP_USER = env("SMTP_USER", EMAIL_FROM)
SMTP_PASSWORD = env("SMTP_PASSWORD")


def load_seen() -> set[str]:
    if not os.path.exists(STATE_FILE):
        return set()
    with open(STATE_FILE, encoding="utf-8") as f:
        return set(json.load(f))


def save_seen(seen: set[str]) -> None:
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(seen), f, indent=2)


def send_email(jobs: list[dict]) -> None:
    items = "\n\n".join(
        f"{i}. {j['title']}\n   {j['link']}\n   Published: {j.get('published', 'N/A')}"
        for i, j in enumerate(jobs, 1)
    )
    msg = MIMEText(f"New job postings: {len(jobs)}\n\n{items}", "plain", "utf-8")
    msg["Subject"] = f"🆕 {len(jobs)} New Job Posting(s)"
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)


def main():
    if not all([EMAIL_FROM, EMAIL_TO, SMTP_PASSWORD]):
        raise RuntimeError("Missing EMAIL_FROM / EMAIL_TO / SMTP_PASSWORD.")

    feed = feedparser.parse(FEED_URL)
    if not feed.entries:
        print("Feed empty or unavailable. Skipping.")
        return

    current = {e.get("id"): e for e in feed.entries if e.get("id")}
    seen = load_seen()

    if not seen:
        print(f"Bootstrap: recording {len(current)} current postings. No email sent.")
        save_seen(set(current))
        return

    new_ids = set(current) - seen
    if new_ids:
        send_email([
            {"title": current[i].title, "link": current[i].link,
             "published": current[i].get("published", "")}
            for i in new_ids
        ])

    save_seen(seen | set(current))


if __name__ == "__main__":
    main()