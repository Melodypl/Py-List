litros = float(input("Digite a quantidade de litros vendidos: "))
tipo = input("Digite o tipo de combustível (A - Álcool / G - Gasolina): ").upper()

if tipo == "A":
    preco = 3.97
    desconto = 0.03 if litros <= 20 else 0.05
elif tipo == "G":
    preco = 5.89
    desconto = 0.04 if litros <= 20 else 0.06
else:
    print("Tipo inválido!")
    exit()

total_sem_desconto = litros * preco
total_com_desconto = total_sem_desconto * (1 - desconto)

print(f"\nPreço sem desconto: R${total_sem_desconto:.2f}")
print(f"Desconto aplicado: {desconto * 100:.0f}%")
print(f"Valor a pagar: R${total_com_desconto:.2f}")
