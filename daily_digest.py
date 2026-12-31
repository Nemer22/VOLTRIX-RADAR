"""Send the daily Arabic digest at the configured scheduled time."""
import os
import asyncio
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from telegram import Bot
from telegram.constants import ParseMode
from radar.storage import latest
from radar.formatting import LABELS

async def main():
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    owner = os.getenv("TELEGRAM_OWNER_ID", "")
    if not token or not owner:
        raise SystemExit("Missing Telegram secrets.")
    rows = latest(100)
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)
    recent = []
    for item in rows:
        try:
            created = datetime.strptime(item.get("discovered_at", ""), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
            if created >= cutoff:
                recent.append(item)
        except ValueError:
            continue
    lines = ["🛰️ <b>VOLTRIX RADAR | النشرة اليومية</b>", "ملخص آخر 24 ساعة", ""]
    if not recent:
        lines.append("لم تُسجّل عناصر جديدة خلال آخر 24 ساعة.")
    else:
        for item in recent[:20]:
            category = LABELS.get(item["category"], item["category"])
            title = item["title"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            url = item["url"].replace("&", "&amp;").replace('"', "&quot;")
            lines.append(f"• <b>{title}</b> — {category}\n<a href=\"{url}\">المصدر</a>")
    lines += ["", "ملاحظة: هذا رصد آلي لمصادر عامة؛ راجع المصدر الأصلي قبل اعتماد أي معلومة."]
    async with Bot(token) as bot:
        await bot.send_message(chat_id=int(owner), text="\n".join(lines), parse_mode=ParseMode.HTML, disable_web_page_preview=True)

if __name__ == "__main__":
    asyncio.run(main())
