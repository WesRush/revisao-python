class Livro:
    def __init__(self,titulo,autor):
        self.titulo = titulo
        self.autor = autor

    def descricao(self):
        print(f"Livro: {self.titulo} | Autor: {self.autor}")


l1 = Livro("livro teste","teste da silva")
l1.descricao()
