num = int(input("Digite um número de 4 dígitos: "))

if num < 1000 or num > 9999:
    print("Número inválido! Deve ter 4 dígitos.")
else:
    u = num % 10
    d = (num // 10) % 10
    c = (num // 100) % 10
    m = num // 1000
    invertido = (u * 1000) + (d * 100) + (c * 10) + m
    print(f"Número invertido: {invertido}")
