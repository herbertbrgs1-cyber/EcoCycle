class Estoque:
    def __init__(self):
        self.estoque_lista = []
        
    def adicionar(self, tipo, peso):
        self.estoque_lista.append({
            'tipo': tipo,
            'peso': peso
        })
        
    def atualizar(self, index, tipo, peso):
        self.estoque_lista[index]['tipo'] = tipo
        self.estoque_lista[index]['peso'] = peso
        
    def remover(self, index):
        self.estoque_lista.pop(index)
        
    def listar(self):
        return [f'{i+1}. Tipo: {item["tipo"]} | Peso: {item["peso"]} KG' for i, item in enumerate(self.estoque_lista)]