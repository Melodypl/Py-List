
x = float(input("Digite o comprimento da caixa (x): "))
y = float(input("Digite a largura da caixa (y): "))
z = float(input("Digite a altura da caixa (z): "))


area_total = 2 * (x*y + x*z + y*z)


litros_tinta = (area_total / 10) * 3
latas_necessarias = -(-litros_tinta / 5)  
custo_tinta = latas_necessarias * 45.0
custo_mao_obra = area_total * 20.0
custo_total = custo_tinta + custo_mao_obra

print(f"\nÁrea total: {area_total:.2f} m²")
print(f"Tinta necessária: {litros_tinta:.2f} litros")
print(f"Latas de tinta necessárias: {int(latas_necessarias)}")
print(f"Custo da tinta: R${custo_tinta:.2f}")
print(f"Custo da mão de obra: R${custo_mao_obra:.2f}")
print(f"Custo total: R${custo_total:.2f}")
