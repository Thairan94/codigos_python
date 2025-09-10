dia = int(input("Digite um número (1-7): "))
dias = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]
if 1 <= dia <= 7: # Verifica se o número está no intervalo entre 1 e 7.
    print(dias[dia - 1]) # o índice começa com 0, então precisa ser dia - 1.
else:
    print("Dia inválido")