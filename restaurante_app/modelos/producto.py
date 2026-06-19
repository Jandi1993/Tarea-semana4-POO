# modelos/producto.py

class Producto:
    def __init__(self, nombre, precio, categoria):
        """
        Constructor de la clase Producto.
        :param nombre: str - Nombre del producto (ej. Hamburguesa).
        :param precio: float - Costo del producto.
        :param categoria: str - Categoría (Plato fuerte, Bebida, Postre).
        """
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
        # Representación en formato de texto del producto
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"