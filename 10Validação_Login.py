
def validar_login(usuario, senha):
    if usuario == "vinicius" and senha == "univille":
        return "Login bem-sucedido!"
    else:
        return "Login falhou. Usuário ou senha incorretos."
if __name__ == "__main__":
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")
    resultado = validar_login(usuario, senha)
    print(resultado)