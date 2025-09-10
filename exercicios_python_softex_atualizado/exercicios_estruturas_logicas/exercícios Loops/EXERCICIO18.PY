frase = input("Digite uma frase: ")
vogais = "aeiou"
contador_vogais = 0

# Itera por cada letra na frase
for letra in frase:
    # Converte a letra para minúscula e verifica se é uma vogal
    if letra.lower() in vogais:
        contador_vogais += 1

print(f"A frase tem {contador_vogais} vogais.")