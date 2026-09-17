class Usuario:
    def __init__(self, id, nombre, rol="Administrador"):
        self.id = id
        self.nombre = nombre
        self.rol = rol

    def a_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "rol": self.rol
        }