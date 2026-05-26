from flask import Flask, jsonify, request, send_from_directory
from exemplos.calculos.calculadora import calculadora_bp
from exemplos.condicionais.calculadora_2 import calculadora_2_bp
from exemplos.condicionais.media import media_bp
from exemplos.laco_repeticao.exemplo_laco import laco_repeticao_bp
from exemplos.colecoes.carrinho_compra import carrinho_compra_bp
from exemplos.api.cotacao_dolar import api_bp
app = Flask(__name__)
app.register_blueprint(calculadora_bp)
app.register_blueprint(calculadora_2_bp)
app.register_blueprint(media_bp)
app.register_blueprint(laco_repeticao_bp)
app.register_blueprint(carrinho_compra_bp)

@app.get("/chama-aqui")
def inicial ():
    return "Seja bem vindo ao módulo Python!"

@app.get("/calcular/calculadora")
def calculadora():
    return send_from_directory("paginas/calculos", "calcular.html")

@app.get("/carrinho-compra")
def carrinho():
    return send_from_directory("paginas/colecoes", "compra.html")
