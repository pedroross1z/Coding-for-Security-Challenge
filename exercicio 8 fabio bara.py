entrada = int(input("Hora de entrada (0-23): "))
saida = int(input("Hora de saída (0-23): "))
placa_final = int(input("Último número da placa: "))
dia = input("Dia da semana: ").strip().lower()

# Calcula horas (considera virada de meia-noite)
if saida == entrada:
    horas = 1  # mínimo de 1 hora
elif saida > entrada:
    horas = saida - entrada
else:
    horas = (24 - entrada) + saida  # virada de meia-noite

# Tarifa base
if horas <= 1:
    tarifa_base = 10.00
else:
    tarifa_base = 10.00 + (horas - 1) * 5.00

# Adicional noturno — verifica se alguma hora do período é noturna (22h–6h)
horas_periodo = [(entrada + i) % 24 for i in range(horas)]
noturno = any(h >= 22 or h < 6 for h in horas_periodo)
adicional_noturno = tarifa_base * 0.50 if noturno else 0

total = tarifa_base + adicional_noturno

# Desconto segunda + placa par
desconto_segunda = total * 0.10 if (dia == "segunda" and placa_final % 2 == 0) else 0
total_final = total - desconto_segunda

# Exibição
print(f"\n=== Estacionamento ===")
print(f"Entrada: {entrada:02d}h | Saída: {saida:02d}h")
print(f"Permanência: {horas} hora(s)")
print(f"Tarifa base:     R$ {tarifa_base:.2f}")

if noturno:
    print(f"Adicional noturno (50%): R$ {adicional_noturno:.2f}")
if desconto_segunda > 0:
    print(f"Desconto segunda/par (10%): -R$ {desconto_segunda:.2f}")

print(f"Total:           R$ {total_final:.2f}")