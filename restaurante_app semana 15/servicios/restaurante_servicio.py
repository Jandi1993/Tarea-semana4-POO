import os
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio

class RestauranteServicio:
    def __init__(self):
        self.archivo_servicio = ArchivoServicio()
        self.ruta_ventas = os.path.join("datos", "ventas.json")
        self.ruta_productos = os.path.join("datos", "productos.json")
        self.ruta_usuarios = os.path.join("datos", "usuarios.json")

    def obtener_productos(self):
        return self.archivo_servicio.cargar_json(self.ruta_productos)

    def obtener_usuarios(self):
        return self.archivo_servicio.cargar_json(self.ruta_usuarios)

    def obtener_ventas(self):
        return self.archivo_servicio.cargar_json(self.ruta_ventas)

    def registrar_venta(self, usuario, producto, cantidad, precio_unitario):
        # Validaciones del servicio
        if not usuario or not producto:
            raise ValueError("Debe seleccionar un usuario y un producto.")
        
        try:
            cant = int(cantidad)
            if cant <= 0:
                raise ValueError("La cantidad debe ser mayor a 0.")
        except ValueError:
            raise ValueError("La cantidad debe ser un número entero válido.")

        ventas = self.obtener_ventas()
        nuevo_id = len(ventas) + 1
        total = round(cant * float(precio_unitario), 2)

        nueva_venta = Venta(nuevo_id, usuario, producto, cant, total=total)
        ventas.append(nueva_venta.a_dict())

        self.archivo_servicio.guardar_json(self.ruta_ventas, ventas)
        return nueva_venta