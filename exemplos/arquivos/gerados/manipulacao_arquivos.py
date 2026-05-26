from flask import request, Blueprint, jsonify
import os

arquivo_bp = Blueprint("arquivo", __name__)

DIRETORIO_ARQUIVOS = "arquivos/gerados"

def verificar_arquivo(caminho_completo):
    if not os.path.exists(caminho_completo):
        return False
    return True

@arquivo_bp.delete("/deletar-arquivo")
def deletar():
    try:
        dados = request.get_json()
        nome_arquivo = dados.get("nome").strip()

        if nome_arquivo == "":
            return jsonify({"status": "error", "message": "Informar o nome do arquivo"}), 400
        
        caminho_completo = os.path.join(DIRETORIO_ARQUIVOS, nome_arquivo)
        if not verificar_arquivo(caminho_completo):
            return jsonify({"status": "error", "message": "Arquivo não encontrado"}), 404
        
        os.remove(caminho_completo)
        return jsonify({"status": "success", "message": "Arquivo deletado com sucesso"}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": f"Ocorreu um erro geral: {str(e)}"}), 500 

@arquivo_bp.put("/alterar-arquivo")
def alterar():
    try:

        dados = request.get_json()
        nome_arquivo = dados.get("nome").strip()
        novo_conteudo = dados.get("conteudo").strip()

        if nome_arquivo == "" or novo_conteudo == "":
            return jsonify({"status": "error", "message": "Informar o nome e conteúdo do arquivo"}), 400
        
        caminho_completo = os.path.join(DIRETORIO_ARQUIVOS, nome_arquivo)
        if not verificar_arquivo(caminho_completo):
            return jsonify({"status": "error", "message": "Arquivo não encontrado"}), 404
        
        with open(caminho_completo, 'w', encoding='utf-8') as arquivo:
            arquivo.write(novo_conteudo)
        return jsonify({"status": "success", "message": "Arquivo alterado com sucesso"}), 200



    except Exception as e:        
        return jsonify({"status": "error", "message": f"Ocorreu um erro geral: {str(e)}"}), 500    

@arquivo_bp.get("/listar-arquivos")
def listar():
    arquivos = os.listdir(DIRETORIO_ARQUIVOS)
    lista_arquivos = []

    for item_arquivo in arquivos:
        caminho_completo = os.path.join(DIRETORIO_ARQUIVOS, item_arquivo)

        conteudo = ""

        with open(caminho_completo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()
        lista_arquivos.append({"nome": item_arquivo, 
                               "conteudo": conteudo})

    return jsonify({"status": "success", "arquivos": lista_arquivos}), 200


@arquivo_bp.post("/criar-arquivo")
def criar():
    try:
        dados = request.get_json()

        nome_arquivo = dados.get("nome")
        conteudo = dados.get("conteudo")

        if nome_arquivo == "" or conteudo == "":
            return jsonify({"status": "error", "message": "Informar o nome e conteúdo do arquivo"}), 400
        
        if not os.pathexists(DIRETORIO_ARQUIVOS):
            os.makedirs(DIRETORIO_ARQUIVOS)

            caminho_completo = os.path.join(DIRETORIO_ARQUIVOS, nome_arquivo)
            if verificar_arquivo(caminho_completo):
                return jsonify({"status": "error", "message": "Arquivo já existe"}), 400

            with open(caminho_completo, 'w', enconding='utf-8') as arquivo:
                arquivo.write(conteudo)

            return jsonify({"status": "success", "message": "Arquivo criado com sucesso"}), 201
        


    except Exception as e:
        return jsonify({"status": "error", "message": f"Ocorreu um erro geral: {str(e)}"}), 500  
