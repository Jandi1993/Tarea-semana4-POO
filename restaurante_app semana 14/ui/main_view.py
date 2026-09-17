import tkinter as tk
from tkinter import ttk, messagebox

class MainView(ttk.Frame):
    def __init__(self, parent, servicio_restaurante, usuario_actual, on_logout):
        super().__init__(parent)
        self.servicio = servicio_restaurante
        self.usuario_actual = usuario_actual
        self.on_logout = on_logout
        
        self.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self._crear_encabezado()
        self._crear_contenedor_principal()
        self.cargar_productos()

    def _crear_encabezado(self):
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        info_user = f"Usuario: {self.usuario_actual.nombre} | Rol: {self.usuario_actual.rol}"
        ttk.Label(header_frame, text=info_user, font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        ttk.Button(header_frame, text="Cerrar Sesión", command=self.on_logout).pack(side=tk.RIGHT)

    def _crear_contenedor_principal(self):
        # Contenedor para el Formulario (Izquierda)
        form_frame = ttk.LabelFrame(self, text="Gestión de Producto", padding=10)
        form_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        ttk.Label(form_frame, text="ID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.txt_id = ttk.Entry(form_frame)
        self.txt_id.grid(row=0, column=1, pady=5)

        ttk.Label(form_frame, text="Nombre:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.txt_nombre = ttk.Entry(form_frame)
        self.txt_nombre.grid(row=1, column=1, pady=5)

        ttk.Label(form_frame, text="Precio:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.txt_precio = ttk.Entry(form_frame)
        self.txt_precio.grid(row=2, column=1, pady=5)

        ttk.Label(form_frame, text="Categoría:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.txt_categoria = ttk.Entry(form_frame)
        self.txt_categoria.grid(row=3, column=1, pady=5)

        # Botones de Acción
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=15)

        ttk.Button(btn_frame, text="Guardar", command=self._accion_guardar).pack(fill=tk.X, pady=2)
        ttk.Button(btn_frame, text="Eliminar", command=self._accion_eliminar).pack(fill=tk.X, pady=2)
        ttk.Button(btn_frame, text="Limpiar", command=self._limpiar_formulario).pack(fill=tk.X, pady=2)

        # Contenedor para la Tabla (Derecha)
        table_frame = ttk.LabelFrame(self, text="Catálogo de Productos", padding=10)
        table_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        columnas = ("id", "nombre", "precio", "categoria")
        self.tabla = ttk.Treeview(table_frame, columns=columnas, show="headings", selectmode="browse")
        
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("precio", text="Precio")
        self.tabla.heading("categoria", text="Categoría")
        
        self.tabla.column("id", width=50)
        self.tabla.column("nombre", width=150)
        self.tabla.column("precio", width=80)
        self.tabla.column("categoria", width=120)

        self.tabla.pack(fill=tk.BOTH, expand=True)
        self.tabla.bind("<<TreeviewSelect>>", self._on_producto_seleccionado)

    def cargar_productos(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        productos = self.servicio.obtener_productos()
        for p in productos:
            self.tabla.insert("", tk.END, values=(p.id, p.nombre, f"${p.precio:.2f}", p.categoria))

    def _on_producto_seleccionado(self, event):
        item_sel = self.tabla.selection()
        if not item_sel:
            return
        valores = self.tabla.item(item_sel[0], "values")
        self._limpiar_formulario()
        self.txt_id.insert(0, valores[0])
        self.txt_id.config(state="disabled")  # Bloquear ID en edición
        self.txt_nombre.insert(0, valores[1])
        self.txt_precio.insert(0, valores[2].replace("$", ""))
        self.txt_categoria.insert(0, valores[3])

    def _accion_guardar(self):
        p_id = self.txt_id.get().strip()
        nombre = self.txt_nombre.get().strip()
        precio_str = self.txt_precio.get().strip()
        categoria = self.txt_categoria.get().strip()

        if not p_id or not nombre or not precio_str:
            messagebox.showwarning("Advertencia", "Por favor llene los campos obligatorios.")
            return

        try:
            precio = float(precio_str)
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un número válido.")
            return

        # Delegar la operación al servicio
        exito, msj = self.servicio.guardar_o_actualizar_producto(p_id, nombre, precio, categoria)
        if exito:
            messagebox.showinfo("Éxito", msj)
            self.cargar_productos()
            self._limpiar_formulario()
        else:
            messagebox.showerror("Error", msj)

    def _accion_eliminar(self):
        p_id = self.txt_id.get().strip()
        if not p_id:
            messagebox.showwarning("Advertencia", "Seleccione un producto para eliminar.")
            return

        if messagebox.askyesno("Confirmar", f"¿Desea eliminar el producto {p_id}?"):
            exito, msj = self.servicio.eliminar_producto(p_id)
            if exito:
                messagebox.showinfo("Éxito", msj)
                self.cargar_productos()
                self._limpiar_formulario()
            else:
                messagebox.showerror("Error", msj)

    def _limpiar_formulario(self):
        self.txt_id.config(state="normal")
        self.txt_id.delete(0, tk.END)
        self.txt_nombre.delete(0, tk.END)
        self.txt_precio.delete(0, tk.END)
        self.txt_categoria.delete(0, tk.END)