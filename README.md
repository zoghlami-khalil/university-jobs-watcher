# University Jobs Watcher

Polls a university's jobs Atom feed every 4 hours via GitHub Actions and emails you when new postings appear. No server, no scraping, no maintenance.

Defaults to [Oakland University's feed](https://jobs.oakland.edu/postings/all_jobs.atom) *(Go grizzlies)*. Point `FEED_URL` at any other Atom feed to watch a different school or job board.

## Setup

**1. Fork this repo.**

**2. Add secrets** at *Settings → Secrets and variables → Actions → New repository secret*:

| Name | Required | Value |
|---|---|---|
| `EMAIL_FROM` | yes | Sender address (e.g. your Gmail) |
| `EMAIL_TO` | yes | Where notifications go |
| `SMTP_PASSWORD` | yes | [Gmail App Password](https://myaccount.google.com/apppasswords) (requires 2-Step Verification on your Google account) |
| `SMTP_USER` | no | SMTP login if different from `EMAIL_FROM` |
| `SMTP_SERVER` | no | Defaults to `smtp.gmail.com` |
| `SMTP_PORT` | no | Defaults to `587` |
| `FEED_URL` | no | Atom feed URL of the job board you want to watch. Defaults to Oakland University. |

**3. Enable Actions** — open the Actions tab. If you see a green button asking to enable workflows, click it. Otherwise, you're good.

That's it. The first run records all current postings as "seen" silently. You'll only get emails about postings added afterward. To run it immediately: *Actions → Check Jobs → Run workflow*.

## How it works

1. Reads the Atom feed.
2. Diffs current job IDs against the cached "seen" list.
3. Emails any new ones.
4. Saves the updated list to the GitHub Actions cache.


## Finding your university's Atom feed

Most university job boards expose an Atom feed. Example:

- `https://jobs.oakland.edu/postings/all_jobs.atom`

Search their careers page for an "RSS" or "Atom" link, or check the page source for `<link rel="alternate" type="application/atom+xml">`. Any valid Atom feed with stable entry IDs will work.

## Customize

- **Schedule**: edit the cron in `.github/workflows/check-jobs.yml`. Default: `0 */4 * * *` (every 4 hours).
- **Different feed**: set the `FEED_URL` secret.

## Notes

GitHub disables scheduled workflows on forks after ~60 days of repo inactivity. Push anything or run the workflow manually to reset the timer.

## License

MIT


*Built by a student to stay informed about new opportunities at  **Oakland University**.*