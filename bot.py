
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🌍 О сервере", callback_data="server"),
            InlineKeyboardButton("📜 Правила", callback_data="rules")
        ],
        [
            InlineKeyboardButton("🎮 Команды", callback_data="commands"),
            InlineKeyboardButton("❓ Помощь", callback_data="help")
        ],
        [
            InlineKeyboardButton("ℹ️ О боте", callback_data="about")
        ]
    ]

    await update.message.reply_text(
        "👋 Добро пожаловать в InMine Helper!\n\n"
        "⚡ Твой помощник по InMine.ru.\n\n"
        "Выбери нужный раздел:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "server": "🌍 INMINE.RU\n\nИнформационный помощник по серверу InMine.",
        "rules": "📜 ПРАВИЛА\n\nСоблюдай правила сервера и уважай других игроков. Полный список правил проверяй на официальных ресурсах InMine.",
        "commands": "🎮 ПОЛЕЗНЫЕ КОМАНДЫ\n\nСписок команд зависит от режима игры. Проверяй доступные команды непосредственно на сервере.",
        "help": "❓ ПОМОЩЬ\n\nЕсли у тебя возник вопрос, напиши его администрации сервера через официальные каналы связи.",
        "about": "ℹ️ INMINE HELPER\n\nНеофициальный информационный бот для игроков InMine.ru."
    }

    await query.edit_message_text(
        messages.get(query.data, "Раздел не найден.")
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Используй /start, чтобы открыть главное меню."
    )

def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(menu))

    print("InMine Helper запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
  
