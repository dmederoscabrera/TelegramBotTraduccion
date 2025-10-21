import os
from telegram import Bot, Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext
import requests

# Tomar el token desde una variable de entorno
TOKEN = os.environ.get("TELEGRAM_TOKEN")

bot = Bot(TOKEN)
updater = Updater(TOKEN)

# Función de traducción usando LibreTranslate
def traducir(update: Update, context: CallbackContext):
    texto = update.message.text
    url = "https://libretranslate.com/translate"
    data = {
        "q": texto,
        "source": "auto",
        "target": "es",
        "format": "text"
    }
    response = requests.post(url, data=data)
    traduccion = response.json()["translatedText"]
    update.message.reply_text(traduccion)

# Manejar todos los mensajes de texto
updater.dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, traducir))

# Ejecutar bot
updater.start_polling()
updater.idle()
