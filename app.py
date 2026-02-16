from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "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"

def ai_reply(message):

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "My Chatbot",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role":"user","content": message}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    if "choices" not in result:
        print(result)
        return "API Error — check terminal"

    return result["choices"][0]["message"]["content"]


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot():
    user = request.form["msg"]
    return ai_reply(user)

if __name__ == "__main__":
    app.run(debug=True)
