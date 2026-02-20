import customtkinter as ctk
import sys
from .TabEstoque import TabEstoque
from.TabPontoColeta import TabPontoColeta
from .TabRelatorio import TabRelatorio
from .TabPrincipal import TabPrincipal
from .TabTrocaPontos import TabTrocaPontos

class TelaPrincipal(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title('Pagina Principal')
        self.geometry('800x600')
        self.resizable(False,False)
        self.protocol('WM_DELETE_WINDOW', self.fechar_tudo)

        self.tabview = ctk.CTkTabview(self,
                                      segmented_button_fg_color='#e1e1e1',
                                      text_color='#fff'
                                      )
        self.tabview.pack(expand=True, fill='both')

        self.tab_principal = TabPrincipal(self)
        self.tab_estoque = TabEstoque(self)
        self.tab_ponto_coleta = TabPontoColeta(self, self.tab_estoque)
        self.tab_relatorio = TabRelatorio(self, self.tab_ponto_coleta.ponto_coleta)
        self.tab_troca_pontos = TabTrocaPontos(self)


    def fechar_tudo(self):
        self.destroy
        self.master.destroy()
        sys.exit()