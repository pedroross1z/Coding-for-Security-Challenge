valor = float(input("Digite o valor da compra: R$ "))
vip = input("Cliente VIP? (sim/não): ").strip().lower()

# Desconto por faixa
if valor <= 100:
    percentual = 0
elif valor <= 300:
    percentual = 10
elif valor <= 500:
    percentual = 15
else:
    percentual = 20

desconto = valor * (percentual / 100)
valor_apos_desconto = valor - desconto

# Desconto VIP
if vip == "sim":
    desconto_vip = valor * 0.05
else:
    desconto_vip = 0

valor_final = valor_apos_desconto - desconto_vip

# Exibição
print("\n=== Resumo da Compra ===")
print(f"Valor original:    R$ {valor:.2f}")

if percentual > 0:
    print(f"Desconto ({percentual}%):   R$ {desconto:.2f}")
else:
    print("Desconto:          Nenhum")

if vip == "sim":
    print(f"Desconto VIP (5%): R$ {desconto_vip:.2f}")

print(f"Valor final:       R$ {valor_final:.2f}")