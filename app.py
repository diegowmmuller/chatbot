"""
app.py — Servidor Flask para o ChatBot Acadêmico
Expõe a lógica do brain.py via API REST e serve a interface web.
"""

# pyrefly: ignore [missing-import]
from flask import Flask, request, jsonify, render_template
from brain import gerar_resposta

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    mensagem = data.get("mensagem", "").strip()

    if not mensagem:
        return jsonify({"erro": "Mensagem vazia"}), 400

    resultado = gerar_resposta(mensagem)
    return jsonify(resultado)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
