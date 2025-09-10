import random

# O computador escolhe um número aleatório de 1 a 10
numero_secreto = random.randint(1, 10)
print("Tente adivinhar o número secreto entre 1 e 10.")

# Loop while para permitir múltiplas tentativas
while True:
    try:
        palpite = int(input("Seu palpite: "))
        
        if palpite < numero_secreto:
            print("É maior!")
        elif palpite > numero_secreto:
            print("É menor!")
        else:
            print(f"Parabéns! Você acertou! O número era {numero_secreto}.")
            break  # Sai do loop quando o palpite está correto
            
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")