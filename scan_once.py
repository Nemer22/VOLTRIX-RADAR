"""One-shot scanner for GitHub Actions. Sends newly discovered items to the owner."""
import os
import asyncio
from dotenv import load_dotenv
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from radar.collector import collect
from radar.storage import add_item
from radar.formatting import format_item
from radar.translation import translate_item

async def main():
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    owner = os.getenv("TELEGRAM_OWNER_ID", "")
    if not token or not owner:
        raise SystemExit("Missing TELEGRAM_BOT_TOKEN or TELEGRAM_OWNER_ID GitHub secret.")
    items, errors = await asyncio.to_thread(collect, int(os.getenv("MAX_ITEMS_PER_SCAN", "25")))
    async with Bot(token) as bot:
        count = 0
        translation_fallbacks = 0
        for item in items:
            translated = await asyncio.to_thread(translate_item, item)
            if translated["title"] == item["title"] and item["title"]:
                translation_fallbacks += 1
            if not add_item(translated):
                continue
            keyboard = None
            if os.getenv("TELEGRAM_CHANNEL_ID"):
                keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("مراجعة التقرير", url=item["url"])]])
            await bot.send_message(chat_id=int(owner), text=format_item(translated), parse_mode=ParseMode.HTML,
                                   disable_web_page_preview=False, reply_markup=keyboard)
            count += 1
        print(f"New items: {count}; translation fallbacks: {translation_fallbacks}; feed errors: {len(errors)}")
        if errors:
            print("Some sources were unavailable; see source names in logs.")

if __name__ == "__main__":
    asyncio.run(main())
