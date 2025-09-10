notas = 0

for i in range(3):
    nota = float(input(f"Digite a {i+1}º nota: "))
    notas = notas + nota
    media = notas / 3
print(f"Média: {media:.2f}")

