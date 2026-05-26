from flask import request, jsonify, Blueprint

calculadora_2_bp = Blueprint("calculadora_2", __name__)

@calculadora_2_bp.post("/calculadora_resposta")
def calcular():
    try:
        dados = request.get_json()
        numero1 =float(dados.get("num1"))
        numero2 = float(dados.get("num2"))
        operador = dados.get("op")

        if operador == "+":
            resultado = numero1 + numero2
            return jsonify({"soma": resultado})
        elif operador == "-":
            resultado = numero1 - numero2
            return jsonify({"subtracao": resultado})
        elif operador == "x":
            resultado = numero1 * numero2
            return jsonify({"multiplicacao": resultado})
        elif operador == "/":
            if numero2 == 0:
                return jsonify({"erro": "Divisão por zero não é permitida."}), 400
            resultado = numero1 / numero2
        else:
            resultado = "Operador inexistente"
        return jsonify({"Resultado": resultado})
    except ValueError:
        return jsonify({"Resultado": "Revise as informações"}),400
    except Exception as e:
        return jsonify({"Resultado": f"Ocorreu um erro geral: {str(e)}"}), 500