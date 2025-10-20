valor = float(input("Digite o valor do produto: "))
estado = input("Digite o estado de destino (MG, SP, RJ, MS): ").upper()

if estado == "MG":
    imposto = 0.07
elif estado == "SP":
    imposto = 0.12
elif estado == "RJ":
    imposto = 0.15
elif estado == "MS":
    imposto = 0.08
else:
    print("Estado inválido ")
    exit()

preco_final = valor + (valor * imposto)
print(f"Preço final para {estado}: R${preco_final:.2f}")
