from flask import Blueprint, jsonify, request
import servico

rotas = Blueprint("rotas", __name__)

@rotas.get("/itens")
def listar():
    return jsonify(servico.listar())

@rotas.post("/itens")
def criar():
    return jsonify(servico.criar(request.get_json(silent=True))), 201

@rotas.put("/itens/<int:id>")
def editar(id):
    return jsonify(servico.editar(id, request.get_json(silent=True)))

@rotas.delete("/itens/<int:id>")
def remover(id):
    return jsonify(servico.remover(id))
