"""English Telegram formatting for project discoveries and updates."""
from html import escape

LABELS = {
    "airdrop":"Airdrop / Rewards", "testnet":"Testnet / Devnet",
    "project_update":"Existing Project Update", "new_project":"New Project",
    "funding":"Project Funding", "ton":"TON / Telegram Project",
    "defi":"DeFi Project", "ethereum":"Ethereum Ecosystem",
    "solana":"Solana Ecosystem", "bitcoin":"Bitcoin Project",
    "optimism":"Optimism Ecosystem", "arbitrum":"Arbitrum Ecosystem",
    "nft_gaming":"NFT / Web3 Gaming", "infrastructure":"Blockchain Infrastructure",
    "security_update":"Project Security Update", "discovery":"Early Project Discovery"
}

def format_item(item):
    category = LABELS.get(item["category"], item["category"])
    title = escape(item["title"])
    source = escape(item["source"])
    url = escape(item["url"], quote=True)
    summary = escape((item.get("summary") or "No sufficient summary available; open the original project source to review.")[:550])
    published = escape(item.get("published") or "Not specified")
    confidence = escape(item["confidence"])
    return (f"🛰️ <b>VOLTRIX RADAR | PROJECT INTELLIGENCE</b>\n<b>{title}</b>\n\n"
            f"🏷️ Type: {escape(category)}\n"
            f"🔗 Source: {source}\n📅 Published / updated: {published}\n"
            f"🔎 Evidence: {confidence}\n\n{summary}\n\n"
            f"🌐 <a href=\"{url}\">Open project source</a>\n"
            "⚠️ Verify eligibility, dates and official announcements before acting or publishing.")
