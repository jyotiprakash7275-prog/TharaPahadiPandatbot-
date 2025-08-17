import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext, CallbackQueryHandler

# 🔑 Bot Token (replace with your actual bot token)
BOT_TOKEN = "YOUR_BOT_TOKEN"

# 🔑 Razorpay payment links
PDF_PAYMENT_LINK = "https://rzp.io/i/yourpdf21"
CHAT_PAYMENT_LINK = "https://rzp.io/i/yourchat49"

# Start command
async def start(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("₹21 PDF Kundli Report", url=PDF_PAYMENT_LINK)],
        [InlineKeyboardButton("₹49 Premium Chat", url=CHAT_PAYMENT_LINK)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🙏 नमस्कार! Thara Pahadi Pandat Bot में आपका स्वागत है 🌟\n\n"
        "👉 Free में ek छोटा सा संकेत मिलेगा (til ya cut mark ke baare mein).\n"
        "👉 ₹21 mein Kundli ka PDF Report.\n"
        "👉 ₹49 mein Premium Chat.\n\n"
        "कृपया अपनी जन्म जानकारी इस format में भेजें:\n\n"
        "`DOB - DD/MM/YYYY, Time - HH:MM AM/PM, Place - City`",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# Handle birth details
async def handle_birth_details(update: Update, context: CallbackContext):
    user_input = update.message.text

    # Free Hint Logic (Dummy Example)
    hints = [
        "तुम्हारे शरीर पर एक तिल या कट का निशान पैर के पास है 👣",
        "चेहरे पर हल्का सा निशान या तिल है 😊",
        "पेट के पास कोई छोटा निशान दिखेगा 🍽️"
    ]
    import random
    hint = random.choice(hints)

    await update.message.reply_text(
        f"🔮 Free संकेत: {hint}\n\n"
        "👉 पूरी Kundli रिपोर्ट (PDF) पाने के लिए ₹21 का भुगतान करें।\n"
        "👉 Premium Chat के लिए ₹49 का भुगतान करें।"
    )

# Main Function
def main():
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_birth_details))

    print("🤖 Bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
