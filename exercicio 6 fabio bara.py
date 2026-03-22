dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano: "))

print(f"\nData: {dia:02d}/{mes:02d}/{ano}")

# Valida mês
if mes < 1 or mes > 12:
    print(f"Data inválida: mês {mes} não existe")
else:
    # Verifica bissexto
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
    print(f"Ano bissexto: {'Sim' if bissexto else 'Não'}")

    # Dias por mês
    meses_31 = [1, 3, 5, 7, 8, 10, 12]
    meses_30 = [4, 6, 9, 11]

    if mes in meses_31:
        max_dias = 31
    elif mes in meses_30:
        max_dias = 30
    else:  # fevereiro
        max_dias = 29 if bissexto else 28

    nomes_meses = {
        1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril",
        5: "maio", 6: "junho", 7: "julho", 8: "agosto",
        9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro"
    }

    # Valida dia
    if dia < 1:
        print(f"Data inválida: dia {dia} não existe")
    elif dia > max_dias:
        if mes == 2:
            print(f"Data inválida: fevereiro de {ano} tem apenas {max_dias} dias")
        else:
            print(f"Data inválida: {nomes_meses[mes]} tem apenas {max_dias} dias")
    else:
        print("Data válida!")