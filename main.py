from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

TOKEN = "8738116500:AAGuckVWxTJUF0xi2NPEk5EG_dxKdf-YDbc"

WALLET = "0xc4D12510F096A008e042B0eaDd0f4dbbBB426012"

WELCOME = """
🔥 Welcome to Nova Premium Trading Platform

We specialize in professional crypto trading signals,
daily market analysis, and VIP mentorship.

Use the commands below to continue:

/about - About our services
/plans - View investment plans
/deposit - Payment information
/help - Available commands
"""

ABOUT = """
🏆 About Nova Premium Trading Platform

Nova Premium Trading Platform provides professional crypto trading signals and advanced market analysis designed to help traders identify quality trading opportunities.

━━━━━━━━━━━━━━━
✅ OUR SERVICES
━━━━━━━━━━━━━━━

• Premium crypto trading signals
• Daily market analysis
• VIP mentorship
• Professional trading guidance
• Customer support assistance

━━━━━━━━━━━━━━━
📊 RESULTS & PROOFS
━━━━━━━━━━━━━━━

📈 Live futures trading signals
📊 Verified market analysis
🚀 High ROI trade results
💹 Professional scalp trade setups
✅ Consistent signal performance updates

📸 Trading proofs, winning trades, and signal updates are shared regularly with active members.
"""

PLANS = """
📊 Investment Plans

💸 $150 — Starter Signals
💸 $300 — VIP Signals
💸 $500 — Gold Signals
💸 $1000 — Platinum Signals
💸 $1500 — Ultimate VIP Package
"""

DEPOSIT = f"""
💳 Deposit Information

Payment Method: USDT (TRC20)

Wallet Address:
{WALLET}

✅ After payment, kindly send your payment screenshot for confirmation.
"""

HELP = """
🤖 Available Commands

/start - Start the bot
/about - About the platform
/plans - View plans
/deposit - Payment wallet
/help - View commands
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME)

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(ABOUT)

async def plans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(PLANS)

async def deposit(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(DEPOSIT)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(HELP)

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if any(word in text for word in ["hello", "hi", "hey"]):
        await update.message.reply_text(
            "👋 Welcome to Nova Premium Trading Platform.\nUse /help to continue."
        )

    elif any(word in text for word in ["about", "business", "service"]):
        await update.message.reply_text(ABOUT)

    elif any(word in text for word in ["proof", "results", "wins"]):
        await update.message.reply_text(
            "📊 We regularly share professional crypto signal results, futures trading setups, scalp trades, and winning trade updates with active members."
        )

    elif any(word in text for word in ["plan", "price", "package"]):
        await update.message.reply_text(PLANS)

    elif any(word in text for word in ["deposit", "wallet", "payment", "pay"]):
        await update.message.reply_text(DEPOSIT)

    elif any(word in text for word in ["paid", "done", "sent"]):
        await update.message.reply_text(
            "✅ Kindly send your payment screenshot for confirmation and activation."
        )

    elif "signal" in text:
        await update.message.reply_text(
            "📈 We provide professional crypto trading signals and market analysis for traders."
        )

    else:
        await update.message.reply_text(
            "🤖 Thank you for contacting Nova Premium Trading Platform.\nUse /help to view available commands."
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("about", about))
app.add_handler(CommandHandler("plans", plans))
app.add_handler(CommandHandler("deposit", deposit))
app.add_handler(CommandHandler("help", help_command))

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply)
)

print("✅ Nova Premium Trading Bot is running...")
app.run_polling()
