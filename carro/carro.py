class Carro:
    def __init__(self,modelo):
        self.modelo = modelo


    def ligar_carro(self):
        print(f"O carro {self.modelo} foi ligado")


carro1 = Carro("fusca")

carro1.ligar_carro()
        