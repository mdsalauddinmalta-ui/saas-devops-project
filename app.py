from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message='Welcome to SaaS DevOps Demo')

@app.route('/health')
def health():
    return jsonify(status='healthy'), 200

def calculate_total(price, quantity):
    return price * quantity

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
