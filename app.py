import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for trades (or use free DB later)
trades = []

# POST endpoint for master bot to send trades
@app.route('/trade', methods=['POST'])
def receive_trade():
    data = request.json
    symbol = data.get('symbol')
    action = data.get('action')
    lot = data.get('lot')
    timestamp = data.get('timestamp')
    trades.append({'symbol': symbol, 'action': action, 'lot': lot, 'timestamp': timestamp})
    return jsonify({'status': 'Trade received', 'symbol': symbol, 'action': action})

# GET endpoint for slave bot to fetch trades
@app.route('/trades', methods=['GET'])
def get_trades():
    return jsonify(trades)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))