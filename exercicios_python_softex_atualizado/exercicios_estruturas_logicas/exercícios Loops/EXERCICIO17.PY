soma_pares = 0
print("Por favor, digite 10 números.")

# Loop for para pedir 10 números
for i in range(1, 11):
    try:
        numero = int(input(f"Digite o {i}º número: "))
        
        # Verifica se o número é par e adiciona à soma
        if numero % 2 == 0:
            soma_pares += numero
            
    except ValueError:
        print("Entrada inválida. Este valor não será contabilizado.")

print(f"A soma dos números pares digitados é: {soma_pares}")