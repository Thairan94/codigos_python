palavra = input("Digite uma palavra: ")

count = 0

for char in palavra:
    count += 1

print(f"A palavra {palavra} tem {count} letras.")