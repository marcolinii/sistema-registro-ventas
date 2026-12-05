# Sistema de Registro de Ventas e Inventario

Aplicación de consola modular desarrollada en **Python** para gestionar ventas, controlar el stock de productos y generar reportes detallados con persistencia automática en archivos **JSON**.

---

## Características Principales

* **Registro de ventas:** Validación de existencia de producto, disponibilidad de stock, cálculo automático de subtotales, aplicación opcional de descuentos porcentuales y registro de fecha/hora.
* **Anulación de ventas:** Reversión de ventas registradas con restauración automática del stock y trazabilidad en el historial (`[ANULADA]`).
* **Gestión de inventario:**
  * Búsqueda de productos insensible a mayúsculas y minúsculas.
  * Alta de nuevos productos con validación de precio y stock inicial.
  * Reabastecimiento de stock y actualización de precios unitarios.
  * Alertas de stock bajo configurables por umbral.
* **Reportes y exportación:**
  * Reporte general de ventas con cálculo de ingresos netos.
  * Resumen agrupado por producto (unidades vendidas e ingresos generados).
  * Exportación de reportes a archivo de texto plano (`reporte_ventas.txt`).
* **Persistencia resiliente:** Almacenamiento automático en `inventario.json` y `ventas.json` junto al directorio del proyecto, con respaldo automático (`.bak`) en caso de archivos vacíos o corruptos.

---

## Estructura del Proyecto

```text
REGISTRO_VENTAS/
├── main.py             # Punto de entrada y menú interactivo por consola
├── almacenamiento.py   # Carga, guardado y respaldo seguro de datos en JSON
├── inventario.py       # Operaciones CRUD, búsqueda, stock y alertas
├── ventas.py           # Procesamiento de ventas, descuentos y anulaciones
├── reportes.py         # Generación de reportes, resúmenes y exportación a TXT
├── test_sistema.py     # Pruebas unitarias (opcional)
└── README.md           # Documentación del proyecto
```

---

## Requisitos

* **Python 3.8** o superior.
* No requiere instalación de dependencias externas (usa únicamente la biblioteca estándar de Python: `json`, `os`, `datetime`, `unittest`).

---

## Instalación y Ejecución

1. Clona o descarga la carpeta `REGISTRO_VENTAS` en tu equipo.
2. Abre una terminal y ubícate dentro del directorio del proyecto:
   ```bash
   cd REGISTRO_VENTAS
   ```
3. Ejecuta la aplicación:
   ```bash
   python main.py
   ```

> **Nota:** Si no existen los archivos `inventario.json` y `ventas.json`, el sistema creará un inventario inicial predeterminado (`Arroz`, `Azúcar`, `Aceite`) y los guardará automáticamente al registrar movimientos o salir.

---

## Opciones del Menú

| Opción | Descripción |
| :--- | :--- |
| **1. Registrar venta** | Solicita producto, cantidad y descuento opcional; actualiza stock y guarda. |
| **2. Ver reporte de ventas** | Muestra el historial cronológico de ventas y el ingreso total neto. |
| **3. Ver resumen por producto** | Muestra unidades vendidas e ingresos acumulados por cada producto activo. |
| **4. Anular venta** | Permite seleccionar una venta por su número (`#`) para anularla y devolver el stock. |
| **5. Ver inventario** | Lista todos los productos disponibles con su precio unitario y stock actual. |
| **6. Agregar producto** | Registra un nuevo producto en el inventario validando precio y cantidad. |
| **7. Reabastecer producto** | Incrementa el stock disponible de un producto existente. |
| **8. Actualizar precio** | Modifica el precio unitario de un producto sin alterar ventas previas. |
| **9. Alertas de stock bajo** | Lista los productos cuyo stock es menor o igual al umbral indicado. |
| **10. Exportar reporte a TXT** | Guarda el reporte completo y el resumen por producto en `reporte_ventas.txt`. |
| **11. Salir** | Guarda los datos actuales y finaliza el programa. |

---

## Ejecución de Pruebas

Si cuentas con el archivo `test_sistema.py` en la carpeta del proyecto, puedes ejecutar las pruebas automatizadas con:

```bash
python -m unittest test_sistema.py -v
```