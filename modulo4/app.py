from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def inicio():
    pedidos = [
        {"id": 1, "producto": "Cuadernos", "cantidad": 25},
        {"id": 2, "producto": "Lápices", "cantidad": 40},
    ]
    return render_template("pedidos.html", pedidos=pedidos)