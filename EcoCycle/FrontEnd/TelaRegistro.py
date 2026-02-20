import customtkinter as ctk
from PIL import Image

class TelaRegistro:
    def __init__(self, interface):
        self.interface = interface
        image = Image.open('img/logo.png')

        self.frame_registro = ctk.CTkFrame(self.interface)

        self.label_titulo_reg = ctk.CTkLabel(self.frame_registro,image=ctk.CTkImage(light_image=image, dark_image=image, size=(256,256)), text='')
        self.label_titulo_reg.pack()

        self.label_nome_reg = ctk.CTkLabel(self.frame_registro, text='LOGIN:', font=('Helvetica', 18), text_color='#2F5F3E')
        self.label_nome_reg.pack(pady=10)

        self.entry_nome_reg = ctk.CTkEntry(self.frame_registro)
        self.entry_nome_reg.pack()
        
        self.label_senha_reg = ctk.CTkLabel(self.frame_registro, text='SENHA:', font=('Helvetica', 18), text_color='#2F5F3E')
        self.label_senha_reg.pack(pady=10)

        self.entry_senha_reg = ctk.CTkEntry(self.frame_registro, show='*')
        self.entry_senha_reg.pack()
        
        self.label_repitir_senha = ctk.CTkLabel(self.frame_registro, text='REPITA A SENHA:', font=('Helvetica', 18), text_color='#2F5F3E')
        self.label_repitir_senha.pack(pady=10)

        self.entry_repitir_senha = ctk.CTkEntry(self.frame_registro, show='*')
        self.entry_repitir_senha.pack()

        self.frame_botoes_reg = ctk.CTkFrame(self.frame_registro)
        self.frame_botoes_reg.pack(pady=30)

        self.botao_registrar_reg = ctk.CTkButton(self.frame_botoes_reg, 
                                                 text='REGISTRAR', 
                                                 font=('Arial', 15),
                                                 fg_color='#2F5F3E'
                                                 )
        self.botao_registrar_reg.pack(side=ctk.LEFT, padx=10)

        self.botao_voltar_reg = ctk.CTkButton(self.frame_botoes_reg, 
                                              text='VOLTAR', 
                                              font=('Arial', 15), 
                                              command=self.interface.mostrar_login,
                                              fg_color='#2F5F3E'
                                              )
        self.botao_voltar_reg.pack(side=ctk.LEFT)
