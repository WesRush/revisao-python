class Produto:
    def __init__(self,produto,preco):
        self.produto = produto
        self.preco = preco


    def exibir_detalhes(self):
        print(f"Produto: {self.produto} - R${self.preco:.2f}")



prod1 = Produto("mouse",50)
        
prod1.exibir_detalhes()