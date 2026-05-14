"""
Anthropic API Proxy — lokalny serwer Flask
Uruchomienie:
  1. pip install -r requirements.txt
  2. set ANTHROPIC_API_KEY=sk-ant-...   (Windows)
     export ANTHROPIC_API_KEY=sk-ant-... (Mac/Linux)
  3. python proxy.py
  4. Proxy działa na http://localhost:5050
"""

import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # pozwala na wywołania z przeglądarki (claude.ai)

ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")


@app.route("/health", methods=["GET"])
def health():
    has_key = bool(ANTHROPIC_API_KEY)
    return jsonify({"status": "ok", "api_key_set": has_key})


@app.route("/v1/messages", methods=["POST"])
def proxy_messages():
    if not ANTHROPIC_API_KEY:
        return jsonify({"error": {"message": "Brak ANTHROPIC_API_KEY w zmiennych środowiskowych."}}), 500

    payload = request.get_json()
    if not payload:
        return jsonify({"error": {"message": "Brak treści JSON w żądaniu."}}), 400

    headers = {
        "Content-Type": "application/json",
        "x-api-key": ANTHROPIC_API_KEY,
        "anthropic-version": "2023-06-01",
    }

    try:
        resp = requests.post(ANTHROPIC_API_URL, json=payload, headers=headers, timeout=60)
        return jsonify(resp.json()), resp.status_code
    except requests.exceptions.Timeout:
        return jsonify({"error": {"message": "Timeout — API nie odpowiedziało w ciągu 60s."}}), 504
    except Exception as e:
        return jsonify({"error": {"message": str(e)}}), 500


if __name__ == "__main__":
    if not ANTHROPIC_API_KEY:
        print("\n⚠️  UWAGA: Nie znaleziono zmiennej ANTHROPIC_API_KEY!")
        print("   Ustaw ją przed uruchomieniem:\n")
        print("   Windows:   set ANTHROPIC_API_KEY=sk-ant-...")
        print("   Mac/Linux: export ANTHROPIC_API_KEY=sk-ant-...\n")
    else:
        print(f"\n✅ API key wczytany ({ANTHROPIC_API_KEY[:12]}...)")

    print("🚀 Proxy startuje na http://localhost:5050\n")
    app.run(host="0.0.0.0", port=5050, debug=False)