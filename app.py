from flask import Flask, request
import requests
from telegram import Bot

TOKEN = "666666"
bot = Bot(token=TOKEN)

app = Flask(__name__)

# Simulação de banco simples
pedidos = {}

# Criar pagamento PIX
def criar_pix(user_id, valor):
    url = "https://api.mercadopago.com/v1/payments"
    headers = {
        "Authorization": "Bearer SEU_ACCESS_TOKEN_MP"
    }
    data = {
        "transaction_amount": valor,
        "description": "Compra de mídia",
        "payment_method_id": "pix",
        "payer": {
            "email": f"user{user_id}@test.com"
        }
    }

    r = requests.post(url, json=data, headers=headers)
    res = r.json()

    pedidos[res["id"]] = user_id

    return res["point_of_interaction"]["transaction_data"]["qr_code"], res["id"]

# Webhook (confirma pagamento)
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if "data" in data:
        payment_id = data["data"]["id"]

        url = f"https://api.mercadopago.com/v1/payments/{payment_id}"
        headers = {
            "Authorization": "Bearer SEU_ACCESS_TOKEN_MP"
        }

        r = requests.get(url, headers=headers)
        pagamento = r.json()

        if pagamento["status"] == "approved":
            user_id = pedidos.get(payment_id)

            if user_id:
                bot.send_message(chat_id=user_id, text="Pagamento confirmado! ")
                bot.send_photo(chat_id=user_id, photo=open("midia.jpg", "rb"))

    return "ok"

app.run(host="0.0.0.0", port=5000)
