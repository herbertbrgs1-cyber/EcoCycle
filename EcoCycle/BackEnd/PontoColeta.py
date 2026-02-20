class PontoColeta:
    def __init__(self):
        # Dicionário de pontos de coleta e tipos de lixo aceitos
        self.ponto_coleta = {
            'Zona Sul': 'Plastico',
            'Centro': 'Metal',
            'Zona Leste': 'Vidro',
            'Zona Norte': 'Papel'
        }
        # Lista para armazenar registros permanentes
        self.dados_registro = []
        # Bônus fixo de 20% para o tipo de lixo correspondente
        self.bonus_por_tipo = 0.2

    def verificar_compatibilidade(self, zona, lixo):
        """
        Verifica se o tipo de lixo é compatível com o ponto de coleta.
        Retorna True se compatível, False caso contrário.
        """
        if zona not in self.ponto_coleta:
            print(f"Erro: Zona '{zona}' não encontrada.")
            return False
        if 'tipo' not in lixo:
            print("Erro: Chave 'tipo' não encontrada no dicionário lixo.")
            return False
        if self.ponto_coleta[zona] == lixo['tipo']:
            return True
        print(f"Erro: Tipo '{lixo['tipo']}' não é compatível com a zona '{zona}'.")
        return False

    def adicionar_registro(self, zona, lixo):
        """
        Adiciona um registro ao dados_registro se o tipo de lixo for compatível.
        Retorna True se o registro foi adicionado, False caso contrário.
        """
        try:
            if self.verificar_compatibilidade(zona, lixo):
                peso = float(lixo['peso'])  # Garante que peso seja float
                if peso <= 0:
                    print("Erro: Peso deve ser maior que zero.")
                    return False
                pontos = peso + (peso * self.bonus_por_tipo)
                registro = {
                    'zona': zona,
                    'tipo': lixo['tipo'],
                    'peso': peso,
                    'pontos': round(pontos, 2)  # Arredonda para 2 casas decimais
                }
                self.dados_registro.append(registro)
                print(f"Registro adicionado: {registro}")
                return True
            return False
        except KeyError:
            print("Erro: Chave 'peso' não encontrada no dicionário lixo.")
            return False
        except ValueError:
            print("Erro: Peso não é um valor numérico válido.")
            return False

    def gerar_relatorio(self):
        """
        Gera um relatório com base nos dados do ponto de coleta (dados_registro).
        Retorna o conteúdo do relatório.
        """
        if not self.dados_registro:
            print("Nenhum registro encontrado em dados_registro.")
            return "Nenhum registro encontrado."
        
        relatorio = "Relatório de Coletas:\n"
        total_peso = 0
        total_pontos = 0
        for registro in self.dados_registro:
            relatorio += (f"Zona: {registro['zona']}, Tipo: {registro['tipo']}, "
                         f"Peso: {registro['peso']} kg, Pontos: {registro['pontos']}\n")
            total_peso += registro['peso']
            total_pontos += registro['pontos']
        
        relatorio += f"\nTotal Peso: {total_peso} kg\nTotal Pontos: {round(total_pontos, 2)}"
        return relatorio

    def somar_pontos_totais(self):
        """
        Calcula a soma total dos pontos de todos os registros em dados_registro.
        Retorna o valor total dos pontos, arredondado para 2 casas decimais.
        """
        if not self.dados_registro:
            print("Nenhum registro encontrado para somar pontos.")
            return 0.0
        total_pontos = sum(registro['pontos'] for registro in self.dados_registro)
        return round(total_pontos, 2)