# Asignatura: Programación Orientada a Objetos
# Tarea Semana 2 - Creación de Clases y Objetos

# 1. Definición de la clase relacionada con un objeto del mundo real
class Automovil:
    
    # 2. Constructor para inicializar los atributos (se solicitan al menos 3)
    def __init__(self, marca, modelo, color, encendido=False):
        self.marca = marca          # Atributo 1
        self.modelo = modelo        # Atributo 2
        self.color = color          # Atributo 3
        self.encendido = encendido  # Atributo extra para control del estado
        
    # 3. Definición de métodos (se solicitan al menos 2)
    
    # Método 1: Mostrar la información detallada del vehículo
    def mostrar_informacion(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"--- Información del Vehículo ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Estado actual: {estado}\n")
        
    # Método 2: Simular la acción de encender el vehículo
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"¡El {self.marca} {self.modelo} ha sido encendido con éxito! 🚗💨")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba encendido.")


# =====================================================================
# 4. Creación de objetos diferentes a partir de la clase (al menos 2)
# =====================================================================

# Creación del primer objeto (Instancia 1)
vehiculo_1 = Automovil("Toyota", "Hilux", "Blanco")

# Creación del segundo objeto (Instancia 2)
vehiculo_2 = Automovil("Chevrolet", "Sail", "Rojo")

# 5. Ejecución y verificación del correcto funcionamiento
print("=== EJECUTANDO PRUEBAS DE OBJETOS ===\n")

# Probando los métodos con el primer objeto
vehiculo_1.mostrar_informacion()
vehiculo_1.encender()
vehiculo_1.mostrar_informacion()

# Probando los métodos con el segundo objeto
vehiculo_2.mostrar_informacion()
vehiculo_2.encender()