import customtkinter as ctk
from tkinter import messagebox
from BackEnd.PontoColeta import PontoColeta
from FrontEnd.TabEstoque import TabEstoque

class TabPontoColeta:
    def __init__(self, interface, tab_estoque):
        self.interface = interface
        self.ponto_coleta = PontoColeta()
        self.tab_estoque = tab_estoque
        self.estoque = self.tab_estoque.estoque

        self.interface.tabview.add('Ponto De Coleta')
        tab_ponto_coleta = self.interface.tabview.tab('Ponto De Coleta')

        self.frame_ponto_coleta = ctk.CTkFrame(tab_ponto_coleta)
        self.frame_ponto_coleta.pack(expand=True, fill='both')

        self.label_ponto_coleta = ctk.CTkLabel(self.frame_ponto_coleta, text='PONTO DE COLETA', font=('ARIAL', 22))
        self.label_ponto_coleta.pack()

        self.label_total_pontos = ctk.CTkLabel(self.frame_ponto_coleta, text='Total de Pontos: 0.0', font=('ARIAL', 16))
        self.label_total_pontos.pack(pady=5)

        self.textbox = ctk.CTkTextbox(self.frame_ponto_coleta)
        self.textbox.pack(pady=10, expand=True, fill='both')
        self.textbox.configure(state='disabled')

        self.form = ctk.CTkFrame(self.frame_ponto_coleta)
        self.form.pack(pady=10)

        self.pontos_fixos = ["Centro", "Zona Norte", "Zona Sul", "Zona Leste"]
        self.ponto_var = ctk.StringVar(value="Centro")

        self.ponto_combobox = ctk.CTkComboBox(self.form, values=self.pontos_fixos, variable=self.ponto_var, state='readonly')
        self.ponto_combobox.pack(side=ctk.LEFT)

        self.lixo_entry = ctk.CTkEntry(self.form, placeholder_text='Index Do Lixo')
        self.lixo_entry.pack(side=ctk.LEFT, padx=10)

        self.botao_verificar_compatibilidade = ctk.CTkButton(self.form, 
                                                             text="VERIFICAR COMPATIBILIDADE",
                                                             command=self.compatibilidade)
        self.botao_verificar_compatibilidade.pack(side=ctk.LEFT)

        self.botao_adicionar_registro = ctk.CTkButton(self.form, 
                                                      text="ADICIONAR AO REGISTRO DE COLETA",
                                                      command=self.adicionar_registro)
        self.botao_adicionar_registro.pack(side=ctk.LEFT, padx=10)

    def compatibilidade(self):
        try:
            zona = self.ponto_combobox.get()
            index_lixo = int(self.lixo_entry.get()) - 1

            lixo = self.estoque.estoque_lista[index_lixo]
            if self.ponto_coleta.verificar_compatibilidade(zona, lixo):
                messagebox.showinfo('AVISO', 'A ZONA SELECIONADA ACEITA O TIPO DO SEU LIXO')
            else:
                messagebox.showinfo('AVISO', 'A ZONA SELECIONADA NÃO ACEITA O TIPO DO SEU LIXO')
        except (ValueError, IndexError):
            messagebox.showerror("Erro", "Índice de lixo inválido.")

    def adicionar_registro(self):
        try:
            zona = self.ponto_combobox.get()
            index_lixo = int(self.lixo_entry.get()) - 1
            lixo = self.estoque.estoque_lista[index_lixo]

            if self.ponto_coleta.adicionar_registro(zona, lixo):
                self.textbox.configure(state='normal')
                self.textbox.delete('1.0', 'end')
                for i, dado in enumerate(self.ponto_coleta.dados_registro):
                    self.textbox.insert('end', f'{i+1}. Zona: {dado["zona"]} | Lixo: {dado["tipo"]} | Peso: {dado["peso"]} | Pontos: {dado["pontos"]}\n')
                self.estoque.estoque_lista.pop(index_lixo)
                self.tab_estoque.atualizar()
                self.textbox.configure(state='disabled')
                # Atualiza o total de pontos na label
                self.atualizar_total_pontos()
            else:
                messagebox.showinfo("AVISO", "Lixo incompatível ou dados inválidos.")
        except (ValueError, IndexError):
            messagebox.showerror("Erro", "Índice de lixo inválido.")

    def atualizar_total_pontos(self):
        """
        Atualiza a label com o total de pontos acumulados.
        """
        total_pontos = self.ponto_coleta.somar_pontos_totais()
        self.label_total_pontos.configure(text=f"Total de Pontos: {total_pontos}")