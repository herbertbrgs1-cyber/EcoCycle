import customtkinter as ctk
from PIL import Image

class TelaLogin:
    def __init__(self, interface):

        self.interface = interface
        image = Image.open('img/logo.png')

        self.frame_login = ctk.CTkFrame(self.interface)

        self.label_titulo = ctk.CTkLabel(self.frame_login, image=ctk.CTkImage(light_image=image, dark_image=image, size=(256, 256)), text='')
        self.label_titulo.pack(pady=10)

        self.label_nome = ctk.CTkLabel(self.frame_login, text='LOGIN:', font=('Helvetica', 18), text_color='#2F5F3E')
        self.label_nome.pack(pady=10)

        self.entry_nome = ctk.CTkEntry(self.frame_login)
        self.entry_nome.pack()
        
        self.label_senha = ctk.CTkLabel(self.frame_login, text='SENHA:', font=('Helvetica', 18), text_color='#2F5F3E')
        self.label_senha.pack(pady=10)

        self.entry_senha = ctk.CTkEntry(self.frame_login, show='*')
        self.entry_senha.pack()

        self.frame_botoes = ctk.CTkFrame(self.frame_login)
        self.frame_botoes.pack(pady=30)

        self.botao_login = ctk.CTkButton(self.frame_botoes, 
                                         text='LOGIN', 
                                         font=('Arial', 15), 
                                         command=self.interface.mostrar_tela_principal,
                                         fg_color='#2F5F3E'
                                         )
        self.botao_login.pack(side=ctk.LEFT, padx=10)

        self.botao_registrar = ctk.CTkButton(self.frame_botoes, 
                                             text='REGISTRAR', 
                                             font=('Arial', 15), 
                                             command=self.interface.mostrar_registro,
                                             fg_color='#2F5F3E'
                                             )
                                             
        self.botao_registrar.pack(side=ctk.LEFT)