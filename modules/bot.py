from loguru import logger
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import threading
from flask import Flask

TOKEN = os.environ.get("TOKEN")
USERID = os.environ.get("USERID")

# Создание бота — СРАЗУ после получения TOKEN
bot = telebot.TeleBot(TOKEN)

# Flask для health check
flask_app = Flask(__name__)

@flask_app.route('/')
def health_check():
    return "Bot is alive!", 200

def run_flask():
    port = int(os.environ.get('PORT', 10000))
    flask_app.run(host='0.0.0.0', port=port, threaded=True)

threading.Thread(target=run_flask, daemon=True).start()

# Обработчик сообщений
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Бот активен. Команда /stats — статистика.")

# Функция отправки уведомлений
def send_order_notification(order):
    keyboard = InlineKeyboardMarkup()
    button = InlineKeyboardButton("🔗 Откликнуться", url=order['link'])
    keyboard.add(button)
    
    text = f"""🔔 НОВЫЙ ЗАКАЗ!
    
📌 {order['title']}

💰 {order['price']} ₽

👉 Нажми на кнопку, чтобы открыть заказ
"""
    bot.send_message(chat_id=USERID, text=text, reply_markup=keyboard)

if __name__ == '__main__':
    print("🤖 Бот запущен!")
    bot.infinity_polling()