from flask import request, jsonify, Blueprint
media_bp = Blueprint("media", __name__)

@media_bp.post("/calcular_media")
def calcular_media():
    try:
        dados = request.get_json()
        nome = dados.get("nome").strip()
        nota1 = float(dados.get("nota1"))
        nota2 = float(dados.get("nota2"))
        nota3 = float(dados.get("nota3"))
        nota4 = float(dados.get("nota4"))

        if nome == "":
            return jsonify({"Resultado": " O nome do aluno é obrigatório"}),400

        if nota1 <0 or nota1 > 100:
            return jsonify({"Resultado": "A nota 1 deverá ser entro 0 - 10"}),400
        
        if nota2 <0 or nota2 > 100:
            return jsonify({"Resultado": "A nota 2 deverá ser entro 0 - 10"}),400

        if nota3 <0 or nota3 > 100:
            return jsonify({"Resultado": "A nota 3 deverá ser entro 0 - 10"}),400

        if nota4 <0 or nota4 > 100:
            return jsonify({"Resultado": "A nota 4 deverá ser entro 0 - 10"}),400
        
        media= obter_media(nota1, nota2, nota3, nota4)
        classificacao = obter_classificacao(media)

        if 0 <= media < 40:
            classificacao = "Reprovado"
        elif 40 <=  media < 60:
            classificacao = "Exame"
        else:
            classificacao = "Aprovado"

        return jsonify({"Nome": nome, 
                         "Média": media, 
                         "Classificação": classificacao})         


    except ValueError:
        return jsonify({"Resultado": "As notas deverão ser númericas"}), 400
        

    except Exception as e:
        return jsonify({"Resultado": f"Ocorreu um erro geral: {str(e)}"}), 500 

def obter_media(n1, n2, n3, n4):
    media = (n1+n2+n3+n4) / 4
    return media 
def obter_classificacao(media):
    if 0 <= media < 40:
        return "Reprovado"
    elif 40 <= media < 60:
        return "Exame"
    else:
        return "Aprovado"

    return classificacao      