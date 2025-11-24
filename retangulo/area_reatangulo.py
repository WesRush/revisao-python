class Retangulo:
    def __init__(self,largura,altura):
        self.largura = largura
        self.altura = altura


    def calcular_area(self):
        area = self.largura * self.altura
        print("Área do retangulo: ",area)


ret1 = Retangulo(5,2)
ret1.calcular_area()
    