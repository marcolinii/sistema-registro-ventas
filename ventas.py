from datetime import datetime


def calcular_descuento(subtotal, porcentaje):
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    return round(subtotal * porcentaje / 100, 2)


def procesar_venta(ventas, producto, cantidad, precio_unitario, porcentaje_descuento=0):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a 0.")
    if precio_unitario < 0:
        raise ValueError("El precio unitario no puede ser negativo.")

    subtotal = round(cantidad * precio_unitario, 2)
    descuento = calcular_descuento(subtotal, porcentaje_descuento)
    venta = {
        "id": len(ventas) + 1,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "producto": producto,
        "cantidad": cantidad,
        "precio_unitario": precio_unitario,
        "subtotal": subtotal,
        "descuento": descuento,
        "total": round(subtotal - descuento, 2),
        "anulada": False,
    }
    ventas.append(venta)
    return venta
