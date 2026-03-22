a = float(input("Digite o lado A: "))
b = float(input("Digite o lado B: "))
c = float(input("Digite o lado C: "))

print(f"\nLados: {a}, {b}, {c}")

# Valida se forma triângulo
if a <= 0 or b <= 0 or c <= 0:
    print("Não forma triângulo")
elif a + b > c and a + c > b and b + c > a:
    # Classifica o tipo
    if a == b == c:
        print("Triângulo válido: Equilátero")
    elif a == b or b == c or a == c:
        print("Triângulo válido: Isósceles")
    else:
        print("Triângulo válido: Escaleno")
else:
    print("Não forma triângulo")