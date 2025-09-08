import os
import sys
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# ----------------------------
# Load Environment Variables
# ----------------------------
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_ID = os.getenv("GROUP_ID")
GROUP_LINK = os.getenv("GROUP_LINK")

# Safety checks
if not BOT_TOKEN:
    print("❌ Error: BOT_TOKEN is missing!")
    sys.exit(1)

if not GROUP_ID:
    print("❌ Error: GROUP_ID is missing!")
    sys.exit(1)
else:
    try:
        GROUP_ID = int(GROUP_ID)
    except ValueError:
        print("❌ Error: GROUP_ID must be a valid number starting with -100")
        sys.exit(1)

if not GROUP_LINK:
    print("❌ Error: GROUP_LINK is missing!")
    sys.exit(1)

print("✅ All environment variables loaded successfully!")

# ----------------------------
# Bot Logic
# ----------------------------
first_time_users = set()  # Tracks users who used /start

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in first_time_users:
        first_time_users.add(user_id)
        await update.message.reply_text(
            f"👋 Welcome! Thanks for using this bot.\n\n"
            f"⚠️ Please join the channel first to access bot services:\n{GROUP_LINK}\n\n"
            "Then press /start again."
        )
    else:
        await update.message.reply_text("✅ Welcome back! Send the YouTube Playlist Link.")

async def handle_playlist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if "youtube.com/playlist" in text or "youtu.be/playlist" in text:
        # Step 1: acknowledge receipt
        await update.message.reply_text("Processing your playlist...")

        # Step 2: overloaded message
        await update.message.reply_text(
            "⚠️ Already 10/10 Process Running\n\n"
            "👉 Bot is overloaded. So, Try after a few minutes."
        )
    else:
        await update.message.reply_text("❌ Please send a valid YouTube playlist link.")

# ----------------------------
# Application Setup
# ----------------------------
app = ApplicationBuilder().token(BOT_TOKEN).build()

# Command /start
app.add_handler(CommandHandler("start", start))

# Message handler for playlist links
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_playlist))

# Run bot
app.run_polling()