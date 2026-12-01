# Lista API

API REST feita em Python com Flask para gerenciar uma lista de tarefas. Com ela dá para listar, criar, editar e remover itens, sempre trocando dados em JSON. Cada resposta volta com o código HTTP correto, inclusive quando algo dá errado.

Trabalho da disciplina de **Linguagem de Programação**, curso de Análise e Desenvolvimento de Sistemas, UNIFASIPE.

**Alunos:** Murilo Gabriel Santos Marcovicz e Nicolas Cargnin Souza

## Estrutura do projeto

| Arquivo | O que faz |
|---|---|
| `app.py` | Inicia o servidor e registra as rotas e os tratamentos de erro |
| `rotas.py` | Define os endpoints da API |
| `servico.py` | Valida os dados e aplica as regras antes de alterar a lista |
| `dados.py` | Guarda os itens em uma lista na memória |
| `exception.py` | Centraliza o tratamento de erros (400, 404, 405 e 500) |
| `test_rotas.py` | Testes unitários de todas as rotas com pytest |
| `lista-api-requisicoes.json` | Coleção de requisições prontas para importar no Thunder Client ou no Postman |

## Como rodar

1. Instale as dependências:
   ```
   py -m pip install -r requirements.txt
   ```
2. Rode os testes:
   ```
   py -m pytest
   ```
   O resultado esperado é `10 passed`.
3. Ligue a API:
   ```
   py app.py
   ```
   A API fica disponível em `http://127.0.0.1:5000`. Para desligar, aperte `Ctrl + C` no terminal.

> No Linux ou no Mac, troque `py` por `python3`.

## Endpoints

| Método | URL | Body | Resposta de sucesso |
|---|---|---|---|
| GET | `/itens` | — | 200, lista de itens |
| POST | `/itens` | `{"nome": "Estudar"}` | 201, item criado |
| PUT | `/itens/<id>` | `{"nome": "Estudar Python", "feito": true}` | 200, item atualizado |
| DELETE | `/itens/<id>` | — | 200, `{"mensagem": "Item removido"}` |

Exemplo de item:

```json
{ "id": 1, "nome": "Estudar", "feito": false }
```

No PUT dá para mandar só o `nome`, só o `feito` ou os dois.

## Erros tratados

| Código | Quando acontece | Mensagem |
|---|---|---|
| 400 | POST sem `nome` | `Nome é obrigatório` |
| 400 | PUT com body vazio ou inválido | `Dados inválidos` |
| 400 | PUT com `nome` vazio | `Nome não pode ser vazio` |
| 400 | PUT com `feito` diferente de `true` ou `false` | `Feito deve ser true ou false` |
| 404 | PUT ou DELETE com um id que não existe | `Item não encontrado` |
| 404 | Rota que não existe | `Rota não encontrada` |
| 405 | Método não aceito pela rota | `Método não permitido` |
| 500 | Erro inesperado no servidor | `Erro interno do servidor` |

Todas as respostas de erro seguem o formato:

```json
{ "erro": "mensagem do erro" }
```

## Observação

Os itens ficam salvos só na memória. Toda vez que a API é reiniciada, a lista começa vazia de novo.
