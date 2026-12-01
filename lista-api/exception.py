from flask import jsonify


class ErroValidacao(Exception):
    pass


class NaoEncontrado(Exception):
    pass


def registrar(app):
    @app.errorhandler(ErroValidacao)
    def erro_400(e):
        return jsonify({"erro": str(e)}), 400

    @app.errorhandler(NaoEncontrado)
    def erro_404(e):
        return jsonify({"erro": str(e)}), 404

    @app.errorhandler(404)
    def rota_404(e):
        return jsonify({"erro": "Rota não encontrada"}), 404

    @app.errorhandler(405)
    def erro_405(e):
        return jsonify({"erro": "Método não permitido"}), 405

    @app.errorhandler(Exception)
    def erro_500(e):
        return jsonify({"erro": "Erro interno do servidor"}), 500
