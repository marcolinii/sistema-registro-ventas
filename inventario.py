def buscar_producto(inventario, consulta):
    """Devuelve el nombre exacto del producto en el inventario."""
    if not isinstance(consulta, str):
        return None
    objetivo = consulta.strip().lower()
    if not objetivo:
        return None
    for nombre in inventario:
        if nombre.lower() == objetivo:
            return nombre
    return None


def producto_existe(inventario, producto):
    """Verifica si un producto existe en el inventario."""
    return buscar_producto(inventario, producto) is not None


def hay_stock(inventario, producto, cantidad):
    """Verifica de forma segura si hay stock suficiente para una cantidad positiva."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return False
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        return False
    return inventario[nombre_real]["stock"] >= cantidad


def obtener_precio(inventario, producto):
    """Devuelve el precio unitario de un producto o None si no existe."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return None
    return inventario[nombre_real]["precio"]


def descontar_stock(inventario, producto, cantidad):
    """Descuenta la cantidad vendida validando existencia, tipo y disponibilidad."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return False, "El producto no existe en el inventario."
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        return False, "La cantidad debe ser un entero mayor a cero."
    if inventario[nombre_real]["stock"] < cantidad:
        return False, "Stock insuficiente."

    inventario[nombre_real]["stock"] -= cantidad
    return True, "Stock actualizado."


def ver_inventario(inventario):
    """Construye el texto con el detalle del inventario disponible."""
    if not inventario:
        return "\nNo hay productos registrados en el inventario."

    lineas = ["\n--- INVENTARIO DISPONIBLE ---"]
    for producto, datos in inventario.items():
        lineas.append(
            f"Producto: {producto} | Precio: ${datos['precio']:.2f} | Stock: {datos['stock']}"
        )
    return "\n".join(lineas)
