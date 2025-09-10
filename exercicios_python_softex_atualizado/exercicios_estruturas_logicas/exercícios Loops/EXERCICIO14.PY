# Pede a palavra ao usuário
palavra = input("Digite uma palavra: ")
palavra_inversa = ""

# Itera sobre a palavra de trás para frente
for letra in palavra:
    palavra_inversa = letra + palavra_inversa

# Compara a palavra original com a invertida
if palavra.lower() == palavra_inversa.lower():
    print(f"'{palavra}' é um palíndromo!")
else:
    print(f"'{palavra}' não é um palíndromo.")