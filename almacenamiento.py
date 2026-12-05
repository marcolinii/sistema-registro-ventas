from datetime import datetime
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_VENTAS = os.path.join(BASE_DIR, "ventas.json")
ARCHIVO_INVENTARIO = os.path.join(BASE_DIR, "inventario.json")

INVENTARIO_INICIAL = {
    "Arroz": {"precio": 4.50, "stock": 50},
    "Azúcar": {"precio": 3.80, "stock": 30},
    "Aceite": {"precio": 9.20, "stock": 20},
}


def _respaldar_archivo_danado(ruta_archivo):
    """Renombra un archivo JSON dañado para evitar pérdida silenciosa."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta_respaldo = f"{ruta_archivo}.{timestamp}.bak"
    try:
        os.replace(ruta_archivo, ruta_respaldo)
    except OSError:
        pass


def _cargar_json_seguro(ruta_archivo, valor_por_defecto):
    """Carga un archivo JSON de forma segura antes archivos vacíos, corruptos o inexistentes."""
    if not os.path.exists(ruta_archivo):
        return valor_por_defecto
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            contenido = f.read().strip()
            if not contenido:
                return valor_por_defecto
            datos = json.loads(contenido)
    except (json.JSONDecodeError, OSError):
        _respaldar_archivo_danado(ruta_archivo)
        return valor_por_defecto
    if type(datos) is not type(valor_por_defecto):
        _respaldar_archivo_danado(ruta_archivo)
        return valor_por_defecto
    return datos


def cargar_datos():
    """Carga el inventario y las ventas desde archivos JSON si existen."""
    inventario_cargado = _cargar_json_seguro(
        ARCHIVO_INVENTARIO,
        {k: dict(v) for k, v in INVENTARIO_INICIAL.items()},
    )
    ventas_cargadas = _cargar_json_seguro(ARCHIVO_VENTAS, [])
    return ventas_cargadas, inventario_cargado


def guardar_datos(ventas_actuales, inventario_actual):
    """Guarda el estado actual de ventas e inventario en archivos JSON."""
    with open(ARCHIVO_INVENTARIO, "w", encoding="utf-8") as f:
        json.dump(inventario_actual, f, indent=4, ensure_ascii=False)
    with open(ARCHIVO_VENTAS, "w", encoding="utf-8") as f:
        json.dump(ventas_actuales, f, indent=4, ensure_ascii=False)
