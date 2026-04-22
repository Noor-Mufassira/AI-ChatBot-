from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# 🔑 Put your API key
API_KEY = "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"

# Function to get AI response
def get_ai_response(message):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [{"role": "user", "content": message}]
    }

    response = requests.post(url, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

# Homepage route
@app.route("/")
def home():
    return render_template("index.html")

# Chat route
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    ai_reply = get_ai_response(user_message)
    return jsonify({"reply": ai_reply})

if __name__ == "__main__":
    app.run(debug=True)