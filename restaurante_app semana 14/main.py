import tkinter as tk
from ui.login_view import LoginView
from ui.main_view import MainView
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante_servicio import RestauranteServicio

def main():
    root = tk.Tk()
    root.title("Sistema de Gestión de Restaurante")
    root.geometry("850x550")

    servicio_archivos = ArchivoServicio()
    restaurante_servicio = RestauranteServicio(servicio_archivos)

    # Callback para cambiar de pantalla tras iniciar sesión
    def abrir_panel_principal(usuario):
        vista_login.destroy()
        MainView(root, restaurante_servicio, usuario, regresar_a_login)

    def regresar_a_login():
        for widget in root.winfo_children():
            widget.destroy()
        iniciar_app()

    def iniciar_app():
        nonlocal vista_login
        vista_login = LoginView(root, restaurante_servicio, on_login_success=abrir_panel_principal)

    vista_login = None
    iniciar_app()

    root.mainloop()

if __name__ == "__main__":
    main()