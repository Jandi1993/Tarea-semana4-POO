import tkinter as tk
from tkinter import ttk, messagebox

class MainView(ttk.Frame):
    def __init__(self, parent, servicio_restaurante, usuario_actual, on_logout=None):
        super().__init__(parent)
        self.servicio = servicio_restaurante
        self.usuario_actual = usuario_actual
        self.on_logout = on_logout
        self.pack(fill=tk.BOTH, expand=True)

        # 1. Cabecera superior
        frame_top = ttk.Frame(self, padding=10)
        frame_top.pack(fill=tk.X)

        lbl_info = ttk.Label(
            frame_top, 
            text=f"Usuario: {usuario_actual.nombre} | Rol: {usuario_actual.rol}", 
            font=("Arial", 10, "bold")
        )
        lbl_info.pack(side=tk.LEFT)

        btn_logout = ttk.Button(frame_top, text="Cerrar Sesión", command=self.on_logout)
        btn_logout.pack(side=tk.RIGHT)

        # 2. Contenedor de Pestañas (Notebook)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Pestaña 1: Gestión de Productos
        self.tab_productos = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_productos, text="Gestión de Productos")
        self._crear_seccion_productos()

        # Pestaña 2: Registro de Ventas (Semana 15)
        self.tab_ventas = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_ventas, text="Registro de Ventas")
        self._crear_seccion_ventas()

    def _crear_seccion_productos(self):
        lbl = ttk.Label(self.tab_productos, text="Módulo de Gestión de Productos", font=("Arial", 11))
        lbl.pack(padx=20, pady=20)

    def _crear_seccion_ventas(self):
        # Panel Izquierdo: Formulario
        frame_form = ttk.LabelFrame(self.tab_ventas, text="Nueva Venta", padding=10)
        frame_form.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        ttk.Label(frame_form, text="Usuario:").pack(anchor=tk.W, pady=2)
        self.cb_usuarios = ttk.Combobox(frame_form, state="readonly")
        self.cb_usuarios.pack(fill=tk.X, pady=5)

        ttk.Label(frame_form, text="Producto:").pack(anchor=tk.W, pady=2)
        self.cb_productos = ttk.Combobox(frame_form, state="readonly")
        self.cb_productos.pack(fill=tk.X, pady=5)

        ttk.Label(frame_form, text="Cantidad:").pack(anchor=tk.W, pady=2)
        self.txt_cantidad = ttk.Entry(frame_form)
        self.txt_cantidad.insert(0, "1")
        self.txt_cantidad.pack(fill=tk.X, pady=5)

        # Evento command= para el botón
        btn_registrar = ttk.Button(
            frame_form, 
            text="Registrar Venta", 
            command=self._on_registrar_venta_click
        )
        btn_registrar.pack(pady=15, fill=tk.X)

        # Panel Derecho: Tabla de Ventas (Treeview)
        frame_tabla = ttk.LabelFrame(self.tab_ventas, text="Historial de Ventas", padding=10)
        frame_tabla.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        columnas = ("id", "usuario", "producto", "cantidad", "total", "fecha")
        self.tree_ventas = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        
        self.tree_ventas.heading("id", text="ID")
        self.tree_ventas.heading("usuario", text="Usuario")
        self.tree_ventas.heading("producto", text="Producto")
        self.tree_ventas.heading("cantidad", text="Cant.")
        self.tree_ventas.heading("total", text="Total ($)")
        self.tree_ventas.heading("fecha", text="Fecha")

        self.tree_ventas.column("id", width=40)
        self.tree_ventas.column("cantidad", width=50)
        self.tree_ventas.column("total", width=70)

        self.tree_ventas.pack(fill=tk.BOTH, expand=True)

        self._cargar_datos_ventas()

    def _cargar_datos_ventas(self):
        # Cargar lista de usuarios en Combobox
        usuarios = self.servicio.obtener_usuarios()
        self.cb_usuarios['values'] = [u['nombre'] for u in usuarios]
        if self.cb_usuarios['values']:
            self.cb_usuarios.current(0)

        # Cargar lista de productos en Combobox
        self.lista_productos_cache = self.servicio.obtener_productos()
        self.cb_productos['values'] = [p['nombre'] for p in self.lista_productos_cache]
        if self.cb_productos['values']:
            self.cb_productos.current(0)

        # Limpiar y recargar datos en la tabla Treeview
        for row in self.tree_ventas.get_children():
            self.tree_ventas.delete(row)

        ventas = self.servicio.obtener_ventas()
        for v in ventas:
            self.tree_ventas.insert("", tk.END, values=(
                v['id_venta'], v['usuario'], v['producto'], 
                v['cantidad'], f"${v['total']:.2f}", v['fecha']
            ))

    def _on_registrar_venta_click(self):
        usuario_sel = self.cb_usuarios.get()
        prod_nom = self.cb_productos.get()
        cant_str = self.txt_cantidad.get()

        prod_obj = next((p for p in self.lista_productos_cache if p['nombre'] == prod_nom), None)
        precio = prod_obj['precio'] if prod_obj else 0.0

        try:
            self.servicio.registrar_venta(usuario_sel, prod_nom, cant_str, precio)
            messagebox.showinfo("Éxito", "¡Venta registrada con éxito!")
            self._cargar_datos_ventas()
        except Exception as e:
            messagebox.showerror("Error", str(e))