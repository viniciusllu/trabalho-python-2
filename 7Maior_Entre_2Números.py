def retornar_maior(a, b):
    if a > b:
        return a
    else:
        return b
if __name__ == "__main__":
    numero1 = int(input("Digite o primeiro número: "))
    numero2 = int(input("Digite o segundo número: "))
    resultado = retornar_maior(numero1, numero2)
    print(f"O maior número entre {numero1} e {numero2} é {resultado}.")