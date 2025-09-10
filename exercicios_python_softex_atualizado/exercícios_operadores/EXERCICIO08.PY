saldo_bancario = 1000
print(f" Saldo: {saldo_bancario}")

deposito = float(input("Insira o valor do deposito: "))
print(f"Deposito: {deposito}")

saque = float(input("Insira o valor do saque: "))
print(f"Saque: {saque}")

fator_juros = float(input("Insira o valor do juros: "))
print(f"Juros: {fator_juros}")

saldo_bancario += deposito 
print(f"Saldo após o depósito: {saldo_bancario:.2f}")

saldo_bancario -= saque 
print(f"Saldo após o saque: {saldo_bancario:.2f}")

fator_juros *= saldo_bancario
print(f"Saldo após o juro: {saldo_bancario:.2f}")


