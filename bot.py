import random

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

from config import TOKEN
from quotes import quotes
from facts import facts


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to *Daily Quote Bot!*\n\n"
        "✨ Need some inspiration?\n"
        "Use /quote to receive a motivational quote.\n\n"
        "📖 Use /help to see all available commands.",
        parse_mode="Markdown"
    )


async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    random_quote = random.choice(quotes)

    await update.message.reply_text(
        f"💬 *Daily Inspiration*\n\n"
        f"{random_quote}\n\n"
        f"🌟 _Have an amazing day!_",
        parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📚 *Available Commands*\n\n"
        "▶️ /start - Start the bot\n"
        "💬 /quote - Receive a random motivational quote\n"
        "🧠 /randomfact - Get a random fact\n"
        "👨‍💻 /author - Learn who created this bot\n"
        "❓ /help - Show this help menu",
        parse_mode="Markdown"
    )


async def author(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👨‍💻 *About the Author*\n\n"
        "This bot was created by *Emmanuel Uchenna and Ofure Uchenna* "
        "as a Python Telegram Bot project.\n\n"
        "❤️ Thank you for using Daily Quote Bot!",
        parse_mode="Markdown"
    )


async def randomfact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    fact = random.choice(facts)

    await update.message.reply_text(
        f"🧠 *Random Fact*\n\n"
        f"{fact}",
        parse_mode="Markdown"
    )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("quote", quote))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("author", author))
app.add_handler(CommandHandler("randomfact", randomfact))

print("✅ Daily Quote Bot is running...")

app.run_polling()