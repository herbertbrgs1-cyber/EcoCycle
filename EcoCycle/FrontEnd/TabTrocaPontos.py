import customtkinter as ctk

class TabTrocaPontos:
    def __init__(self, interface):
        self.interface = interface

        self.interface.tabview.add('Troca De Pontos')
        tab_troca_pontos = self.interface.tabview.tab('Troca De Pontos')

        self.frame_troca_pontos = ctk.CTkFrame(tab_troca_pontos)
        self.frame_troca_pontos.pack(expand=True, fill='both')

        self.label_troca_pontos = ctk.CTkLabel(self.frame_troca_pontos, text='TROCA DE PONTOS', font=('Arial', 22))
        self.label_troca_pontos.pack()

        self.label_seus_pontos = ctk.CTkLabel(self.frame_troca_pontos, text='SEUS PONTOS: 0', font=('Arial', 18))
        self.label_seus_pontos.pack(side=ctk.TOP, anchor='ne', padx=20)

        self.frame_conjuto_frames = ctk.CTkFrame(self.frame_troca_pontos, fg_color='#dadada')
        self.frame_conjuto_frames.pack(pady=50)

        self.frame_botoes = ctk.CTkFrame(self.frame_conjuto_frames, fg_color='#dadada')
        self.frame_botoes.pack(pady=20)

        self.botao_troca_100 = ctk.CTkButton(self.frame_botoes, 
                                           text='TROCAR 50 PONTOS \nPOR R$ 100', 
                                           height=150,
                                           width=150,
                                           font=('Arial', 18),
                                           )
        self.botao_troca_100.pack(side=ctk.LEFT, padx=10)

        self.botao_troca_250 = ctk.CTkButton(self.frame_botoes, 
                                                text='TROCAR 100 PONTOS \nPOR R$ 250', 
                                                height=150,
                                                width=150,
                                                font=('Arial', 18),
                                                )
        self.botao_troca_250.pack(side=ctk.LEFT)

        self.botao_troca_500 = ctk.CTkButton(self.frame_botoes, 
                                                   text='TROCAR 200 PONTOS \nPOR R$ 500', 
                                                   height=150,
                                                   width=150,
                                                   font=('Arial', 18),
                                                   )
        self.botao_troca_500.pack(side=ctk.LEFT, padx=10)

        self.frame_botoes2 = ctk.CTkFrame(self.frame_conjuto_frames, fg_color='#dadada')
        self.frame_botoes2.pack()

        self.botao_troca_750 = ctk.CTkButton(self.frame_botoes2, 
                                             text='TROCAR 300 PONTOS \nPOR R$ 750', 
                                             height=150,
                                             width=150,
                                             font=('Arial', 18),
                                             )
        self.botao_troca_750.pack(side=ctk.LEFT,padx=10)

        self.botao_troca_1000 = ctk.CTkButton(self.frame_botoes2, 
                                                text='TROCAR 400 PONTOS \nPOR R$ 1000', 
                                                height=150,
                                                width=150,
                                                font=('Arial', 18),
                                                )
        self.botao_troca_1000.pack(side=ctk.LEFT)