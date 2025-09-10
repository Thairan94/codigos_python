lado_1 = int(input("Digite o lado 1: "))
lado_2 = int(input("Digite o lado 2: "))
lado_3 = int(input("Digite o lado 3: "))

if lado_1 == lado_2 == lado_3:
    print("Equilátero") # Todos os lados iguais.
elif lado_1 == lado_2 or lado_2 == lado_3 or lado_1 == lado_3: # Dois lados iguais.
    print("Isósceles")
else:
    print("Escaleno") # Lados diferentes.