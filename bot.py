# bot.py
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import requests
import os
from dotenv import load_dotenv

# 🔑 Token de tu bot (reemplázalo con el tuyo)
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

# Función para comunicar con FastAPI
def translate_phrase(phrase: str):
    url = "http://localhost:8000/translate"
    payload = {"text": phrase}
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hola, envíame una frase en Namuy-wam o Español y te daré la traducción."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    result = translate_phrase(text)

    if "error" in result:
        await update.message.reply_text(f"⚠️ Error al traducir: {result['error']}")
        return

    # Si no hay traducción confiable
    if not result.get("translation"):
        reply = (
            f"📥 Entrada: {result['input']}\n\n"
            f"{result.get('message', '⚠️ No encontré traducción confiable.')}\n"
            f"🔎 Confianza: {result['confidence']:.2f}"
        )
    else:
        reply = (
            f"📥 Entrada: {result['input']}\n\n"
            f"📤 Traducción: {result['translation']}\n"
            f"🔎 Confianza: {result['confidence']:.2f}\n"
            f"🌐 Dirección: {result['direction']}"
        )

    await update.message.reply_text(reply)

# --- Main ---
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot corriendo...")
    app.run_polling()

if __name__ == "__main__":
    main()
