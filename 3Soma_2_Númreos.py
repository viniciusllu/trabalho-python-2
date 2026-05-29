def somar_números(x, y):
     return x + y
if __name__ == "__main__":
     numero1 = int(input("Digite o primeiro número: "))
     numero2 = int(input("Digite o segundo número: "))
     resultado = somar_números(numero1, numero2)
     print(f"A soma de {numero1} e {numero2} é {resultado}.")