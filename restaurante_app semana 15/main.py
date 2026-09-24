import tkinter as tk
from servicios.restaurante_servicio import RestauranteServicio
from ui.login_view import LoginView
from ui.main_view import MainView

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión de Restaurante")
        self.geometry("800x500")

        # Inicialización del servicio
        self.servicio = RestauranteServicio()

        # Iniciar mostrando el Login
        self.mostrar_login()

    def mostrar_login(self):
        # Limpiar Frames anteriores
        for widget in self.winfo_children():
            widget.destroy()

        self.login_view = LoginView(self, self.servicio, on_login_success=self.mostrar_main)

    def mostrar_main(self, usuario):
        # Limpiar Frames anteriores
        for widget in self.winfo_children():
            widget.destroy()

        self.main_view = MainView(self, self.servicio, usuario, on_logout=self.mostrar_login)

if __name__ == "__main__":
    app = App()
    app.mainloop()  # <-- ESTA LÍNEA ES IMPRESCINDIBLE PARA QUE LA VENTANA SE QUEDE ABIERTA