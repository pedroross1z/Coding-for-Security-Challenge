import random

opcoes = {1: "Pedra", 2: "Papel", 3: "Tesoura", 4: "Lagarto", 5: "Spock"}

# vitorias[atacante][derrotado] = ação
vitorias = {
    "Pedra":   {"Tesoura": "quebra",    "Lagarto": "esmaga"},
    "Papel":   {"Pedra":   "cobre",     "Spock":   "refuta"},
    "Tesoura": {"Papel":   "corta",     "Lagarto": "decapita"},
    "Lagarto": {"Papel":   "come",      "Spock":   "envenena"},
    "Spock":   {"Pedra":   "vaporiza",  "Tesoura": "derrete"},
}

print("1 = Pedra | 2 = Papel | 3 = Tesoura | 4 = Lagarto | 5 = Spock")
escolha_jogador = int(input("Sua escolha: "))

if escolha_jogador not in opcoes:
    print("Opção inválida")
else:
    jogador   = opcoes[escolha_jogador]
    computador = opcoes[random.randint(1, 5)]

    print(f"\nVocê: {jogador}")
    print(f"Computador: {computador}")

    if jogador == computador:
        print("Empate!")
    elif computador in vitorias[jogador]:
        acao = vitorias[jogador][computador]
        print(f"{jogador} {acao} {computador} — Você venceu!")
    else:
        acao = vitorias[computador][jogador]
        print(f"{computador} {acao} {jogador} — Computador venceu!")