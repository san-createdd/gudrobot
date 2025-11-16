from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, ChatMemberHandler
import os

WELCOME_TEXT = (
    "欢迎进群！🔥\n\n"
    "兄弟们想赚钱的直接去群文件👇\n"
    "跟教程一步一步操作就能挣到钱。\n"
    "不会就点下面两个按钮，直接学。"
)

def get_keyboard():
    keyboard = [
        [InlineKeyboardButton("📘 购买教程", url="https://你的买币教程链接.com")],
        [InlineKeyboardButton("💸 推广教程（如何赚钱）", url="https://你的推广教程链接.com")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def greet_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        result = update.chat_member
        if result.new_chat_member.status == "member":
            chat_id = update.effective_chat.id
            await context.bot.send_message(
                chat_id=chat_id,
                text=WELCOME_TEXT,
                reply_markup=get_keyboard()
            )
    except Exception as e:
        print("Error:", e)

def main():
    token = os.getenv("BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()

    app.add_handler(ChatMemberHandler(greet_new_member, ChatMemberHandler.CHAT_MEMBER))

    app.run_polling()

if __name__ == "__main__":
    main()