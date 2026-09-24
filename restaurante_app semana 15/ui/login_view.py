import os
import tkinter as tk
from tkinter import ttk, messagebox
from modelos.usuario import Usuario

class LoginView(ttk.Frame):
    def __init__(self, parent, servicio_restaurante, on_login_success=None):
        super().__init__(parent)
        self.servicio = servicio_restaurante
        self.on_login_success = on_login_success
        self.pack(fill=tk.BOTH, expand=True)

        # Contenedor central
        self.frame_center = ttk.Frame(self)
        self.frame_center.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Intentar cargar logo desde assets/
        ruta_logo = os.path.join("assets", "logo.png")
        if os.path.exists(ruta_logo):
            try:
                # Si tienes PIL/Pillow instalado puedes redimensionarla, sino Tkinter usa PNG directo
                self.img_logo = tk.PhotoImage(file=ruta_logo)
                lbl_logo = ttk.Label(self.frame_center, image=self.img_logo)
                lbl_logo.pack(pady=(0, 10))
            except Exception:
                pass

        # Marco con borde
        card = ttk.LabelFrame(self.frame_center, text=" Control de Acceso ", padding=20)
        card.pack()

        # Campo Usuario
        ttk.Label(card, text="Usuario:").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
        self.txt_user = ttk.Entry(card, width=25)
        self.txt_user.grid(row=0, column=1, pady=5, padx=5)
        self.txt_user.focus()

        # Campo Contraseña
        ttk.Label(card, text="Contraseña:").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
        self.txt_pass = ttk.Entry(card, show="*", width=25)
        self.txt_pass.grid(row=1, column=1, pady=5, padx=5)

        # Permite presionar 'Enter' para iniciar sesión
        self.txt_pass.bind("<Return>", lambda e: self._login())

        # Botón
        btn_login = ttk.Button(card, text="Ingresar", command=self._login)
        btn_login.grid(row=2, column=0, columnspan=2, pady=(15, 5), sticky=tk.EW)

    def _login(self):
        user_name = self.txt_user.get().strip()
        pwd = self.txt_pass.get().strip()

        if not user_name or not pwd:
            messagebox.showwarning("Atención", "Por favor ingrese usuario y contraseña.")
            return

        # Validación simple o consulta al servicio
        usuario_obj = Usuario(id=1, nombre=user_name, rol="Administrador")
        
        if self.on_login_success:
            self.on_login_success(usuario_obj)