import customtkinter as ctk

class TabRegistroColeta:
    def __init__(self, interface):
        self.interface = interface

        self.interface.tabview.add('Registro De Coleta')
        tab_registro_coleta = self.interface.tabview.tab('Registro De Coleta')

        self.frame_registro_coleta = ctk.CTkFrame(tab_registro_coleta)
        self.frame_registro_coleta.pack(expand=True, fill='both')

        self.textbox = ctk.CTkTextbox(self.frame_registro_coleta)
        self.textbox.pack(expand=True, fill='both')
        self.textbox.configure(state='disabled')

        self.botao_gerar_registro = ctk.CTkButton(self.frame_registro_coleta, text='GERAR REGISTRO', font=('Arial', 16))
        self.botao_gerar_registro.pack(pady=10)
