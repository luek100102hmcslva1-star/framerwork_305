from flask import Flask, abort, request, url_for

app = Flask(__name__)

PEDIDOS = {
    1: "Cuadernos",
    2: "Lápices",
    3: "Borradores",
}


@app.route("/pedido/<int:pedido_id>")
def detalle(pedido_id):
    producto = PEDIDOS.get(pedido_id)
    if producto is None:
        abort(404)
    return f"Pedido {pedido_id}: {producto}"


@app.route("/buscar")
def buscar():
    texto = request.args.get("producto", "").strip()
    for pedido_id, producto in PEDIDOS.items():
        if producto.casefold() == texto.casefold():
            enlace = url_for("detalle", pedido_id=pedido_id)
            return f'<a href="{enlace}">Ver pedido</a>'
    return "Sin resultados"


@app.route("/catalogo")
def catalogo():
    elementos = []
    for pedido_id, producto in PEDIDOS.items():
        enlace = url_for("detalle", pedido_id=pedido_id)
        elementos.append(f'<li><a href="{enlace}">{producto}</a></li>')
    return f"<h1>Catálogo</h1><ul>{''.join(elementos)}</ul>"
