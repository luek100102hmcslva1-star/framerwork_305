from pathlib import Path
from tempfile import TemporaryDirectory
import db

with TemporaryDirectory() as carpeta:
    db.BD = str(Path(carpeta) / "pruebas.db")
    from app import app

    cliente = app.test_client()
    datos = {"producto": "Cuadernos", "piezas": "25", "capacidad": "8"}
    respuesta = cliente.post("/nuevo", data=datos, follow_redirects=True)
    assert respuesta.status_code == 200
    assert "Cuadernos" in respuesta.get_data(as_text=True)
    pedidos = db.listar()
    assert len(pedidos) == 1 and pedidos[0]["cajas"] == 4

    datos["capacidad"] = "0"
    respuesta = cliente.post("/nuevo", data=datos)
    assert respuesta.status_code == 400
    assert len(db.listar()) == 1

print("Pruebas correctas")