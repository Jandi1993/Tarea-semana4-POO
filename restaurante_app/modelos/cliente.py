# modelos/cliente.py

class Cliente:
    def __init__(self, nombre, cedula):
        """
        Constructor de la clase Cliente.
        :param nombre: str - Nombre completo del cliente.
        :param cedula: str - Identificación única (C.I.).
        """
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        # Representación en formato de texto del cliente
        return f"Cliente: {self.nombre} | C.I.: {self.cedula}"