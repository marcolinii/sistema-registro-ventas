import unittest
from inventario import agregar_producto, reabastecer_producto
from reportes import generar_reporte, resumen_por_producto
from ventas import anular_venta, procesar_venta


class TestSistemaVentas(unittest.TestCase):
    def setUp(self):
        self.inventario = {
            "Arroz": {"precio": 4.50, "stock": 10},
            "Aceite": {"precio": 9.20, "stock": 5},
        }
        self.ventas = []

    def test_venta_y_descuento(self):
        ok, _ = procesar_venta(self.ventas, self.inventario, "arroz", 2, 10)
        self.assertTrue(ok)
        self.assertEqual(self.inventario["Arroz"]["stock"], 8)
        self.assertEqual(self.ventas[0]["total"], 8.10)

    def test_stock_insuficiente(self):
        ok, _ = procesar_venta(self.ventas, self.inventario, "Aceite", 99, 0)
        self.assertFalse(ok)
        self.assertEqual(self.inventario["Aceite"]["stock"], 5)
        self.assertEqual(len(self.ventas), 0)

    def test_anular_venta_restaura_stock(self):
        procesar_venta(self.ventas, self.inventario, "Arroz", 3, 0)
        ok, _ = anular_venta(self.ventas, self.inventario, 0)
        self.assertTrue(ok)
        self.assertEqual(self.inventario["Arroz"]["stock"], 10)
        self.assertTrue(self.ventas[0]["anulada"])

    def test_agregar_y_reabastecer(self):
        ok_add, _ = agregar_producto(self.inventario, "Leche", 3.50, 4)
        ok_reb, _ = reabastecer_producto(self.inventario, "leche", 6)
        self.assertTrue(ok_add)
        self.assertTrue(ok_reb)
        self.assertEqual(self.inventario["Leche"]["stock"], 10)

    def test_reportes(self):
        procesar_venta(self.ventas, self.inventario, "Arroz", 2, 0)
        rep = generar_reporte(self.ventas)
        res = resumen_por_producto(self.ventas)
        self.assertIn("Ingreso total neto (sin anuladas): $9.00", rep)
        self.assertIn(
            "Producto: Arroz | Unidades vendidas: 2 | Ingresos: $9.00", res)


if __name__ == "__main__":
    unittest.main()
