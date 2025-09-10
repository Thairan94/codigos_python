valor = float(input("Digite o valor da compra: "))
if valor >= 500:
    valor *= 0.9
elif valor >= 200:
    valor *= 0.95
print("Valor final: R$", valor)