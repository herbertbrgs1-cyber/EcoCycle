import customtkinter as ctk
from .TelaLogin import TelaLogin
from .TelaRegistro import TelaRegistro
from .TelaPrincipal import TelaPrincipal

class Interface(ctk.CTk):
    def __init__(self, title, geometry):
        super().__init__()
        self.title(title)
        self.geometry(geometry)
        self.resizable(False,False)

        self.tela_login = TelaLogin(self)
        self.tela_registro = TelaRegistro(self)

        self.mostrar_login()

    def mostrar_login(self):
        self.tela_registro.frame_registro.pack_forget()
        self.tela_login.frame_login.pack(expand=True, fill='both')

    def mostrar_registro(self):
        self.tela_login.frame_login.pack_forget()
        self.tela_registro.frame_registro.pack(expand=True, fill='both')

    def mostrar_tela_principal(self):
        self.withdraw()
        self.tela_principal = TelaPrincipal()


ctk.set_appearance_mode('light')
ctk.set_default_color_theme('green')