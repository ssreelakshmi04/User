import os
from flask import Flask, render_template, request, jsonify, send_file

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route('/')
def index():
    try:
        return send_file('index.html')
    except FileNotFoundError:
        return "index.html not found. Make sure it's in the same directory.", 404

@app.route('/submit', methods=['POST'])
def submit_message():
    if request.is_json:
        data = request.json
        name = data.get('name')
        message = data.get('message')

        if name and message:
            print(f"Received Name: {name}, Message: {message}")
            return jsonify({"status": "success", "message": "Data received successfully!"}), 200
        else:
            return jsonify({"status": "error", "message": "Name and message are required."}), 400
    else:
        return jsonify({"status": "error", "message": "Request must be JSON."}), 415

if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))