N1 = float(input("Digite a nota N1: "))
N2 = float(input("Digite a nota N2: "))
N3 = float(input("Digite a nota N3: "))
ME = float(input("Digite a média dos exercícios: "))

MA = (N1 + N2*2 + N3*3 + ME) / 7

if MA >= 9.0:
    conceito = "A"
elif MA >= 7.5:
    conceito = "B"
elif MA >= 6.0:
    conceito = "C"
else:
    conceito = "D"

print(f"\nMédia de aproveitamento: {MA:.2f}")
print(f"Conceito: {conceito}")
