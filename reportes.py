import os


def generar_reporte(ventas):
    """Genera el reporte detallado de ventas en formato texto."""
    if not ventas:
        return "No hay ventas registradas todavía."

    lineas = ["\n--- REPORTE DE VENTAS ---"]
    ingreso_total = 0.0

    for i, v in enumerate(ventas, start=1):
        fecha = v.get("fecha", "Sin fecha")
        precio_u = v.get("precio_unitario")
        descuento = v.get("descuento", 0.0)
        anulada = v.get("anulada", False)

        detalle_precio = f" (${precio_u:.2f} c/u)" if isinstance(precio_u,
                                                                 (int, float)) else ""
        detalle_desc = f" | Desc: -${descuento:.2f}" if isinstance(
            descuento, (int, float)) and descuento > 0 else ""
        estado = " [ANULADA]" if anulada else ""

        lineas.append(
            f"#{i} [{fecha}] Producto: {v['producto']} | Cant: {v['cantidad']}{detalle_precio}{detalle_desc} | Total: ${v['total']:.2f}{estado}"
        )

        if not anulada:
            ingreso_total += v["total"]

    lineas.append(f"\nIngreso total neto (sin anuladas): ${ingreso_total:.2f}")
    return "\n".join(lineas)


def resumen_por_producto(ventas):
    """Agrupa unidades vendidas e ingresos netos por producto."""
    if not ventas:
        return "\nNo hay ventas registradas para generar un resumen."
    resumen = {}
    for v in ventas:
        if v.get("anulada", False):
            continue
        prod = v["producto"]
        if prod not in resumen:
            resumen[prod] = {"unidades": 0, "ingresos": 0.0}
        resumen[prod]["unidades"] += v["cantidad"]
        resumen[prod]["ingresos"] = round(
            resumen[prod]["ingresos"] + v["total"], 2)
    if not resumen:
        return "\nTodas las ventas registradas están anuladas."
    lineas = ["\n--- RESUMEN POR PRODUCTO (VENTAS ACTIVAS) ---"]
    for prod, datos in sorted(resumen.items(), key=lambda item: item[1]["ingresos"], reverse=True):
        lineas.append(
            f"Producto: {prod} | Unidades vendidas: {datos['unidades']} | Ingresos: ${datos['ingresos']:.2f}"
        )
    return "\n".join(lineas)


def exportar_reporte_txt(ventas, ruta_archivo=None):
    """Exporta el reporte de ventas y resumen por producto a un archivo de texto."""
    if ruta_archivo is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        ruta_archivo = os.path.join(base_dir, "reporte_ventas.txt")

    contenido = f"{generar_reporte(ventas).lstrip()}\n\n{resumen_por_producto(ventas).lstrip()}\n"
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            f.write(contenido)
        return True, f"Reporte exportado correctamente en: {ruta_archivo}"
    except OSError as e:
        return False, f"Error al exportar el reporte: {e}"
