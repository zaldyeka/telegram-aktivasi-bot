import re
import os
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.environ.get("BOT_TOKEN")

DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}(:\d{2}(\.\d+)?)?$")

def parse_timestamp(ts: str):
    for fmt in ("%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(ts, fmt)
        except ValueError:
            continue
    return None

def format_dt(dt: datetime) -> str:
    return dt.strftime("%d/%m/%Y %H.%M")

async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) == 2 and all(DATETIME_RE.match(line) for line in lines):
        dt1 = parse_timestamp(lines[0])
        dt2 = parse_timestamp(lines[1])
        if dt1 and dt2:
            reply = (
                "#aktivasi\n"
                f"ORDER DATE {format_dt(dt1)}\n"
                f"TGL MANJA {format_dt(dt2)}"
            )
            await update.message.reply_text(reply)

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler))
    print("🤖 Bot aktif di Render...")
    app.run_polling()
