from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    payload = {
        "model": MODEL_NAME,
        "prompt": user_input,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        return jsonify({"reply": response.json().get("response", "Нет ответа от модели")})
    except Exception as e:
        return jsonify({"reply": f"Ошибка: {str(e)}. Проверьте, запущен ли Ollama."}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
