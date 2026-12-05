from datetime import datetime
from inventario import (
    buscar_producto,
    descontar_stock,
    hay_stock,
    obtener_precio,
)


def calcular_descuento(subtotal, porcentaje=0):
    """Calcula el monto de descuento y el total final dado un porcentaje entre 0 y 100."""
    if isinstance(subtotal, bool) or not isinstance(subtotal, (int, float)) or subtotal < 0:
        return 0.0, 0.0

    if (
        isinstance(porcentaje, bool)
        or not isinstance(porcentaje, (int, float))
        or porcentaje < 0
        or porcentaje > 100
    ):
        return 0.0, round(float(subtotal), 2)

    monto_descuento = round(float(subtotal) * (float(porcentaje) / 100.0), 2)
    total_con_descuento = round(float(subtotal) - monto_descuento, 2)
    return monto_descuento, total_con_descuento


def procesar_venta(ventas, inventario, producto, cantidad, descuento_porcentaje=0):
    """Valida, calcula y registra una venta actualizando el inventario."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return False, "El producto no existe en el inventario."

    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        return False, "La cantidad debe ser mayor a cero."

    if not hay_stock(inventario, nombre_real, cantidad):
        return False, "Stock insuficiente."

    if (
        isinstance(descuento_porcentaje, bool)
        or not isinstance(descuento_porcentaje, (int, float))
        or descuento_porcentaje < 0
        or descuento_porcentaje > 100
    ):
        return False, "El porcentaje de descuento debe estar entre 0 y 100."

    precio_unitario = obtener_precio(inventario, nombre_real)
    subtotal = round(cantidad * precio_unitario, 2)
    monto_descuento, total_venta = calcular_descuento(
        subtotal, descuento_porcentaje)

    ok, msg = descontar_stock(inventario, nombre_real, cantidad)
    if not ok:
        return False, msg

    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ventas.append({
        "fecha": fecha_hora,
        "producto": nombre_real,
        "cantidad": cantidad,
        "precio_unitario": precio_unitario,
        "descuento": monto_descuento,
        "total": total_venta,
        "anulada": False,
    })

    detalle_desc = f" (Descuento: -${monto_descuento:.2f})" if monto_descuento > 0 else ""
    return True, f"Venta registrada con éxito{detalle_desc}. Total a pagar: ${total_venta:.2f}"


def anular_venta(ventas, inventario, indice):
    """Anula una venta por índice (1-based o 0-based) y devuelve las unidades al inventario."""
    if not isinstance(ventas, list) or not ventas:
        return False, "No hay ventas registradas para anular."

    if isinstance(indice, bool) or not isinstance(indice, int):
        return False, "El índice de venta debe ser un número entero."

    if indice < 0 or indice >= len(ventas):
        return False, "Número de venta fuera de rango."

    venta = ventas[indice]
    if venta.get("anulada", False):
        return False, "Esta venta ya se encuentra anulada."

    nombre_real = buscar_producto(inventario, venta["producto"])
    if nombre_real is not None:
        inventario[nombre_real]["stock"] += venta["cantidad"]

    venta["anulada"] = True
    venta["fecha_anulacion"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return True, f"Venta #{indice + 1} ('{venta['producto']}') anulada y stock restaurado."
