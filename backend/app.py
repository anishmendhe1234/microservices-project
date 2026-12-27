from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Backend Microservice",
        "status": "Running"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route('/api/users')
def users():
    return jsonify({
        "users": [
            {"id": 1, "name": "Anish"},
            {"id": 2, "name": "Xz380"}
        ]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
