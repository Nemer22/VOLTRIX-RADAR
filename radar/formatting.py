"""English-first Telegram formatting; source titles and summaries remain untranslated."""
from html import escape

LABELS = {
    "airdrop":"Airdrop / Rewards", "testnet":"Testnet", "listing":"Token Listing",
    "funding":"Funding & Investment", "security":"Security & Alerts", "ton":"TON & Telegram",
    "defi":"DeFi", "new_project":"New Project / Launch",
    "news":"Crypto News", "ethereum":"Ethereum", "solana":"Solana",
    "base":"Base", "bitcoin":"Bitcoin", "builders":"Developer Activity",
    "nft_gaming":"NFT & Web3 Gaming", "infrastructure":"Blockchain Infrastructure"
}

def format_item(item):
    category = LABELS.get(item["category"], item["category"])
    title = escape(item["title"])
    source = escape(item["source"])
    url = escape(item["url"], quote=True)
    summary = escape((item.get("summary") or "No sufficient summary available; open the original source to review.")[:550])
    published = escape(item.get("published") or "Not specified")
    confidence = escape(item["confidence"])
    return (f"🛰️ <b>VOLTRIX RADAR</b>\n<b>{title}</b>\n\n"
            f"🏷️ Category: {escape(category)}\n"
            f"📰 Source: {source}\n📅 Published: {published}\n"
            f"🔎 Source status: {confidence}\n\n{summary}\n\n"
            f"🔗 <a href=\"{url}\">Open original source</a>\n"
            "⚠️ Source classification does not verify every claim. Check the original details before publishing.")
