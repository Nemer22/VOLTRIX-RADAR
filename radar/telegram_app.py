"""Owner-only Telegram bot for project discovery and update monitoring."""
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from .collector import collect
from .storage import add_item, latest
from .formatting import format_item, LABELS

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
OWNER_ID = int(os.getenv("TELEGRAM_OWNER_ID", "0") or 0)
CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID", "").strip()

def owner_only(update):
    return bool(OWNER_ID and update.effective_user and update.effective_user.id == OWNER_ID)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    await update.message.reply_text(
        "Welcome to VOLTRIX RADAR 🛰️\n"
        "I track new Web3 projects and updates from existing projects. General crypto news is excluded.\n\n"
        "/scan — scan project sources now\n/latest — latest project findings\n/help — help"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if owner_only(update):
        await update.message.reply_text("Commands:\n/scan — discover new projects and project updates\n/latest — show recent findings. General market/news articles are outside this bot.")

async def send_item(chat_id, item, context):
    keyboard = None
    if CHANNEL_ID:
        keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("Review source", url=item["url"])]])
    await context.bot.send_message(chat_id=chat_id, text=format_item(item), parse_mode=ParseMode.HTML,
                                   disable_web_page_preview=False, reply_markup=keyboard)

async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    status = await update.message.reply_text("⏳ Scanning project discovery and official update feeds...")
    items, errors = await asyncio.to_thread(collect, 60)
    new_items = []
    for item in items:
        if add_item(item):
            new_items.append(item)
    await status.edit_text(f"Project scan complete. New findings: {len(new_items)} | Unavailable feeds: {len(errors)}.")
    for item in new_items[:12]:
        await send_item(update.effective_chat.id, item, context)

async def latest_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    rows = [item for item in latest(100) if item.get("category") in LABELS][:8]
    if not rows:
        await update.message.reply_text("No saved project findings yet. Use /scan to start.")
        return
    for item in rows:
        await send_item(update.effective_chat.id, item, context)

async def publish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if not query.from_user or query.from_user.id != OWNER_ID:
        await query.answer("This button is for the radar owner only.", show_alert=True)
        return
    if not CHANNEL_ID:
        await query.answer("TELEGRAM_CHANNEL_ID is not configured.", show_alert=True)
        return
    item_id = query.data.split(":", 1)[1]
    item = next((x for x in latest(100) if x["item_id"] == item_id), None)
    if not item:
        await query.answer("Saved report not found.", show_alert=True)
        return
    await query.answer("Publishing after your approval...")
    await context.bot.send_message(chat_id=CHANNEL_ID, text=format_item(item), parse_mode=ParseMode.HTML,
                                   disable_web_page_preview=False)
    await query.edit_message_reply_markup(reply_markup=None)
    await query.message.reply_text("Published to VELTRIX after your approval.")

def build_app():
    if not TOKEN or not OWNER_ID:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN and TELEGRAM_OWNER_ID first.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("scan", scan))
    app.add_handler(CommandHandler("latest", latest_cmd))
    app.add_handler(CallbackQueryHandler(publish, pattern=r"^publish:"))
    return app
