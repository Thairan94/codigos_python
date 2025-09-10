for i in range(5):
    numeros = int(input(f"Digite o {i+1}º número: "))
    if numeros >= 0:
        print(f"{numeros} positivo")
    elif numeros < 0:
        print(f"{numeros} negativo")