from flask import request, jsonify, Blueprint

laco_repeticao_bp = Blueprint("laco_repeticao", __name__)

@laco_repeticao_bp.post("/somar_for")
def somar_for():
    try:

        dados = request.get_json()
        precos = dados.get("precos")
        total =  0 

        for valor in precos:
            total + total +valor

        return jsonify({"Total dos valores": total})




    except Exception as e:
        return jsonify({"Resultado": f"Ocorreu um erro geral: {str(e)}"}), 500    
    

    @laco_repeticao_bp.post("/soma_while")
    def somar_com_while():
        try:  

            dados = request.get_json()
            precos = dados.get("precos")
            contador = 0 

            while i < len(precos):
                total += precos[i]



        except Exception as e:
         return jsonify({"Resultado": f"Ocorreu um erro geral: {str(e)}"}), 500 

        