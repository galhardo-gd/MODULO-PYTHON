from flask import request, jsonify, Blueprint
carrinho_compra_bp = Blueprint("carrinho_compra", __name__ )

precos_produto = {"maça": 2.00, "uva": 3.50}


@carrinho_compra_bp.post("/processar pedido")
def processar_pedido_compra():
    try:
                dados = request.get_json()


                nome_cliente = dados.get("cliente")
                carrinho = dados.get("carrinho")

                if nome_cliente == "":
                       return jsonify({"Resultado": "É necessário informar o nome do cliente"})
                
                if not isinstance(carrinho, list):
                       return jsonify({"Resultado": "O carrinho deve ser uma lista de produtos"}), 400
                
                if not carrinho:
                       return jsonify({"Resultado": "O carrinho de compras está vazio"}), 400
                
                valor_total = 0

                for item in carrinho:
                       if not isinstance(item, dict):
                              return jsonify({"Resultado": "Item Inválido"}), 400
                       produto = item.get("produto").strip()
                       quantidade = item.get("quantidade") 

                       if produto == "" or not isinstance(produto, str):
                              return jsonify({"Resultado": "Produto inválido"}), 400
                       
                       if not isinstance (quantidade, int) or quantidade <= 0:
                                return jsonify({"Resultado": "Quantidade inválida"}), 400
                       
                       if produto not in precos_produto:
                              return jsonify({"Resultado": f"Produto não encontrado"}), 400
                       

                       preco_unitario = precos_produto[produto]
                       valor_item = preco_unitario * quantidade
                       valor_total += valor_item

                       status = ("Processado com Sucesso",200)

                       resposta = {
                              "cliente": nome_cliente,
                              "valor_total": valor_total,
                              "status": status[0],
                              "status_codigo": status[1]
                       }
                       
                return jsonify(resposta)
                      



    except Exception as e:
        return jsonify({"Resultado": f"Ocorreu um erro geral: {str(e)}"}), 500    