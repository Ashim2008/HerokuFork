from flask import Flask
from threading import Thread
import time
import requests
import os

app = Flask('')

@app.route('/')
def home():
    return "Хикка работает 24/7 🚀"

@app.route('/ping')
def ping():
    return "pong"

@app.route('/status')
def status():
    return {
        "status": "online",
        "uptime": "24/7",
        "service": "Heroku Userbot"
    }

def run():
    app.run(host="0.0.0.0", port=8080, debug=False)

def self_ping():
    """Функция для самопинга каждые 5 минут"""
    while True:
        try:
            time.sleep(300)  # 5 минут
            # Получаем URL текущего Replit проекта
            replit_url = os.environ.get('REPL_SLUG')
            if replit_url:
                url = f"https://{replit_url}.replit.dev/"
                requests.get(url, timeout=10)
                print("✅ Self-ping successful")
        except Exception as e:
            print(f"❌ Self-ping failed: {e}")

def keep_alive():
    # Запускаем Flask сервер
    server_thread = Thread(target=run)
    server_thread.daemon = True
    server_thread.start()
    
    # Запускаем самопинг
    ping_thread = Thread(target=self_ping)
    ping_thread.daemon = True
    ping_thread.start()