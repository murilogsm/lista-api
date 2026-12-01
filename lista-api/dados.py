itens = []
proximo_id = 1

def listar():
    return itens

def buscar(id):
    for item in itens:
        if item["id"] == id:
            return item

def criar(nome):
    global proximo_id
    item = {"id": proximo_id, "nome": nome, "feito": False}
    itens.append(item)
    proximo_id += 1
    return item

def remover(item):
    itens.remove(item)
