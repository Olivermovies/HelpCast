from telegram.ext import Updater, CommandHandler
import requests

TOKEN = "8694845121:AAH5H5jpw6Yfqq4vYBRc7s7rdUmtWka0nSc"

def start(update, context):
    update.message.reply_text("Bem-vindo! Digite /comprar")

def comprar(update, context):
    user_id = update.message.chat_id

    r = requests.get(f"http://localhost:5000/criar_pix?user_id={user_id}")
    data = r.json()

    update.message.reply_text(f"Pague via PIX:\n{data['qr']}")

updater = Updater(TOKEN)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start))
dp.add_handler(CommandHandler("comprar", comprar))

updater.start_polling()
updater.idle()
