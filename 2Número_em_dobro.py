def calcular_dobro(x):
     return x * 2
if __name__ == "__main__":
     numero = int(input("Digite o número para saber o dobro: "))
     resultado = calcular_dobro(numero)
     print(f"O dobro de {numero} é {resultado}.")