senha_correta = "python123"
senha_digitada = ""

# O loop continua enquanto a senha digitada for diferente da correta
while senha_digitada != senha_correta:
    senha_digitada = input("Digite a senha: ")
    if senha_digitada == senha_correta:
        print("Senha correta! Acesso concedido.")
    else:
        print("Senha incorreta. Tente novamente.")