# Sistema de Gestión de Restaurante - Semana 15

Este proyecto corresponde a la evolución de la aplicación gráfica restaurante_app orientada al manejo de eventos, navegación estructurada y desacoplamiento mediante patrones de diseño.

## Propósito de la Semana 15
Implementar el registro dinámico de *Ventas* mediante el uso de callbacks asociados a eventos de botones (command=), delegando toda la lógica de negocio y las validaciones a la capa de servicios (RestauranteServicio) y manteniendo la persistencia en archivos JSON.

## Evolución Realizada
- *Modelo Venta:* Creación de la entidad Venta en modelos/venta.py.
- *Registro de Ventas:* Incorporación de una nueva pestaña en ui/main_view.py con selectores (Combobox) de Usuarios y Productos.
- *Manejo de Eventos:* Asociación del evento clic en "Registrar Venta" con un callback que llama a servicio.registrar_venta().
- *Persistencia JSON:* Manejo desacoplado de lectura/escritura en datos/ventas.json.
- *Recursos Visuales:* Integración de componentes visuales e íconos desde la carpeta assets/.

## Estructura del Sistema
```text
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── archivo_servicio.py
│   └── restaurante_servicio.py
├── ui/
│   ├── login_view.py
│   └── main_view.py
├── assets/
│   └── logo.png
├── main.py
└── README.md