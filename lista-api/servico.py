from exception import ErroValidacao, NaoEncontrado
import dados

def listar():
    return dados.listar()

def buscar(id):
    item = dados.buscar(id)
    if not item:
        raise NaoEncontrado("Item não encontrado")
    return item

def criar(corpo):
    if type(corpo) != dict or not corpo.get("nome"):
        raise ErroValidacao("Nome é obrigatório")
    return dados.criar(corpo["nome"])

def editar(id, corpo):
    item = buscar(id)
    if type(corpo) != dict or not corpo:
        raise ErroValidacao("Dados inválidos")
    if "nome" in corpo:
        if not corpo["nome"]:
            raise ErroValidacao("Nome não pode ser vazio")
        item["nome"] = corpo["nome"]
    if "feito" in corpo:
        if type(corpo["feito"]) != bool:
            raise ErroValidacao("Feito deve ser true ou false")
        item["feito"] = corpo["feito"]
    return item

def remover(id):
    dados.remover(buscar(id))
    return {"mensagem": "Item removido"}
