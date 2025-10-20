valor = int(input("Digite o valor do saque (entre 10 e 9998): "))

if valor < 10 or valor > 9998:
    print("Valor inválido ")
else:
    notas = [100, 50, 20, 10, 5, 2, 1]
    print("\nNotas entregues:")

    for nota in notas:
        qtd = valor // nota
        valor %= nota
        if qtd > 0:
            print(f"{qtd} nota(s) de R${nota}")
