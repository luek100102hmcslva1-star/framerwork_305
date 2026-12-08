from flask import Flask, abort, redirect, render_template, request, url_for
import db

app = Flask(__name__)
db.iniciar()


@app.route("/")
def inicio():
    return render_template("pedidos.html", pedidos=db.listar())


@app.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return render_template("nuevo.html")
    producto = request.form.get("producto", "").strip()
    piezas = request.form.get("piezas", type=int) or 0
    capacidad = request.form.get("capacidad", type=int) or 0
    if not producto or min(piezas, capacidad) < 1:
        error = "Escribe un producto y cantidades enteras positivas."
        return render_template("nuevo.html", error=error), 400
    cajas = (piezas + capacidad - 1) // capacidad
    db.guardar(producto, piezas, cajas)
    return redirect(url_for("inicio"))


@app.route("/pedido/<int:pedido_id>")
def detalle(pedido_id):
    pedido = db.obtener(pedido_id)
    if pedido is None:
        abort(404)
    return render_template("detalle.html", pedido=pedido)


@app.route("/pedido/<int:pedido_id>/renombrar", methods=["POST"])
def renombrar_pedido(pedido_id):
    pedido = db.obtener(pedido_id)
    if pedido is None:
        abort(404)
    producto = request.form.get("producto", "").strip()
    if not producto:
        error = "Escribe un nombre válido para el producto."
        return render_template("detalle.html", pedido=pedido, error=error), 400
    db.renombrar(pedido_id, producto)
    return redirect(url_for("detalle", pedido_id=pedido_id))


@app.route("/pedido/<int:pedido_id>/eliminar", methods=["POST"])
def eliminar_pedido(pedido_id):
    pedido = db.obtener(pedido_id)
    if pedido is None:
        abort(404)
    db.eliminar(pedido_id)
    return redirect(url_for("inicio"))