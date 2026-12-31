# VOLTRIX RADAR

A private Telegram project-intelligence monitor focused on discovering new crypto/Web3 projects and tracking meaningful updates from existing projects.

## Scope
- **New projects:** early Web3 launches and ecosystem projects surfaced by discovery feeds.
- **Existing projects:** official release notes, repository releases, changelogs and ecosystem announcements.
- **Opportunities:** airdrop/reward campaigns, testnets/devnets and project launch milestones when identified in monitored sources.
- **Evidence:** source URL, published/updated date and a label distinguishing official project sources from unverified discovery signals.
- **Deduplication:** SQLite-based duplicate detection, with GitHub Actions cache used to carry the scan database between runs.
- **Private Telegram alerts:** notifications go to the configured owner.
- **Daily digest:** scheduled for 18:00 Algeria time (17:00 UTC).

## Explicitly excluded
General crypto news, market headlines, price analysis, opinion articles and media-news feeds are not part of VOLTRIX RADAR. A separate bot can be created for crypto news later.

## Current sources
Free-source registry currently contains 53 public feeds: official ecosystem announcements plus public GitHub release feeds covering L1/L2 networks, interoperability, restaking, storage, indexing, developer tooling, security and DeFi. Product Hunt is used only as an unverified discovery signal and is filtered for crypto/Web3 relevance. Feed entries older than 180 days are excluded; undated entries are retained but require manual review. These feeds require no paid API subscription or API key.

## Important limitations
- This remains an expanded RSS/release-feed MVP, not a complete global Web3 intelligence platform. “All free sources” cannot be exhaustively guaranteed: providers change feeds, impose fair-use limits, or offer only partial public access. The registry prioritizes public feeds that can be polled without paid subscriptions or API keys. RootData, CryptoRank, Galxe, Layer3, QuestN and DappRadar are not represented as fully integrated data sources; no paid endpoints are called.
- No AI model is integrated. Classification is rule-based; source labels are evidence hints, not independent verification of claims.
- RSS feeds may fail, change format or omit content. Monitoring cannot guarantee discovery of every new project or every update.
- GitHub Actions schedules are best-effort and may run late; a 15-minute cron is not an always-on guarantee.
- The daily digest uses the latest database snapshot available through Actions cache. Cache retention and availability are controlled by GitHub and are not a durable hosted database.
- Channel publication approval requires the private bot polling process to be running and TELEGRAM_CHANNEL_ID to be configured. The scheduled scanner sends findings privately and does not publish to the channel.

## Setup
Repository secrets required in Settings → Secrets and variables → Actions:
- TELEGRAM_BOT_TOKEN
- TELEGRAM_OWNER_ID
- TELEGRAM_CHANNEL_ID (optional; only if channel publishing is configured)

Run Actions → VOLTRIX Radar Scan → Run workflow to test a scan.

## Project layout
- radar/sources.py: project and repository feed registry; no news publishers
- radar/collector.py: feed parsing, project-focused classification and date normalization
- radar/storage.py: SQLite deduplication and recent-item queries
- radar/formatting.py: project-finding Telegram message format
- radar/telegram_app.py: private bot commands
- scan_once.py: scheduled project scan
- daily_digest.py: daily project digest
- .github/workflows/: scheduled scans and validation

## Security
Never commit bot tokens, API keys or private identifiers. Keep them in GitHub Actions secrets.
