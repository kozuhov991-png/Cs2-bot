import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
    level=logging.INFO
)

# ⬇️ ВОТ ЗДЕСЬ БОТ ИЩЕТ ТОКЕН НА СЕРВЕРЕ RAILWAY
TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот по CS2.\n"
        "Команды:\n"
        "/tournaments — турниры\n"
        "/pic — картинка по CS2"
    )

async def tournaments(update: Update, context: ContextTypes.DEFAULT_TYPE):
    fake_tournaments = [
        "🏆 IEM Katowice 2026 — 28 января",
        "🏆 BLAST Premier Spring — 15 февраля",
        "🏆 PGL Major Copenhagen — март",
    ]
    text = "📅 *Турниры по CS2:*\n\n" + "\n".join(fake_tournaments)
    await update.message.reply_text(text, parse_mode="Markdown")

async def pic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    image_url = "https://upload.wikimedia.org/wikipedia/en/thumb/6/6e/Counter-Strike_2_cover_art.jpg/220px-Counter-Strike_2_cover_art.jpg"
    await context.bot.send_photo(
        chat_id=update.effective_chat.id,
        photo=image_url,
        caption="CS2"
    )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN не найден.")
    
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("tournaments", tournaments))
    app.add_handler(CommandHandler("pic", pic))
    
    app.run_polling()

if __name__ == "__main__":
    main()
