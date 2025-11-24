class Media:
    def __init__(self,nome,n1,n2):
        self.nome = nome
        self.n1 = n1
        self.n2 = n2


    def calcular_media(self):
        media = (self.n1+self.n2)/2
        print(f"{self.nome} teve média:{media}")
        

aluno1= Media("teste",10,10)
aluno1.calcular_media()