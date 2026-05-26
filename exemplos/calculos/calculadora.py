from flask import request, jsonify, Blueprint

calculadora_bp = Blueprint('calculadora', __name__)

@calculadora_bp.post("/soma")
def somar():
    dados = request.get_json()
    numero1 = dados.get("num1")
    numero2 = dados.get("num2")
    resultado = numero1 + numero2
    return jsonify({"soma": resultado})

@calculadora_bp.post("/subtracao")
def subtrair():
    dados = request.get_json()
    numero1 = dados.get("num1")
    numero2 = dados.get("num2")
    resultado = numero1 - numero2
    return jsonify({"subtracao": resultado})

@calculadora_bp.post("/multiplicacao")
def multiplicar():
    dados = request.get_json()
    numero1 = dados.get("num1")
    numero2 = dados.get("num2")
    resultado = numero1 * numero2
    return jsonify({"multiplicacao": resultado})

@calculadora_bp.post("/divisao")
def dividir():
    dados = request.get_json()
    numero1 = dados.get("num1")
    numero2 = dados.get("num2")
    if numero2 == 0:
        return jsonify({"erro": "Divisão por zero não é permitida."}), 400
    resultado = numero1 / numero2
    return jsonify({"divisao": resultado})