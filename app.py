# 1. Objetivo - Criar umaAPI que disponibiliza a consulta, criação, edição e exclusão de livros.
# 2. URL base - localhost 
# 3. Endpoints - 
    # - localhost/livros (GET)
    # - localhost/livros/id (GET)
    # - localhost/livros/id (PUT)
    # - localhost/livros/id (DELETE)
# 4. Quais recursos - Livros


from flask import Flask, jsonify, request

app = Flask(__name__)

# Dados simulados de livros
livros = [
    {"id": 1, "titulo": "Livro 1", "autor": "Autor 1", "ano": 2020},
    {"id": 2, "titulo": "Livro 2", "autor": "Autor 2", "ano": 2021},
    {"id": 3, "titulo": "Livro 3", "autor": "Autor 3", "ano": 2022}
]

# Endpoint para obter todos os livros
@app.route('/livros', methods=['GET'])
def get_livros():
    return jsonify(livros)

# Endpoint para obter um livro específico por ID
@app.route('/livros/<int:id>', methods=['GET'])
def get_livro(id):
    livro = next((livro for livro in livros if livro["id"] == id), None)
    if livro:
        return jsonify(livro)
    return jsonify({"error": "Livro não encontrado"}), 404

# Endpoint para criar um novo livro
@app.route('/livros', methods=['POST'])
def create_livro():
    data = request.get_json()
    novo_livro = {
        "id": len(livros) + 1,
        "titulo": data["titulo"],
        "autor": data["autor"],
        "ano": data["ano"]
    }
    livros.append(novo_livro)
    return jsonify(novo_livro), 201

# Endpoint para atualizar um livro existente
@app.route('/livros/<int:id>', methods=['PUT'])
def update_livro(id):
    livro = next((livro for livro in livros if livro["id"] == id), None)
    if not livro:
        return jsonify({"error": "Livro não encontrado"}), 404

    data = request.get_json()
    livro.update(data)
    return jsonify(livro)

# Endpoint para excluir um livro
@app.route('/livros/<int:id>', methods=['DELETE'])
def delete_livro(id):
    global livros
    livros = [livro for livro in livros if livro["id"] != id]
    return jsonify({"message": "Livro excluído com sucesso"})

if __name__ == '__main__':
    app.run(debug=True)