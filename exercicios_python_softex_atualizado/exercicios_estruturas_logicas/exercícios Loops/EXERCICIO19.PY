# Pede um número ao usuário
numero_n = int(input("Digite um número N: "))

print(f"Números primos até {numero_n}:")

# Loop 'for' para verificar cada número de 2 até N
for num in range(2, numero_n + 1):
    e_primo = True
    divisor = 2
    
    # Loop 'while' para verificar a divisibilidade
    while divisor * divisor <= num:
        if num % divisor == 0:
            e_primo = False
            break  # Interrompe o loop se não for primo
        divisor += 1
        
    if e_primo:
        print(num)