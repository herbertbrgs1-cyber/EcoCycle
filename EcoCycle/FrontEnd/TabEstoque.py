import customtkinter as ctk
from BackEnd.Estoque import Estoque

class TabEstoque:
    def __init__(self, interface):
        self.interface = interface
        self.estoque = Estoque()

        self.interface.tabview.add('Estoque')
        tab_estoque = self.interface.tabview.tab('Estoque')

        self.frame_estoque = ctk.CTkFrame(tab_estoque)
        self.frame_estoque.pack(expand=True, fill='both')

        self.label_estoque = ctk.CTkLabel(self.frame_estoque, text='ESTOQUE DE MATERIAIS RECICLÁVEIS', font=('Arial', 22))
        self.label_estoque.pack()

        self.textbox = ctk.CTkTextbox(self.frame_estoque)
        self.textbox.pack(pady=10, expand=True, fill='both')
        self.textbox.configure(state='disabled')

        self.form = ctk.CTkFrame(self.frame_estoque)
        self.form.pack(pady=10)

        tipos = ['Papel', 'Plastico', 'Metal', 'Vidro']
        self.tipo_combobox = ctk.CTkComboBox(self.form, values=tipos)
        self.tipo_combobox.pack(side=ctk.LEFT)
        self.tipo_combobox.configure(state='readonly')

        self.qtd_var = ctk.CTkEntry(self.form, placeholder_text="Quantidade (kg)")
        self.qtd_var.pack(side=ctk.LEFT, padx=10)

        self.botao_adicionar = ctk.CTkButton(self.form, text="Adicionar ao Estoque", command=self.adicionar_estoque)
        self.botao_adicionar.pack(side=ctk.LEFT)

        self.botao_atualizar = ctk.CTkButton(self.form, text="Atualizar lixo do Estoque", command=self.atualizar_estoque)
        self.botao_atualizar.pack(side=ctk.LEFT, padx=10)

        self.botao_remover = ctk.CTkButton(self.form, text="Remover lixo do Estoque", command=self.remover_do_estoque)
        self.botao_remover.pack(side=ctk.LEFT)
        
    def adicionar_estoque(self):
        tipo = self.tipo_combobox.get()
        peso = self.qtd_var.get()
        self.estoque.adicionar(tipo, peso)
        
        self.textbox.configure(state='normal')
        self.textbox.delete('1.0', 'end')
        
        for linha in self.estoque.listar():
            self.textbox.insert('end', linha + f'\n')
        
        self.textbox.configure(state='disabled')

    def atualizar_estoque(self):
        def atualizar():
            index = int(self.index.get()) - 1
            novo_tipo = self.atualizar_tipo.get()
            novo_peso = self.entry_peso.get()
            self.estoque.atualizar(index, novo_tipo, novo_peso)
            
            self.textbox.configure(state='normal')
            self.textbox.delete('1.0', 'end')
            
            for linha in self.estoque.listar():
                self.textbox.insert('end', linha + f'\n')
                
            self.textbox.configure(state='disabled')
            
            
        self.app = ctk.CTk()
        self.app.title('Atualizar')
        self.app.geometry('200x200')
        self.app.resizable(False,False)

        ctk.CTkLabel(self.app, text='Selecione o index do lixo').pack(pady=10)

        self.index = ctk.CTkEntry(self.app, placeholder_text='Index')
        self.index.pack()

        tipos = ['Papel', 'Plastico', 'Metal', 'Vidro']
        self.atualizar_tipo = ctk.CTkComboBox(self.app, values=tipos)
        self.atualizar_tipo.pack(pady=10)
        self.atualizar_tipo.configure(state='readonly')

        self.entry_peso = ctk.CTkEntry(self.app, placeholder_text='Peso (KG)')
        self.entry_peso.pack()

        self.botao_att = ctk.CTkButton(self.app, text="Atualizar", command=atualizar)
        self.botao_att.pack(pady=10)

        self.app.mainloop()

    def remover_do_estoque(self):
        def remover():
            index = int(self.index.get()) - 1
            self.estoque.remover(index)
            self.textbox.configure(state='normal')
            self.textbox.delete('1.0', 'end')
            
            for linha in self.estoque.listar():
                self.textbox.insert('end', linha + f'\n')
            
            self.textbox.configure(state='disabled')
        
        self.app = ctk.CTk()
        self.app.title('Remover')
        self.app.geometry('200x200')
        self.app.resizable(False,False)

        ctk.CTkLabel(self.app, text='Selecione o index do lixo').pack(pady=10)

        self.index = ctk.CTkEntry(self.app, placeholder_text='Index')
        self.index.pack()

        self.botao_rem = ctk.CTkButton(self.app, text="Remover", command=remover)
        self.botao_rem.pack(pady=10)

        self.app.mainloop()

    def atualizar(self):
        if self.estoque.estoque_lista:
            for linha in self.estoque.listar():
                self.textbox.configure(state='normal')
                self.textbox.delete('1.0', 'end')
                self.textbox.insert('end', linha + f'\n')
                self.textbox.configure(state='disabled')
        else:
            self.textbox.configure(state='normal')
            self.textbox.delete('1.0', 'end')
            self.textbox.insert('end', f'Lista Vazia')
            self.textbox.configure(state='disabled')