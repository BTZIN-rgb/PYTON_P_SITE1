# sistema_login.py
# Sistema simples de login em Python

import webbrowser

# Usuário e senha cadastrados
USUARIO_CORRETO = "admin"
SENHA_CORRETA = "1234"

# Entrada de dados
usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

# Verificação
if usuario == USUARIO_CORRETO and senha == SENHA_CORRETA:
    print("Login realizado com sucesso!")
    
    # Abre uma página da internet
    webbrowser.open("https://www.google.com")
else:
    print("Usuário ou senha inválidos!")