valor = int(input("Digite o valor do saque: R$ "))

if valor <= 0:
    print("Valor inválido: o valor deve ser positivo")
elif valor % 10 != 0:
    print("Valor inválido: o valor deve ser múltiplo de 10")
else:
    cedulas = [200, 100, 50, 20, 10]
    total_cedulas = 0
    restante = valor

    print(f"\n=== Saque: R$ {valor} ===")

    for cedula in cedulas:
        quantidade = restante // cedula
        restante -= quantidade * cedula

        if quantidade > 0:
            print(f"R$ {cedula:<3}: {quantidade} cédula(s)")
            total_cedulas += quantidade

    print(f"Total de cédulas: {total_cedulas}")