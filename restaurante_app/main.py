# main.py
# Importaciones necesarias desde los módulos creados
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    print("=== INICIALIZANDO SISTEMA DE GESTIÓN DE RESTAURANTE ===\n")

    # 1. Instanciar el servicio principal del restaurante
    mi_restaurante = Restaurante("La Sazón Amazónica")

    # 2. Crear instancias de productos y agregarlos al menú
    plato1 = Producto("Maito de Pescado", 8.50, "Plato Fuerte")
    plato2 = Producto("Chontacuros Asados", 5.00, "Entrada")
    bebida1 = Producto("Guayusa Helada", 1.50, "Bebida")
    
    mi_restaurante.agregar_al_menu(plato1)
    mi_restaurante.agregar_al_menu(plato2)
    mi_restaurante.agregar_al_menu(bebida1)

    # Mostrar el menú en consola
    mi_restaurante.mostrar_menu()

    # 3. Crear instancias de clientes que visitan el local
    cliente1 = Cliente("Esthela Cacoango", "1723456789")
    cliente2 = Cliente("Carlos Mendoza", "0601234567")

    # 4. Construir listas de consumo y registrar los pedidos
    pedido_esthela = [plato1, bebida1]          
    pedido_carlos = [plato2, plato1, bebida1]   
    
    print("\n--- PROCESANDO PEDIDOS EN SISTEMA ---")
    mi_restaurante.registrar_pedido(cliente1, pedido_esthela)
    mi_restaurante.registrar_pedido(cliente2, pedido_carlos)

    # 5. Generar informe final de ventas organizadas en pantalla
    mi_restaurante.mostrar_resumen_ventas()

if __name__ == "__main__":
    main()