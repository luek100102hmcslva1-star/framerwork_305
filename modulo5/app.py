from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


@app.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "GET":
        return render_template("nuevo.html")

    producto = request.form.get("producto", "").strip()
    piezas = request.form.get("piezas", type=int) or 0
    capacidad = request.form.get("capacidad", type=int) or 0

    if len(producto) < 3:
        error = "El nombre del producto debe tener al menos 3 caracteres."
        return render_template("nuevo.html", error=error), 400

    if min(piezas, capacidad) < 1:
        error = "Escribe un producto y cantidades enteras positivas."
        return render_template("nuevo.html", error=error), 400

    cajas = (piezas + capacidad - 1) // capacidad
    return redirect(url_for("resultado", cajas=cajas))


@app.route("/resultado/<int:cajas>")
def resultado(cajas):
    return f'<p>Cajas necesarias: {cajas}</p><p><a href="{url_for("nuevo")}">Capturar otro pedido</a></p>'