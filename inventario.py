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


def agregar_producto(inventario, nombre, precio, stock):
    """Agrega un nuevo producto al inventario validando nombre, precio y stock."""
    if not isinstance(nombre, str):
        return False, "El nombre del producto no es válido."

    nombre_limpio = " ".join(nombre.strip().split())
    if not nombre_limpio:
        return False, "El nombre del producto no puede estar vacío."

    if buscar_producto(inventario, nombre_limpio) is not None:
        return False, f"El producto '{nombre_limpio}' ya existe en el inventario."

    if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
        return False, "El precio debe ser un número mayor a cero."

    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        return False, "El stock inicial debe ser un número entero mayor o igual a cero."

    nombre_formateado = nombre_limpio.title()
    inventario[nombre_formateado] = {
        "precio": round(float(precio), 2),
        "stock": stock,
    }
    return True, f"Producto '{nombre_formateado}' agregado con éxito."


def reabastecer_producto(inventario, producto, cantidad):
    """Suma unidades al stock de un producto existente."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return False, "El producto no existe en el inventario."

    if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
        return False, "La cantidad a reabastecer debe ser un entero mayor a cero."

    inventario[nombre_real]["stock"] += cantidad
    nuevo_stock = inventario[nombre_real]["stock"]
    return True, f"Stock de '{nombre_real}' actualizado. Nuevo stock: {nuevo_stock}."


def actualizar_precio(inventario, producto, nuevo_precio):
    """Actualiza el precio unitario de un producto existente."""
    nombre_real = buscar_producto(inventario, producto)
    if nombre_real is None:
        return False, "El producto no existe en el inventario."

    if (
        isinstance(nuevo_precio, bool)
        or not isinstance(nuevo_precio, (int, float))
        or nuevo_precio <= 0
    ):
        return False, "El nuevo precio debe ser un número mayor a cero."

    precio_redondeado = round(float(nuevo_precio), 2)
    inventario[nombre_real]["precio"] = precio_redondeado
    return True, f"Precio de '{nombre_real}' actualizado a ${precio_redondeado:.2f}."


def alertas_stock_bajo(inventario, umbral=5):
    """Devuelve una lista de tuplas (producto, stock) con stock menor o igual al umbral."""
    if isinstance(umbral, bool) or not isinstance(umbral, int) or umbral < 0:
        umbral = 5

    alertas = []
    for producto, datos in inventario.items():
        if datos["stock"] <= umbral:
            alertas.append((producto, datos["stock"]))
    return alertas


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
