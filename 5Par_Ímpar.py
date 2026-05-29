def verificar_par_impar(numero):
        if numero % 2 == 0:
            return "par"
        else:
            return "ímpar"
if __name__ == "__main__":
        numero = int(input("Digite um número para verificar se é par ou ímpar: "))
        resultado = verificar_par_impar(numero)
        print(f"O número {numero} é {resultado}.")