class Conta:
    def __init__(self,titular,agencia,numero_conta,saldo):
        self.titular = titular
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.saldo = saldo


    def exibir_conta(self):
        print(f"Titular: {self.titular} | Agência: {self.agencia} | Conta: {self.numero_conta}")
        print(f"Saldo atual: R${self.saldo:.2f}\n")

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor:.2f} realizado")

    def sacar(self,valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado.")
        else:
            print(f"Saldo insuficiente para saque")


t1 = Conta("Teste",123,456789,100)
t1.exibir_conta()
t1.depositar(500)
t1.exibir_conta()
t1.sacar(300)
t1.exibir_conta()