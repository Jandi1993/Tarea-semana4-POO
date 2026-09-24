from datetime import datetime

class Venta:
    def __init__(self, id_venta, usuario, producto, cantidad=1, fecha=None, total=None):
        self.id_venta = id_venta
        self.usuario = usuario          # Nombre del usuario o id
        self.producto = producto        # Nombre del producto o id
        self.cantidad = cantidad
        self.fecha = fecha if fecha else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.total = total

    def a_dict(self):
        return {
            "id_venta": self.id_venta,
            "usuario": self.usuario,
            "producto": self.producto,
            "cantidad": self.cantidad,
            "fecha": self.fecha,
            "total": self.total
        }