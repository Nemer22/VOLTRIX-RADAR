"""Send the daily Arabic digest using the latest saved scan database."""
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
    rows = recent(24, 100)
    lines = ["🛰️ <b>VOLTRIX RADAR | النشرة اليومية</b>", "ملخص آخر 24 ساعة", ""]
    if not rows:
        lines.append("لم تُسجّل عناصر جديدة خلال آخر 24 ساعة.")
    else:
        for item in rows[:20]:
            category = LABELS.get(item["category"], item["category"])
            title = safe(item["title"])
            url = safe(item["url"]).replace('"', "&quot;")
            lines.append(f"• <b>{title}</b> — {safe(category)}\n<a href=\"{url}\">المصدر</a>")
    lines += ["", "ملاحظة: هذا رصد آلي لمصادر عامة؛ راجع المصدر الأصلي قبل اعتماد أي معلومة."]
    async with Bot(token) as bot:
        await bot.send_message(chat_id=int(owner), text="\n".join(lines), parse_mode=ParseMode.HTML, disable_web_page_preview=True)

if __name__ == "__main__":
    asyncio.run(main())
