from modelos.producto import Producto

class RestauranteServicio:
    def __init__(self, archivo_servicio):
        self.archivo_servicio = archivo_servicio
        self.ruta_productos = "datos/productos.json"

    def obtener_productos(self):
        datos = self.archivo_servicio.cargar_json(self.ruta_productos)
        return [Producto(**p) for p in datos]

    def guardar_o_actualizar_producto(self, p_id, nombre, precio, categoria):
        productos = self.obtener_productos()
        existe = False
        
        for p in productos:
            if str(p.id) == str(p_id):
                p.nombre = nombre
                p.precio = precio
                p.categoria = categoria
                existe = True
                break

        if not existe:
            productos.append(Producto(id=p_id, nombre=nombre, precio=precio, categoria=categoria))

        datos_dict = [p.__dict__ for p in productos]
        if self.archivo_servicio.guardar_json(self.ruta_productos, datos_dict):
            msj = "Producto actualizado correctamente." if existe else "Producto registrado con éxito."
            return True, msj
        return False, "Error al guardar en el archivo JSON."

    def eliminar_producto(self, p_id):
        productos = self.obtener_productos()
        productos_filtrados = [p for p in productos if str(p.id) != str(p_id)]

        if len(productos) == len(productos_filtrados):
            return False, "El producto no existe."

        datos_dict = [p.__dict__ for p in productos_filtrados]
        if self.archivo_servicio.guardar_json(self.ruta_productos, datos_dict):
            return True, "Producto eliminado correctamente."
        return False, "Error al actualizar el archivo JSON."