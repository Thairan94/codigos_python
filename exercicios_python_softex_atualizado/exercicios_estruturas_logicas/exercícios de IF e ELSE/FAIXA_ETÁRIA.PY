idade = int(input("Digite a idade: "))
if 0 <= idade <= 12:
    print("Criança")
elif 13 <= idade <= 17:
    print("Adolescente")
elif 18 <= idade <= 64:
    print("Adulto")
elif idade >= 65:
    print("Idoso")