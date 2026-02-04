from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app) # Erlaubt den Zugriff von deiner Webseite

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json.get("message")
    api_key = os.environ.get("GEMINI_API_KEY")
    # Nutzt das schnelle Gemini 1.5 Flash Modell
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    
    payload = {
        "contents": [{"parts": [{"text": user_msg}]}],
        "systemInstruction": {"parts": [{"text": "Du bist der BALTON Assistent. Antworte kurz auf Deutsch zu Regalsystemen."}]}
    }
    
    response = requests.post(url, json=payload)
    result = response.json()
    reply = result['candidates'][0]['content']['parts'][0]['text']
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)
