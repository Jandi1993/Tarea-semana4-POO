# Aplicación Restaurante - Semana 14

## Propósito del Proyecto
Evolución de la interfaz gráfica de restaurante_app mediante componentes y contenedores avanzadas de Tkinter (ttk), manteniendo la arquitectura modular por capas (UI, Servicios, Modelos, Datos) y la persistencia en archivos JSON.

## Estructura del Proyecto
- *datos/*: Almacenamiento persistente (productos.json, usuarios.json).
- *modelos/*: Clases de dominio (Producto, Usuario).
- *servicios/*: Lógica de negocio y persistencia (restaurante_servicio.py, archivo_servicio.py).
- *ui/*: Componentes de la interfaz visual (login_view.py, main_view.py).
- *main.py*: Punto de entrada de la aplicación.

## Componentes y Contenedores Utilizados
- *Contenedores*: ttk.Frame y ttk.LabelFrame para estructurar el formulario de entrada y la tabla de datos.
- *Componentes*: ttk.Entry para captura de texto, ttk.Button vinculados con command=, y ttk.Treeview para despliegue tabular interactivo.

## Pasos para Ejecutar
1. Clonar el repositorio.
2. Asegurar ejecución desde la raíz del proyecto.
3. Ejecutar el comando:
   ```bash
   python main.py