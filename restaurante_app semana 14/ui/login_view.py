import tkinter as tk
from tkinter import ttk, messagebox
from modelos.usuario import Usuario  # <-- U mayúscula

class LoginView(ttk.Frame):
    def __init__(self, parent, servicio_restaurante, on_login_success=None):
        super().__init__(parent)
        self.servicio = servicio_restaurante
        self.on_login_success = on_login_success
        self.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # UI del Formulario de Login
        frame = ttk.LabelFrame(self, text="Inicio de Sesión", padding=20)
        frame.pack(expand=True)

        ttk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.txt_user = ttk.Entry(frame)
        self.txt_user.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.txt_pass = ttk.Entry(frame, show="*")
        self.txt_pass.grid(row=1, column=1, pady=5)

        btn_login = ttk.Button(frame, text="Ingresar", command=self._login)
        btn_login.grid(row=2, column=0, columnspan=2, pady=10)

    def _login(self):
        user_name = self.txt_user.get().strip()
        pwd = self.txt_pass.get().strip()
        
        if user_name and pwd:
            # Pasa la instancia de Usuario requerida por MainView
            usuario_obj = Usuario(id=1, nombre=user_name, rol="Administrador")
            if self.on_login_success:
                self.on_login_success(usuario_obj)
            else:
                messagebox.showinfo("Éxito", f"Bienvenido {user_name}")
        else:
            messagebox.showwarning("Error", "Ingrese usuario y contraseña")