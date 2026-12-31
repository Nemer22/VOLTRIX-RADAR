"""Send a daily digest of project discoveries and updates."""
import os
import asyncio
from dotenv import load_dotenv
from telegram import Bot
from telegram.constants import ParseMode
from radar.storage import recent
from radar.formatting import LABELS

def safe(value):
    return (value or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

async def main():
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    owner = os.getenv("TELEGRAM_OWNER_ID", "")
    if not token or not owner:
        raise SystemExit("Missing Telegram secrets.")
    rows = [item for item in recent(24, 100) if item.get("category") in LABELS]
    lines = ["🛰️ <b>VOLTRIX RADAR | PROJECT DAILY DIGEST</b>", "New project discoveries and existing-project updates from the last 24 hours", ""]
    if not rows:
        lines.append("No new project findings were recorded in the last 24 hours.")
    else:
        for item in rows[:20]:
            category = LABELS.get(item["category"], item["category"])
            title = safe(item["title"])
            url = safe(item["url"]).replace('"', "&quot;")
            lines.append(f"• <b>{title}</b> — {safe(category)}\n<a href=\"{url}\">Original project source</a>")
    lines += ["", "This digest excludes general crypto-market news. Review original sources before relying on claims."]
    async with Bot(token) as bot:
        await bot.send_message(chat_id=int(owner), text="\n".join(lines), parse_mode=ParseMode.HTML, disable_web_page_preview=True)

if __name__ == "__main__":
    asyncio.run(main())
