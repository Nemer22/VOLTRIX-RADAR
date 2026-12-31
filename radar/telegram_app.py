"""Owner-only Telegram bot with explicit channel publication approval."""
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from .collector import collect
from .storage import add_item, latest
from .formatting import format_item
from .translation import translate_item

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
OWNER_ID = int(os.getenv("TELEGRAM_OWNER_ID", "0") or 0)
CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID", "").strip()

def owner_only(update):
    return bool(OWNER_ID and update.effective_user and update.effective_user.id == OWNER_ID)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    await update.message.reply_text(
        "مرحباً بك في VOLTRIX RADAR 🛰️\n"
        "أبحث في المصادر العامة وأرسل النتائج الجديدة فقط.\n\n"
        "/scan — فحص المصادر الآن\n/latest — آخر النتائج\n/help — المساعدة"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if owner_only(update):
        await update.message.reply_text("الأوامر المتاحة:\n/scan لفحص المصادر\n/latest لعرض آخر النتائج. النشر للقناة لا يتم إلا بعد ضغط زر الموافقة.")

async def send_item(chat_id, item, context):
    keyboard = None
    if CHANNEL_ID:
        keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("✅ أوافق على نشره في VELTRIX", callback_data=f"publish:{item['item_id']}")]])
    await context.bot.send_message(chat_id=chat_id, text=format_item(item), parse_mode=ParseMode.HTML,
                                   disable_web_page_preview=False, reply_markup=keyboard)

async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    status = await update.message.reply_text("⏳ جارٍ فحص المصادر العامة وترجمة النتائج...")
    items, errors = await asyncio.to_thread(collect, 25)
    new_items = []
    for item in items:
        translated = await asyncio.to_thread(translate_item, item)
        if add_item(translated):
            new_items.append(translated)
    await status.edit_text(f"انتهى الفحص. نتائج جديدة: {len(new_items)} | تعذّر الوصول إلى: {len(errors)} مصدر.")
    for item in new_items[:12]:
        await send_item(update.effective_chat.id, item, context)

async def latest_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not owner_only(update):
        return
    rows = latest(8)
    if not rows:
        await update.message.reply_text("لا توجد نتائج محفوظة بعد. استخدم /scan لبدء الفحص.")
        return
    for item in rows:
        await send_item(update.effective_chat.id, item, context)

async def publish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if not query.from_user or query.from_user.id != OWNER_ID:
        await query.answer("هذا الزر مخصص لمالك الرادار.", show_alert=True)
        return
    if not CHANNEL_ID:
        await query.answer("لم يتم ضبط TELEGRAM_CHANNEL_ID.", show_alert=True)
        return
    item_id = query.data.split(":", 1)[1]
    item = next((x for x in latest(100) if x["item_id"] == item_id), None)
    if not item:
        await query.answer("لم أجد التقرير المحفوظ.", show_alert=True)
        return
    await query.answer("جارٍ النشر بعد موافقتك...")
    await context.bot.send_message(chat_id=CHANNEL_ID, text=format_item(item), parse_mode=ParseMode.HTML,
                                   disable_web_page_preview=False)
    await query.edit_message_reply_markup(reply_markup=None)
    await query.message.reply_text("تم النشر في VELTRIX بعد موافقتك.")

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
