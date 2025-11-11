import os
from flask import Flask, request, jsonify
from flask_socketio import SocketIO
from models.user import create_user, get_user, update_user
from utils.data_fetch import get_crypto_prices, get_forex_rates
from werkzeug.security import generate_password_hash, check_password_hash
import threading

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'sparrow_secret_key')
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/api/signup", methods=["POST"])
def signup():
    data = request.json or {}
    create_user(data.get('username',''), generate_password_hash(data.get('password','')))
    return jsonify({"status": "success"})

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json or {}
    user = get_user(data.get('username',''))
    if user and check_password_hash(user['password'], data.get('password','')):
        return jsonify({"status": "success", "user": data.get('username','')})
    return jsonify({"status": "fail"}), 401

def broadcast_market_data():
    while True:
        try:
            cryptos = get_crypto_prices()
            forex = get_forex_rates()
            socketio.emit('market_data', {"crypto": cryptos, "forex": forex})
        except Exception:
            pass
        socketio.sleep(5)

threading.Thread(target=broadcast_market_data, daemon=True).start()

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
