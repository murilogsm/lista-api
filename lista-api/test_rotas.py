import dados
from app import app

cliente = app.test_client()


def setup_function():
    dados.itens.clear()
    dados.proximo_id = 1
    cliente.post("/itens", json={"nome": "Estudar"})


def test_listar():
    r = cliente.get("/itens")
    assert r.status_code == 200
    assert len(r.json) == 1


def test_criar():
    r = cliente.post("/itens", json={"nome": "Ler"})
    assert r.status_code == 201
    assert r.json["id"] == 2


def test_criar_sem_nome():
    assert cliente.post("/itens", json={}).status_code == 400


def test_editar():
    r = cliente.put("/itens/1", json={"feito": True})
    assert r.status_code == 200
    assert r.json["feito"] == True


def test_editar_invalido():
    assert cliente.put("/itens/1", json={"feito": "sim"}).status_code == 400


def test_editar_inexistente():
    assert cliente.put("/itens/99", json={"nome": "X"}).status_code == 404


def test_remover():
    assert cliente.delete("/itens/1").status_code == 200


def test_remover_inexistente():
    assert cliente.delete("/itens/99").status_code == 404


def test_rota_inexistente():
    assert cliente.get("/nada").status_code == 404


def test_metodo_nao_permitido():
    assert cliente.patch("/itens").status_code == 405
