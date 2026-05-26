from flask import Blueprint, request, jsonify
import requests

api_bp = Blueprint("api",__name__)
API URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

@api_bp.get("/cotacao_dolar")
def cotacao_dolar():
    try:
        request = requests.get(API_URL)

        if request.status_code != 200:
            return jsonify({"status": f"Erro ao chamar a API. Status: {request.status_code}"})
        
        dados_cotacao = request.json()

        valor = dados_cotacao ['USDBRL']['bid']
        moeda = dados_cotacao['USDBRL']['name']


        return jsonify({
            "status": "sucesso",
            "moeda": moeda,
            "valor_real": valor
        })





    except Exception as e:
        return jsonify({"status": "erro", "mensagem": f"Erro GERAL: {str(e)}"})
        