import sqlite3
from contextlib import closing

BD = "pedidos.db"


def iniciar():
    with closing(sqlite3.connect(BD)) as conexion, conexion:
        conexion.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
id INTEGER PRIMARY KEY,
producto TEXT NOT NULL,
piezas INTEGER NOT NULL,
cajas INTEGER NOT NULL
)
""")


def guardar(producto, piezas, cajas):
    with closing(sqlite3.connect(BD)) as conexion, conexion:
        cursor = conexion.execute(
            "INSERT INTO pedidos (producto, piezas, cajas) VALUES (?, ?, ?)",
            (producto, piezas, cajas),
        )
        return cursor.lastrowid


def listar():
    with closing(sqlite3.connect(BD)) as conexion:
        conexion.row_factory = sqlite3.Row
        return conexion.execute("SELECT * FROM pedidos ORDER BY id").fetchall()


def obtener(pedido_id):
    with closing(sqlite3.connect(BD)) as conexion:
        conexion.row_factory = sqlite3.Row
        return conexion.execute(
            "SELECT * FROM pedidos WHERE id = ?",
            (pedido_id,),
        ).fetchone()


def renombrar(pedido_id, producto):
    with closing(sqlite3.connect(BD)) as conexion, conexion:
        cursor = conexion.execute(
            "UPDATE pedidos SET producto = ? WHERE id = ?",
            (producto, pedido_id),
        )
        return cursor.rowcount


def eliminar(pedido_id):
    with closing(sqlite3.connect(BD)) as conexion, conexion:
        cursor = conexion.execute(
            "DELETE FROM pedidos WHERE id = ?",
            (pedido_id,),
        )
        return cursor.rowcount