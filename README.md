# 🐍 **Exercícios de POO — Transformando Funções e Variáveis em Classes e Objetos**

---

## **1️⃣ Pessoa — Apresentação pessoal**

🧾 **Contexto:** Vamos representar uma pessoa com nome e idade e criar uma função que exibe uma saudação.

```python
# Código procedural
nome = "João"
idade = 25

def apresentar(nome, idade):
    print(f"Olá, meu nome é {nome} e tenho {idade} anos.")

apresentar(nome, idade)

```

🎯 **Desafio POO:**

Crie uma classe `Pessoa` com os atributos `nome` e `idade`, e um método `apresentar()` que exiba a mesma mensagem.

Depois, crie um objeto `p1` e chame o método.

---

## **2️⃣ Produto — Exibir informações**

🧾 **Contexto:** Imagine um sistema de loja onde precisamos mostrar os detalhes de um produto.

```python
# Código procedural
produto = "Mouse"
preco = 50.0

def exibir(produto, preco):
    print(f"Produto: {produto} - R$ {preco:.2f}")

exibir(produto, preco)

```

🎯 **Desafio POO:**

Crie uma classe `Produto` com atributos `nome` e `preco`, e um método `exibir_detalhes()` que mostre as informações formatadas.

---

## **3️⃣ Retângulo — Calcular área**

🧾 **Contexto:** Vamos representar um retângulo e calcular sua área com base na largura e altura.

```python
# Código procedural
largura = 5
altura = 3

def calcular_area(largura, altura):
    return largura * altura

print("Área:", calcular_area(largura, altura))

```

🎯 **Desafio POO:**

Crie uma classe `Retangulo` com atributos `largura` e `altura`, e um método `calcular_area()` que retorne a área do retângulo.

---

## **4️⃣ Conta Bancária — Depósito e Saque**

🧾 **Contexto:** Simule uma conta bancária simples, com titular, agência, número da conta e saldo.

```python
# Código procedural
nome = "João Silva"
agencia = "0001"
numero_conta = "12345-6"
saldo = 1000.00

def exibir_conta(nome, agencia, numero_conta, saldo):
    print(f"Titular: {nome} | Agência: {agencia} | Conta: {numero_conta}")
    print(f"Saldo atual: R$ {saldo:.2f}\n")

def depositar(saldo, valor):
    saldo += valor
    print(f"Depósito de R$ {valor:.2f} realizado.")
    return saldo

def sacar(saldo, valor):
    if valor <= saldo:
        saldo -= valor
        print(f"Saque de R$ {valor:.2f} realizado.")
    else:
        print("Saldo insuficiente para saque.")
    return saldo

exibir_conta(nome, agencia, numero_conta, saldo)
saldo = depositar(saldo, 200)
saldo = sacar(saldo, 150)
exibir_conta(nome, agencia, numero_conta, saldo)

```

🎯 **Desafio POO:**

Crie uma classe `ContaBancaria` com atributos `nome`, `agencia`, `numero_conta` e `saldo`.

Implemente os métodos:

- `exibir_dados()`
- `depositar(valor)`
- `sacar(valor)`

---

## **5️⃣ Aluno — Cálculo da média**

🧾 **Contexto:** Cada aluno tem duas notas e queremos calcular sua média final.

```python
# Código procedural
nome = "Ana"
nota1 = 8
nota2 = 6

def media(n1, n2):
    return (n1 + n2) / 2

print(f"{nome} teve média {media(nota1, nota2)}")

```

🎯 **Desafio POO:**

Crie uma classe `Aluno` com os atributos `nome`, `nota1`, `nota2` e o método `calcular_media()` que retorna a média das notas.

---

## **6️⃣ Livro — Descrição**

🧾 **Contexto:** Vamos representar um livro com título e autor.

```python
# Código procedural
titulo = "Dom Casmurro"
autor = "Machado de Assis"

def descrever(titulo, autor):
    print(f"Livro: {titulo} | Autor: {autor}")

descrever(titulo, autor)

```

🎯 **Desafio POO:**

Crie uma classe `Livro` com atributos `titulo` e `autor`, e método `descricao()` que imprime as informações do livro.

---

## **7️⃣ Carro — Ligar**

🧾 **Contexto:** Um carro pode ser ligado ou desligado. Vamos simular isso.

```python
# Código procedural
modelo = "Fusca"
ligado = False

def ligar_carro(modelo):
    print(f"O carro {modelo} foi ligado.")

ligar_carro(modelo)

```

🎯 **Desafio POO:**

Crie uma classe `Carro` com os atributos `modelo` e `ligado`.

Crie um método `ligar()` que exiba uma mensagem indicando que o carro foi ligado.
