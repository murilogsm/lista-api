from flask import Flask
from rotas import rotas
import exception

app = Flask(__name__)
app.register_blueprint(rotas)
exception.registrar(app)

if __name__ == "__main__":
    app.run(debug=True)
