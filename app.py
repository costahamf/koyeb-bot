from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Бот работает! 🤖"

@app.route('/health')
def health():
    # Koyeb может пинговать этот адрес для проверки здоровья
    return "OK", 200

if __name__ == "__main__":
    # Слушаем порт, который даст Koyeb (по умолчанию 8000)
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)
