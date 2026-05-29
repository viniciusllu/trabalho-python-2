def calcular_media(n1, n2, n3):
     return (n1 + n2 + n3) / 3
if __name__ == "__main__":
        numero1 = int(input("Digite o primeiro número: "))
        numero2 = int(input("Digite o segundo número: "))
        numero3 = int(input("Digite o terceiro numero: "))
        resultado = calcular_media(numero1, numero2, numero3)
        print(f"A média de {numero1}, {numero2} e {numero3} é {resultado}")