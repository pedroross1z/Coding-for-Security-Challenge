# ─── Entradas ───────────────────────────────────────────────
salario      = float(input("Salário bruto mensal: R$ "))
dependentes  = int(input("Número de dependentes: "))
tem_pensao   = input("Paga pensão alimentícia? (sim/não): ").strip().lower() == "sim"
pensao       = float(input("Valor da pensão: R$ ")) if tem_pensao else 0.0
idoso        = input("Tem 65 anos ou mais? (sim/não): ").strip().lower() == "sim"

# ─── Etapa 1: INSS progressivo ──────────────────────────────
faixas_inss = [
    (1_518.00,              0.075),
    (2_793.88,              0.09),
    (4_190.83,              0.12),
    (8_157.41,              0.14),
]

inss_faixas = []
teto_anterior = 0.0

for teto, aliquota in faixas_inss:
    if salario <= teto_anterior:
        inss_faixas.append(0.0)
    else:
        base_faixa = min(salario, teto) - teto_anterior
        inss_faixas.append(base_faixa * aliquota)
    teto_anterior = teto

total_inss = sum(inss_faixas)

# ─── Etapa 2: Base de cálculo IR ────────────────────────────
deducao_dependentes = dependentes * 189.59
deducao_idoso       = 1_903.98 if idoso else 0.0
base_ir = salario - total_inss - deducao_dependentes - pensao - deducao_idoso
base_ir = max(base_ir, 0.0)

# ─── Etapa 3: IR progressivo ────────────────────────────────
faixas_ir = [
    (2_259.20,  0.000),
    (2_826.65,  0.075),
    (3_751.05,  0.150),
    (4_664.68,  0.225),
    (float("inf"), 0.275),
]

ir_faixas = []
teto_anterior = 0.0

for teto, aliquota in faixas_ir:
    if base_ir <= teto_anterior:
        ir_faixas.append(0.0)
    else:
        base_faixa = min(base_ir, teto) - teto_anterior
        ir_faixas.append(base_faixa * aliquota)
    teto_anterior = teto

total_ir = sum(ir_faixas)
salario_liquido = salario - total_inss - total_ir

# ─── Exibição ───────────────────────────────────────────────
def fmt(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

w = 36
print("=" * w)
print("CONTRACHEQUE — Cálculo de IR Mensal".center(w))
print("=" * w)
print(f"Salário bruto:       {fmt(salario)}")

print(f"\n(-) INSS:            {fmt(total_inss)}")
labels_inss = ["7.5%", "9%", "12%", "14%"]
for label, valor in zip(labels_inss, inss_faixas):
    print(f"    Faixa {label:<5}      {fmt(valor)}")

print(f"\n(-) Dependentes ({dependentes}): {fmt(deducao_dependentes)}")
print(f"(-) Pensão:          {fmt(pensao)}")
print(f"(-) Isenção 65+:     {fmt(deducao_idoso)}")

print(f"\nBase de cálculo IR:  {fmt(base_ir)}")

print(f"\n(-) IR:              {fmt(total_ir)}")
labels_ir = ["isenta", "7.5%", "15%", "22.5%", "27.5%"]
for label, valor in zip(labels_ir, ir_faixas):
    print(f"    Faixa {label:<7}    {fmt(valor)}")

print(f"\n{'=' * w}")
print(f"Salário líquido:     {fmt(salario_liquido)}")
print("=" * w)