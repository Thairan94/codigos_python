senha = "Python123"

senha_nao_vazia = len(senha) > 0
senha_mais_8_caracteres = len(senha) > 8
senha_igual_python123 = senha == "Python123"
senha_diferente_123456 = senha != "123456"

senha_valida = senha_nao_vazia and senha_mais_8_caracteres and senha_igual_python123 and senha_diferente_123456

print(senha_valida)