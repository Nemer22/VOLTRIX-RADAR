# VOLTRIX RADAR

Arabic-first crypto and Web3 discovery radar. It collects public RSS sources, deduplicates items in SQLite, scores source confidence, and sends Arabic Telegram digests. Publishing to a channel is never automatic.

## Current scope
- RSS-based discovery from crypto news and official ecosystem feeds.
- Arabic summaries with source, publication date, category and verification label.
- SQLite deduplication.
- Private Telegram bot commands: /start, /scan, /latest, /help.
- Review-first publishing: a report can be forwarded to the configured channel only after the owner presses the publish button.
- No paid AI API is required. The initial release uses deterministic extraction and summaries; optional AI can be added later behind a free-tier provider.

## Setup
1. Create a Telegram bot with @BotFather.
2. Add repository secrets in **Settings → Secrets and variables → Actions**:
   - `TELEGRAM_BOT_TOKEN`
   - `TELEGRAM_OWNER_ID` (your numeric Telegram user ID)
   - `TELEGRAM_CHANNEL_ID` (optional; channel username such as @VELTRIXDM or numeric ID)
3. Add variables if desired:
   - `SCAN_INTERVAL_MINUTES` (default 15; GitHub cron scheduling is best-effort)
   - `DAILY_DIGEST_HOUR_ALGIERS` (default 18)
4. Run the workflow manually from **Actions → VOLTRIX Radar Scan → Run workflow**.

## Important limitations
GitHub Actions cron is not real-time and may be delayed. Free GitHub Actions quotas and public-source rate limits apply. RSS coverage is broad but cannot guarantee discovery of every project worldwide. A source being official does not automatically prove every claim in an article; the bot labels evidence conservatively.

## Local run
```bash
python -m venv .venv
# activate the virtual environment
pip install -r requirements.txt
cp .env.example .env
python main.py
```

## Security
Never commit bot tokens, API keys, or private identifiers. Use GitHub Actions secrets or local environment variables. The bot responds only to the configured owner ID. Channel publication requires an explicit button press and a configured channel ID.

## Project layout
- `radar/sources.py`: public feeds and categories
- `radar/collector.py`: fetch, parse, classify and score
- `radar/storage.py`: SQLite deduplication
- `radar/telegram_app.py`: private bot and approval callback
- `main.py`: continuous local/service mode
- `.github/workflows/scan.yml`: scheduled free scanner
