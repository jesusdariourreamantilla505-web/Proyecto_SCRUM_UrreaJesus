import json
import os

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(CARPETA, "datos.json")
ESTADOS = ["Recibida", "Diagnóstico", "Reparación", "Lista", "Entregada"]


class ErrorDatos(Exception):
    """El archivo datos.json existe pero no se puede leer."""


def datos_iniciales():
    return {
        "mecanicos": [
            {"id": 1, "nombre": "Mecánico 1"},
            {"id": 2, "nombre": "Mecánico 2"},
            {"id": 3, "nombre": "Mecánico 3"},
        ],
        "clientes": [],
        "motos": [],
        "ordenes": [],
    }


def cargar(ruta=RUTA):
    if not os.path.exists(ruta):
        datos = datos_iniciales()
        guardar(datos, ruta)
        return datos
    try:
        with open(ruta, encoding="utf-8") as f:
            datos = json.load(f)
    except (json.JSONDecodeError, OSError) as error:
        raise ErrorDatos(
            f"⚠️ No se pudo leer {os.path.basename(ruta)}."
        ) from error

    for clave, valor in datos_iniciales().items():
        datos.setdefault(clave, valor)
    return datos


def guardar(datos, ruta=RUTA):
    temporal = ruta + ".tmp"
    with open(temporal, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    os.replace(temporal, ruta)
