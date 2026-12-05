from almacenamiento import cargar_datos, guardar_datos
from inventario import (
    actualizar_precio,
    agregar_producto,
    alertas_stock_bajo,
    buscar_producto,
    reabastecer_producto,
    ver_inventario,
)
from reportes import exportar_reporte_txt, generar_reporte, resumen_por_producto
from ventas import anular_venta, procesar_venta


def _leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")


def _leer_flotante(mensaje):
    while True:
        try:
            return float(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("Error: Debe ingresar un número válido.")


def solicitar_venta(ventas, inventario):
    """Gestiona la interacción por consola para registrar una venta."""
    print("\n--- REGISTRAR VENTA ---")
    consulta = input("Nombre del producto: ").strip()
    producto_real = buscar_producto(inventario, consulta)

    if producto_real is None:
        print("El producto no existe en el inventario.")
        return

    cantidad = _leer_entero("Cantidad vendida: ")
    aplicar_desc = input("¿Aplicar descuento? (s/n): ").strip().lower()
    descuento = 0.0
    if aplicar_desc in ("s", "si", "sí"):
        descuento = _leer_flotante("Porcentaje de descuento (0-100): ")

    exito, mensaje = procesar_venta(
        ventas, inventario, producto_real, cantidad, descuento)
    print(mensaje)

    if exito:
        guardar_datos(ventas, inventario)


def solicitar_agregar_producto(inventario, ventas):
    """Solicita datos y agrega un nuevo producto al inventario."""
    print("\n--- AGREGAR NUEVO PRODUCTO ---")
    nombre = input("Nombre del producto: ").strip()
    precio = _leer_flotante("Precio unitario: ")
    stock = _leer_entero("Stock inicial: ")

    exito, mensaje = agregar_producto(inventario, nombre, precio, stock)
    print(mensaje)
    if exito:
        guardar_datos(ventas, inventario)


def solicitar_reabastecer(inventario, ventas):
    """Solicita producto y cantidad para reabastecer inventario."""
    print("\n--- REABASTECER PRODUCTO ---")
    consulta = input("Nombre del producto: ").strip()
    producto_real = buscar_producto(inventario, consulta)
    if producto_real is None:
        print("El producto no existe en el inventario.")
        return

    cantidad = _leer_entero("Cantidad a agregar: ")
    exito, mensaje = reabastecer_producto(inventario, producto_real, cantidad)
    print(mensaje)
    if exito:
        guardar_datos(ventas, inventario)


def solicitar_actualizar_precio(inventario, ventas):
    """Solicita producto y nuevo precio para actualizarlo."""
    print("\n--- ACTUALIZAR PRECIO ---")
    consulta = input("Nombre del producto: ").strip()
    producto_real = buscar_producto(inventario, consulta)
    if producto_real is None:
        print("El producto no existe en el inventario.")
        return

    nuevo_precio = _leer_flotante("Nuevo precio unitario: ")
    exito, mensaje = actualizar_precio(inventario, producto_real, nuevo_precio)
    print(mensaje)
    if exito:
        guardar_datos(ventas, inventario)


def solicitar_anular_venta(ventas, inventario):
    """Permite anular una venta existente por su número en el reporte."""
    print("\n--- ANULAR VENTA ---")
    if not ventas:
        print("No hay ventas registradas.")
        return

    print(generar_reporte(ventas))
    numero = _leer_entero(
        "Ingrese el número (#) de venta a anular (0 para cancelar): ")
    if numero == 0:
        print("Operación cancelada.")
        return

    exito, mensaje = anular_venta(ventas, inventario, numero - 1)
    print(mensaje)
    if exito:
        guardar_datos(ventas, inventario)


def mostrar_alertas_stock(inventario):
    """Muestra los productos con stock bajo según un umbral."""
    umbral = _leer_entero(
        "Umbral de stock bajo (por defecto 5, ingrese 0 para usar 5): ")
    umbral_efectivo = 5 if umbral <= 0 else umbral
    alertas = alertas_stock_bajo(inventario, umbral_efectivo)

    if not alertas:
        print(
            f"\nTodos los productos tienen más de {umbral_efectivo} unidades en stock.")
        return

    print(f"\n--- ALERTAS DE STOCK BAJO (<= {umbral_efectivo}) ---")
    for prod, stock in alertas:
        print(f"Producto: {prod} | Stock actual: {stock}")


def main():
    ventas, inventario = cargar_datos()

    while True:
        print("\n=== SISTEMA DE REGISTRO DE VENTAS ===")
        print("1. Registrar venta")
        print("2. Ver reporte de ventas")
        print("3. Ver resumen por producto")
        print("4. Anular venta")
        print("5. Ver inventario")
        print("6. Agregar producto")
        print("7. Reabastecer producto")
        print("8. Actualizar precio")
        print("9. Alertas de stock bajo")
        print("10. Exportar reporte a TXT")
        print("11. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            solicitar_venta(ventas, inventario)
        elif opcion == "2":
            print(generar_reporte(ventas))
        elif opcion == "3":
            print(resumen_por_producto(ventas))
        elif opcion == "4":
            solicitar_anular_venta(ventas, inventario)
        elif opcion == "5":
            print(ver_inventario(inventario))
        elif opcion == "6":
            solicitar_agregar_producto(inventario, ventas)
        elif opcion == "7":
            solicitar_reabastecer(inventario, ventas)
        elif opcion == "8":
            solicitar_actualizar_precio(inventario, ventas)
        elif opcion == "9":
            mostrar_alertas_stock(inventario)
        elif opcion == "10":
            _, mensaje = exportar_reporte_txt(ventas)
            print(mensaje)
        elif opcion == "11":
            guardar_datos(ventas, inventario)
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
