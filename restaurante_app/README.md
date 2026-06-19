# Sistema de Gestión de Restaurante (POO en Python)

### Información del Estudiante
* *Nombre Completo:* Esthela Celinda Cacoango Llangari
* *Institución:* Universidad Estatal Amazónica
* *Asignatura:* Programación Orientada a Objetos
* *Semana:* Tarea Semana 4

---

## Descripción del Sistema
Este proyecto consiste en un sistema didáctico enfocado en la gestión operativa de un restaurante, diseñado bajo el paradigma de la *Programación Orientada a Objetos (POO)* en Python. Permite modelar entidades independientes mediante clases:
* *Producto:* Representa alimentos o bebidas con categoría y precio.
* *Cliente:* Administra los datos básicos de identificación de los comensales.
* *Restaurante:* Actúa como el núcleo del negocio gestionando el menú y totalizando el consumo final de cada cuenta.

---

## Estructura del Proyecto
El software implementa un diseño modular estricto dividido por áreas de responsabilidad:
* *modelos/*: Almacena las clases de datos estructurales (Producto y Cliente).
* *servicios/*: Contiene la lógica y control operacional del negocio mediante la clase Restaurante.
* *main.py*: Funciona como el punto de arranque central que realiza las importaciones y ejecuta la demostración en consola.

---

## Reflexión sobre la Modularización y la Separación de Responsabilidades

La modularización es una práctica de ingeniería de software fundamental por varias razones estratégicas:

1. *Mantenibilidad Aislada:* Al dividir el código según sus responsabilidades, cualquier cambio estructural en una entidad (como añadir un correo al cliente) se realiza directamente dentro de su módulo correspondiente (cliente.py), evitando colisiones o fallos inesperados en la lógica de cobro o en los productos.
2. *Legibilidad Eficiente:* Se erradica la existencia de archivos extensos y monolíticos difíciles de auditar. Cada segmento de código tiene una única razón de ser y de cambiar.
3. *Escalabilidad del Negocio:* Permite que el sistema crezca de forma limpia. Si el día de mañana se necesita añadir un sistema de facturación electrónica o control de inventarios, basta con acoplar un nuevo paquete en la raíz sin tener que reescribir la base del restaurante ya construida.