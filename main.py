"""Run the owner-only Telegram bot in polling mode."""
import logging
from dotenv import load_dotenv
from radar.telegram_app import build_app

if __name__ == "__main__":
    load_dotenv()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build_app().run_polling(allowed_updates=["message", "callback_query"])
