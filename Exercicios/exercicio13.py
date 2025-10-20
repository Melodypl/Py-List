preco_antigo = float(input("Digite o preço antigo do produto: R$ "))


if preco_antigo <= 50:
    novo_preco = preco_antigo * 1.05
elif preco_antigo <= 100:
    novo_preco = preco_antigo * 1.10
else:
    novo_preco = preco_antigo * 1.15


if novo_preco <= 80:
    mensagem = "Barato"
elif novo_preco <= 120:
    mensagem = "Normal"
elif novo_preco <= 200:
    mensagem = "Caro"
else:
    mensagem = "Muito caro"

print(f"\nPreço antigo: R${preco_antigo:.2f}")
print(f"Novo preço: R${novo_preco:.2f}")
print(f"Classificação: {mensagem}")
