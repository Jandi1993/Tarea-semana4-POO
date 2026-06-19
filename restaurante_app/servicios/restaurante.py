# servicios/restaurante.py
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre):
        """
        Constructor de la clase Restaurante.
        :param nombre: str - Nombre comercial del establecimiento.
        """
        self.nombre = nombre
        self.menu = []          # Lista para almacenar objetos de tipo Producto
        self.pedidos = {}       # Diccionario para asociar clientes con sus listas de consumo

    def agregar_al_menu(self, producto: Producto):
        """Agrega un objeto Producto a la lista del menú."""
        self.menu.append(producto)
        print(f"✔️ Producto añadido al menú: {producto.nombre}")

    def registrar_pedido(self, cliente: Cliente, lista_productos: list):
        """Asocia un cliente con una lista de productos consumidos."""
        self.pedidos[cliente] = lista_productos
        print(f"🛒 Pedido registrado con éxito para {cliente.nombre}.")

    def mostrar_menu(self):
        """Recorre y muestra en consola todos los productos del menú."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.menu:
            print("El menú está vacío.")
        for prod in self.menu:
            print(f"  • {prod}")

    def mostrar_resumen_ventas(self):
        """Calcula los totales y muestra un informe detallado por cliente."""
        print(f"\n--- RESUMEN DE CONSUMO - {self.nombre.upper()} ---")
        if not self.pedidos:
            print("No se han registrado pedidos hoy.")
            return

        for cliente, productos in self.pedidos.items():
            print(f"\n{cliente}")
            print("Detalle del consumo:")
            total_cuenta = 0
            for prod in productos:
                print(f"  - {prod.nombre}: ${prod.precio:.2f}")
                total_cuenta += prod.precio
            print(f"  TOTAL A PAGAR: ${total_cuenta:.2f}")
            print("-" * 35)