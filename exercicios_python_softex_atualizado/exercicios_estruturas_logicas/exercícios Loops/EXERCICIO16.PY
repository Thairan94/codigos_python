continuar = "s"

# O loop continua enquanto o usuário digitar 's'
while continuar.lower() == "s":
    try:
        numero = int(input("Digite um número para a tabuada: "))
        
        # Loop for para calcular a tabuada de 1 a 10
        for i in range(1, 11):
            print(f"{numero} x {i} = {numero * i}")
        
        # Pergunta se o usuário quer continuar
        continuar = input("Deseja outra tabuada? (s/n): ")
        
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")