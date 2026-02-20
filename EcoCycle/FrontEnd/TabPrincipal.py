import customtkinter as ctk

class TabPrincipal:
    def __init__(self, interface):
        self.interface = interface

        self.interface.tabview.add('Pagina Principal')
        tab_principal = self.interface.tabview.tab('Pagina Principal')

        self.frame_principal = ctk.CTkFrame(tab_principal)
        self.frame_principal.pack(expand=True, fill='both')

        self.label_teste = ctk.CTkLabel(self.frame_principal, text='GESTÃO DE RESÍDUOS RECICLÁVEIS', font=('Arial', 22))
        self.label_teste.pack()

        self.frame_conjuto_frames = ctk.CTkFrame(self.frame_principal, fg_color='#dadada')
        self.frame_conjuto_frames.pack(pady=50)

        self.frame_botoes = ctk.CTkFrame(self.frame_conjuto_frames, fg_color='#dadada')
        self.frame_botoes.pack(pady=20)

        self.botao_estoque = ctk.CTkButton(self.frame_botoes, 
                                           text='ESTOQUE', 
                                           command=self.mudar_tab_estoque,
                                           height=150,
                                           width=150,
                                           font=('Arial', 18),
                                           )
        self.botao_estoque.pack(side=ctk.LEFT, padx=10)

        self.botao_ponto_coleta = ctk.CTkButton(self.frame_botoes, 
                                                text='PONTO DE COLETA', 
                                                command=self.mudar_tab_ponto_coleta,
                                                height=150,
                                                width=150,
                                                font=('Arial', 18),
                                                )
        self.botao_ponto_coleta.pack(side=ctk.LEFT)

        self.frame_botoes2 = ctk.CTkFrame(self.frame_conjuto_frames, fg_color='#dadada')
        self.frame_botoes2.pack()

        self.botao_relatorio = ctk.CTkButton(self.frame_botoes2, 
                                             text='RELATORIO', 
                                             command=self.mudar_tab_relatorio,
                                             height=150,
                                             width=150,
                                             font=('Arial', 18),
                                             )
        self.botao_relatorio.pack(side=ctk.LEFT,padx=10)

        self.botao_troca_pontos = ctk.CTkButton(self.frame_botoes2, 
                                                text='TROCA DE PONTOS', 
                                                command=self.mudar_tab_troca_pontos,
                                                height=150,
                                                width=150,
                                                font=('Arial', 18),
                                                )
        self.botao_troca_pontos.pack(side=ctk.LEFT)

    def mudar_tab_estoque(self):
        self.interface.tabview.set('Estoque')

    def mudar_tab_ponto_coleta(self):
        self.interface.tabview.set('Ponto De Coleta')

    def mudar_tab_registro_coleta(self):
        self.interface.tabview.set('Registro De Coleta')

    def mudar_tab_relatorio(self):
        self.interface.tabview.set('Relatorio')

    def mudar_tab_troca_pontos(self):
        self.interface.tabview.set('Troca De Pontos')