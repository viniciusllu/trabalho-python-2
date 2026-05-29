def calcular_fatorial(n):
    if n == 0 or n == 1:
        return 1
    fatorial = 1
    for i in range(2, n + 1):
        fatorial *= i
    return fatorial
if __name__ == "__main__":
    numero = int(input("Digite um número para calcular o fatorial: "))
    resultado = calcular_fatorial(numero)
    print(f"O fatorial de {numero} é {resultado}.")