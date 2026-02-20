import customtkinter as ctk
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from tkinter import filedialog

class TabRelatorio:
    def __init__(self, interface, ponto_coleta):
        self.interface = interface
        self.ponto_coleta = ponto_coleta  # Deve ser uma instância da classe PontoColeta

        self.interface.tabview.add('Relatorio')
        tab_relatorio = self.interface.tabview.tab('Relatorio')

        self.frame_relatorio = ctk.CTkFrame(tab_relatorio)
        self.frame_relatorio.pack(expand=True, fill='both')

        self.label_relatorio = ctk.CTkLabel(
            self.frame_relatorio, 
            text='RELATÓRIO DE PONTOS DE COLETA', 
            font=('Arial', 22)
        )
        self.label_relatorio.pack(pady=20)

        self.frame_botoes = ctk.CTkFrame(self.frame_relatorio, fg_color='#dadada')
        self.frame_botoes.pack(pady=150)

        self.botao_gerar_pdf = ctk.CTkButton(
            self.frame_botoes, 
            text='GERAR PDF', 
            height=150,
            width=150,
            font=('Arial', 18),
            command=self.gerar_pdf
        )
        self.botao_gerar_pdf.pack(side=ctk.LEFT, padx=10)

        self.botao_gerar_xlsx = ctk.CTkButton(
            self.frame_botoes, 
            text='GERAR XLSX', 
            height=150,
            width=150,
            font=('Arial', 18),
            command=self.gerar_xlsx
        )
        self.botao_gerar_xlsx.pack(side=ctk.LEFT)

    def gerar_pdf(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        if not file_path:
            return

        registros = self.ponto_coleta.dados_registro
        c = canvas.Canvas(file_path, pagesize=A4)
        width, height = A4
        y = height - 50

        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, y, "Registros de Ponto de Coleta")
        y -= 40

        c.setFont("Helvetica", 12)

        if not registros:
            c.drawString(50, y, "Nenhum ponto de coleta registrado.")
        else:
            total_pontos = 0
            for i, dado in enumerate(registros, 1):
                text = (
                    f"{i}. Zona: {dado['zona']} | Lixo: {dado['tipo']} | "
                    f"Peso: {dado['peso']} | Pontos: {dado['pontos']}"
                )
                c.drawString(50, y, text)
                y -= 20
                total_pontos += dado['pontos']

                if y < 70:
                    c.showPage()
                    c.setFont("Helvetica", 12)
                    y = height - 50

            # Adiciona total de pontos ao final
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, f"Total de Pontos Acumulados: {total_pontos}")

        c.save()

    def gerar_xlsx(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel Files", "*.xlsx")])
        if not file_path:
            return

        registros = self.ponto_coleta.dados_registro
        wb = Workbook()
        ws = wb.active
        ws.title = "Pontos de Coleta"

        ws.append(["Ponto de Coleta", "Tipo de Lixo", "Índice de Lixo", "Pontos", "Data/Hora"])

        total_pontos = 0
        for dado in registros:
            ws.append([
                dado["zona"],
                dado["tipo"],
                dado["peso"],
                dado["pontos"]
            ])
            total_pontos += dado["pontos"]

        # Linha em branco e total
        ws.append([])
        ws.append(["", "", "", "Total de Pontos:", total_pontos])

        wb.save(file_path)
