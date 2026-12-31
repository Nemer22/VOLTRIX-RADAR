# VOLTRIX RADAR

Arabic-first crypto and Web3 discovery radar for private Telegram monitoring.

## What is implemented
- Scheduled RSS/Atom collection from crypto media, official ecosystem release feeds, DeFi research, Product Hunt launches and GitHub updates. Discovery feeds are keyword-filtered for crypto/Web3 relevance.
- Lightweight keyword classification for airdrops, testnets, listings, funding, security, TON, DeFi and new launches.
- Original source language is preserved; translation is disabled.
- SQLite-based duplicate detection, with GitHub Actions cache used to carry the scan database between runs.
- Private Telegram notifications to the configured owner.
- Daily English digest scheduled for 18:00 Algeria time (17:00 UTC).

## Important: current limitations
- This is an RSS-first MVP, not yet a complete global Web3 intelligence platform. It does not yet query every source discussed (including direct RootData/CryptoRank API integration, Galxe, Layer3, QuestN, DappRadar, exchange listing APIs, private social networks or all chain explorers).
- No AI model is integrated yet. Current classification is rule-based and translation is best-effort; neither should be described as AI analysis.
- RSS feeds can fail, change format or omit content. The source list is not exhaustive and cannot guarantee discovery of every new project.
- A source label such as "official" identifies the publisher, not the truth of every claim in its content.
- GitHub Actions schedules are best-effort and may run late. A 15-minute cron is not a real-time or always-on guarantee.
- The daily digest uses the latest database snapshot available through Actions cache. Cache retention and availability are controlled by GitHub; this is not a durable hosted database.
- Channel publication approval is available only when the private bot polling process is running and TELEGRAM_CHANNEL_ID is configured. The scheduled scanner currently sends source links for review; it does not publish to the channel.

## Setup
1. Create a Telegram bot with @BotFather.
2. Add repository secrets in **Settings → Secrets and variables → Actions**:
   - TELEGRAM_BOT_TOKEN
   - TELEGRAM_OWNER_ID (your numeric Telegram user ID)
   - TELEGRAM_CHANNEL_ID (optional; channel username such as @VELTRIXDM or numeric ID)
3. Run **Actions → VOLTRIX Radar Scan → Run workflow** to test a scan.
4. Check **Actions → Validate VOLTRIX RADAR** for syntax and regression test results.

## Local run
    python -m venv .venv
    # activate the virtual environment
    pip install -r requirements.txt
    cp .env.example .env
    python main.py

## Security
Never commit bot tokens, API keys or private identifiers. Use GitHub Actions secrets or local environment variables. The bot responds only to the configured owner ID.

## Project layout
- radar/sources.py: public feed registry (including Solana Changelog, Optimism Mirror, DefiLlama Research, TON Core releases, Product Hunt and GitHub Blog)
- radar/collector.py: fetch, parse, classify and date normalization
- radar/storage.py: SQLite storage and recent-item queries
- radar/translation.py: legacy translation module (not used; translation is disabled)
- radar/formatting.py: Arabic Telegram report layout
- radar/telegram_app.py: private bot commands and approval callback
- scan_once.py: scheduled one-shot scan
- daily_digest.py: daily report
- .github/workflows/: scheduled scans and validation
