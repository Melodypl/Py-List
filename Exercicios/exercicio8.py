print("Escolha a opção:")
print("1 - Soma de 2 números")
print("2 - Diferença entre 2 números (maior pelo menor)")
print("3 - Produto entre 2 números")
print("4 - Divisão entre 2 números (denominador não pode ser zero)")

opcao = int(input("Opção: "))

if opcao in [1, 2, 3, 4]:
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))

    if opcao == 1:
        print(f"Resultado da soma: {n1 + n2}")
    elif opcao == 2:
        print(f"Resultado da diferença: {abs(n1 - n2)}")
    elif opcao == 3:
        print(f"Resultado do produto: {n1 * n2}")
    elif opcao == 4:
        if n2 != 0:
            print(f"Resultado da divisão: {n1 / n2}")
        else:
            print("Erro: Divisão por zero não permitida")
else:
    print("Opção inválida")
